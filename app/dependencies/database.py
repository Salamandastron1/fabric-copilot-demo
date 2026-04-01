import struct
import aioodbc
from sqlalchemy.ext.asyncio import create_async_engine, AsyncEngine
from app.config import settings
from app.dependencies.auth import get_token

SQL_COPT_SS_ACCESS_TOKEN = 1256


async def get_db_engine() -> AsyncEngine:
    async def async_creator():
        token_obj = await get_token("https://database.windows.net/.default")
        token_bytes = token_obj.token.encode("utf-16le")
        token_struct = struct.pack(f"<I{len(token_bytes)}s", len(token_bytes), token_bytes)

        conn_str = (
            f"Driver={{ODBC Driver 18 for SQL Server}};"
            f"Server={settings.FABRIC_SQL_SERVER};"
            f"Database={settings.FABRIC_SQL_DATABASE};"
            "Encrypt=yes;TrustServerCertificate=no;Connection Timeout=30;"
        )
        return await aioodbc.connect(
            dsn=conn_str,
            attrs_before={SQL_COPT_SS_ACCESS_TOKEN: token_struct},
        )

    return create_async_engine(
        "mssql+aioodbc://",
        creator=async_creator,
        echo=(settings.ENV == "dev"),
    )
