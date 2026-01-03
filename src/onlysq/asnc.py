import aiohttp
import json

class AsyncOnlySq:

    def __init__(self, api_key: str = "openai"):
        self._base_url = "https://api.onlysq.ru/ai/openai"
        self._api_key = api_key
        self._session = None

    async def __aenter__(self):
        self._session = aiohttp.ClientSession(
            headers={"Authorization": f"Bearer {self._api_key}"}
        )
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self._session.close()

    async def ask(self, model: str = None, messages: list[dict] = [], **kwargs) -> dict:
        if not self._session:
            raise RuntimeError("Используйте 'async with AsyncOnlySq(...) as client:'")
        if not model:
            raise ValueError("Model is none.")
        if messages == []:
            raise ValueError("Messages is clear.")

        payload = {
                "model": model,
                "messages": messages,
                **kwargs
        }
        async with self._session.post(self._base_url + "/chat/completions", json=payload) as request:
            request.raise_for_status()
            response = await request.json()
            return response

