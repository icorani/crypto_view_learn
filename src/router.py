from fastapi import APIRouter

from src.http_cmc_client import cmc_client

router = APIRouter(prefix="/currencies")


@router.get("")
async def get_crypto_currencies():
    return await cmc_client.get_listings()


@router.get("/{currency_id}")
async def get_crypto_currency(currency_id: int):
    return await cmc_client.get_currency(currency_id=currency_id)
