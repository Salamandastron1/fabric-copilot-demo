from azure.storage.filedatalake.aio import DataLakeServiceClient
from app.config import settings
from app.dependencies.auth import get_credential


def get_onelake_client() -> DataLakeServiceClient:
    credential = get_credential()
    return DataLakeServiceClient(
        account_url=settings.FABRIC_ONELAKE_ACCOUNT_URL,
        credential=credential,
    )
