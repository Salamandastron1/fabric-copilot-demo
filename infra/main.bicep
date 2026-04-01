@description('The location to deploy resources to')
param location string = resourceGroup().location

@description('The name of the environment (dev, test, prod)')
@allowed(['dev', 'test', 'prod'])
param environment string = 'dev'

@description('Unique suffix for resource names')
param resourceSuffix string = uniqueString(resourceGroup().id)

@description('Your GitHub Organization/Username')
param githubOrg string

@description('Your GitHub Repository Name')
param githubRepo string

var acrName = 'acr${resourceSuffix}'
var acaEnvName = 'aca-env-${environment}-${resourceSuffix}'
var appName = 'fabric-api-${environment}'
var identityName = 'id-fabric-api-${environment}'
var githubDeployIdentityName = 'id-github-deploy-${environment}'

resource acr 'Microsoft.ContainerRegistry/registries@2023-07-01' = {
  name: acrName
  location: location
  sku: { name: 'Basic' }
  properties: { adminUserEnabled: false }
}

resource identity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: identityName
  location: location
}

resource githubDeployIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: githubDeployIdentityName
  location: location
}

resource githubFederation 'Microsoft.ManagedIdentity/userAssignedIdentities/federatedIdentityCredentials@2023-01-31' = {
  parent: githubDeployIdentity
  name: 'github-actions-${environment}'
  properties: {
    issuer: 'https://token.actions.githubusercontent.com'
    subject: 'repo:${githubOrg}/${githubRepo}:ref:refs/heads/main'
    audiences: ['api://AzureADTokenExchange']
  }
}

var acrPullRoleDefinitionId = subscriptionResourceId(
  'Microsoft.Authorization/roleDefinitions',
  '7f951dda-4ed3-4680-a7ca-43fe172d538d'
)

resource acrPullAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(resourceGroup().id, identity.id, acrPullRoleDefinitionId)
  scope: acr
  properties: {
    roleDefinitionId: acrPullRoleDefinitionId
    principalId: identity.properties.principalId
    principalType: 'ServicePrincipal'
  }
}

resource acaEnv 'Microsoft.App/managedEnvironments@2023-05-01' = {
  name: acaEnvName
  location: location
  properties: {
    workloadProfiles: [{ name: 'Consumption'; workloadProfileType: 'Consumption' }]
  }
}

resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: appName
  location: location
  identity: {
    type: 'UserAssigned'
    userAssignedIdentities: { '${identity.id}': {} }
  }
  properties: {
    managedEnvironmentId: acaEnv.id
    configuration: {
      ingress: { external: true; targetPort: 8000; transport: 'auto' }
      registries: [{ server: acr.properties.loginServer; identity: identity.id }]
    }
    template: {
      containers: [
        {
          name: 'main'
          image: 'mcr.microsoft.com/azuredocs/containerapps-helloworld:latest'
          resources: { cpu: json('0.5'); memory: '1.0Gi' }
          env: [
            { name: 'AZURE_CLIENT_ID'; value: identity.properties.clientId }
            { name: 'ENV'; value: environment }
          ]
        }
      ]
      scale: { minReplicas: 0; maxReplicas: 10 }
    }
  }
}

output acrLoginServer string = acr.properties.loginServer
output acrName string = acr.name
output appIdentityClientId string = identity.properties.clientId
output deployIdentityClientId string = githubDeployIdentity.properties.clientId
