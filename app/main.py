from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncEngine
from app.dependencies.database import get_db_engine
from app.dependencies.onelake import get_onelake_client


class AppState:
    engine: AsyncEngine = None


state = AppState()


@asynccontextmanager
async def lifespan(app: FastAPI):
    state.engine = await get_db_engine()
    yield
    if state.engine:
        await state.engine.dispose()


app = FastAPI(title="Fabric Copilot Demo", lifespan=lifespan)


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/test-sql")
async def test_sql():
    if not state.engine:
        raise HTTPException(status_code=500, detail="Database engine not initialized")
    async with state.engine.connect() as conn:
        result = await conn.execute(text("SELECT 1"))
        return {"result": result.scalar()}


@app.get("/test-onelake")
async def test_onelake():
    client = get_onelake_client()
    filesystems = []
    async for fs in client.list_file_systems():
        filesystems.append(fs.name)
    return {"filesystems": filesystems}
