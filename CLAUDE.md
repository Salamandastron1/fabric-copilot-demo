# Microsoft Fabric Development Instructions

This project uses Microsoft Fabric for data engineering, warehousing, and analytics.

## Authentication

All Fabric operations require Azure AD authentication:

```bash
az login
az account get-access-token --resource https://api.fabric.microsoft.com
az account get-access-token --resource https://database.windows.net
```

## Fabric REST APIs

All Fabric operations use the REST APIs at: https://learn.microsoft.com/rest/api/fabric/articles/

## Developer Patterns

- **OneLake**: Treat as ADLS Gen2 via `azure-storage-file-datalake`
- **SQL**: Use `sqlcmd (Go)` with `-G` for Entra auth, or SQLAlchemy + aioodbc with token injection
- **KQL**: Use `az rest --method POST --url "${CLUSTER_URI}/v1/rest/mgmt" --resource "https://kusto.kusto.windows.net"`
- **Power BI**: Two audiences — Fabric API (`api.fabric.microsoft.com`) vs Datasets API (`analysis.windows.net/powerbi/api`)

## Workloads

### Data Engineering (Spark)
- Lakehouse: Delta tables, Spark, file management
- Notebooks: PySpark with mssparkutils
- Docs: https://learn.microsoft.com/fabric/data-engineering/lakehouse-overview

### Data Warehouse (SQL)
- T-SQL warehouse with limited surface area
- Docs: https://learn.microsoft.com/fabric/data-warehouse/data-warehousing

### Real-Time Intelligence (KQL)
- Eventstreams + KQL Database for time-series
- Docs: https://learn.microsoft.com/fabric/real-time-intelligence/overview

### Business Intelligence (Power BI)
- Semantic Models via DAX, XMLA, TMDL
- Docs: https://learn.microsoft.com/power-bi/connect-data/service-datasets-understand

## Best Practices

### Must
- Use Delta Lake format for Lakehouse tables
- Include time filters in KQL queries
- Handle credentials via environment variables or Key Vault
- Use parameterized notebooks and pipelines

### Prefer
- Medallion architecture (Bronze/Silver/Gold)
- REST APIs for programmatic management
- Incremental processing over full refreshes
- `sqlcmd (Go)` over ODBC sqlcmd

### Avoid
- Hardcoded workspace/item IDs
- SELECT * without LIMIT on large tables
- Long-running transactions in Warehouse
- Unbounded streaming queries
