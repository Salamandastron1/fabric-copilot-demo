# Fabric Copilot Demo

> **DISCLAIMER: Sample code — not supported by Microsoft.**
> This repository is provided as an example only. It is not an official Microsoft product and is not supported.

A demonstration of AI-powered development workflows for Microsoft Fabric using GitHub Copilot, Claude Code, and the [Skills for Fabric](https://github.com/microsoft/skills-for-fabric) framework.

## What This Shows

1. **FastAPI server** connecting to Fabric OneLake + SQL Endpoints with Managed Identity auth
2. **Medallion architecture** notebooks (Bronze → Silver → Gold) for Spark/PySpark
3. **Infrastructure as Code** via Bicep (Container Apps, ACR, Managed Identity, OIDC)
4. **Skills-for-Fabric integration** for cross-tool AI agent compatibility
5. **MCP server** config for Power BI query execution from AI agents

## Architecture

- **Framework**: FastAPI (Python 3.11)
- **Compute**: Azure Container Apps
- **Auth**: Managed Identity (User-Assigned) + OIDC for GitHub Actions
- **Data (Files)**: OneLake via `azure-storage-file-datalake` (ADLS Gen2 protocol)
- **Data (SQL)**: Fabric Warehouse/Lakehouse SQL Endpoint via SQLAlchemy + aioodbc
- **BI**: Power BI Semantic Models (Direct Lake) via TMDL

## Prerequisites

- Python 3.11+: https://www.python.org/downloads/
- Azure CLI: https://learn.microsoft.com/cli/azure/install-azure-cli
- sqlcmd (Go): `winget install sqlcmd` / `brew install sqlcmd`
- Docker Desktop: https://www.docker.com/products/docker-desktop/

## Quick Start

```bash
# 1. Clone
git clone <repo-url> && cd fabric-copilot-demo

# 2. Configure
cp .env.example .env
# Fill in your Fabric workspace details

# 3. Install
pip install -r requirements.txt

# 4. Run locally (uses az login credentials)
az login
uvicorn app.main:app --reload

# 5. Test endpoints
curl http://localhost:8000/health
curl http://localhost:8000/test-sql
curl http://localhost:8000/test-onelake
```

## Fabric Setup

```bash
# Authenticate
az login
az account get-access-token --resource https://api.fabric.microsoft.com

# Discover workspaces
az rest --method get --resource "https://api.fabric.microsoft.com" \
  --url "https://api.fabric.microsoft.com/v1/workspaces"
```

## Infrastructure

```bash
az group create --name rg-fabric-demo-dev --location eastus
az deployment group create \
  --resource-group rg-fabric-demo-dev \
  --template-file infra/main.bicep \
  --parameters githubOrg="<org>" githubRepo="<repo>"
```

## CI/CD

- **Push to `main`** → Deploys to Development environment
- **Release (Tag)** → Deploys to Production environment
- Uses OIDC (no client secrets)

## Documentation

### Azure Services
- Azure Container Apps: https://learn.microsoft.com/azure/container-apps/
- Azure Container Registry: https://learn.microsoft.com/azure/container-registry/
- Managed Identities: https://learn.microsoft.com/azure/active-directory/managed-identities-azure-resources/overview

### Microsoft Fabric
- OneLake Overview: https://learn.microsoft.com/fabric/onelake/onelake-overview
- SQL Endpoint: https://learn.microsoft.com/fabric/data-warehouse/sql-endpoint
- Fabric REST APIs: https://learn.microsoft.com/rest/api/fabric/articles/

### SDKs
- FastAPI: https://fastapi.tiangolo.com/
- SQLAlchemy: https://docs.sqlalchemy.org/
- Azure Identity SDK: https://learn.microsoft.com/python/api/overview/azure/identity-readme
- Azure DataLake Storage SDK: https://learn.microsoft.com/python/api/overview/azure/storage-file-datalake-readme
- Skills for Fabric: https://github.com/microsoft/skills-for-fabric

## License

MIT License
