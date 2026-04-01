from azure.identity.aio import DefaultAzureCredential
from azure.core.credentials import AccessToken
from app.config import settings
import logging

logger = logging.getLogger(__name__)


def get_credential() -> DefaultAzureCredential:
    if settings.AZURE_CLIENT_ID:
        return DefaultAzureCredential(managed_identity_client_id=settings.AZURE_CLIENT_ID)
    return DefaultAzureCredential()


async def get_token(scope: str) -> AccessToken:
    credential = get_credential()
    async with credential:
        token = await credential.get_token(scope)
    return token
