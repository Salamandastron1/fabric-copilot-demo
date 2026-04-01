#!/usr/bin/env bash
# Fabric workspace setup helper — discover and connect to Fabric resources via CLI.
# Requires: az login, jq

set -euo pipefail

echo "=== Fabric Workspace Discovery ==="

# List workspaces
echo "Workspaces:"
az rest --method get \
  --resource "https://api.fabric.microsoft.com" \
  --url "https://api.fabric.microsoft.com/v1/workspaces" \
  | jq '.value[] | {id, displayName, type, capacityId}'

read -p "Enter workspace ID: " WS_ID

# List items in workspace
echo ""
echo "Items in workspace:"
az rest --method get \
  --resource "https://api.fabric.microsoft.com" \
  --url "https://api.fabric.microsoft.com/v1/workspaces/$WS_ID/items" \
  | jq '.value[] | {id, displayName, type}'

# Discover SQL endpoints
echo ""
echo "Lakehouses (SQL endpoints):"
az rest --method get \
  --resource "https://api.fabric.microsoft.com" \
  --url "https://api.fabric.microsoft.com/v1/workspaces/$WS_ID/lakehouses" \
  | jq '.value[] | {id, displayName, sqlEndpoint: .properties.sqlEndpointProperties.connectionString}'

echo ""
echo "Warehouses:"
az rest --method get \
  --resource "https://api.fabric.microsoft.com" \
  --url "https://api.fabric.microsoft.com/v1/workspaces/$WS_ID/warehouses" \
  | jq '.value[] | {id, displayName, connectionString: .properties.connectionString}'

echo ""
echo "Done. Copy the connection strings into your .env file."
