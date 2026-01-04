import asyncio
from onlysq import AsyncOnlySq, OnlySq


async def async_stream_example():
    async with AsyncOnlySq(api_key="openai", model="gpt-4o-mini") as client:
        messages = [
            {"role": "user", "content": "Write a one-line story about AI."},
        ]
        async for chunk in client.stream(messages):
            delta = chunk.get("choices", [{}])[0].get("delta", {})
            content = delta.get("content")
            if content:
                print(content, end="", flush=True)
    print()


def sync_stream_example():
    with OnlySq(api_key="openai", model="gpt-4o-mini") as client:
        messages = [
            {"role": "user", "content": "Write a one-line story about AI (sync)."},
        ]
        for chunk in client.stream(messages):
            delta = chunk.get("choices", [{}])[0].get("delta", {})
            content = delta.get("content")
            if content:
                print(content, end="", flush=True)
    print()


if __name__ == "__main__":
    print("--- ASYNC STREAM ---")
    asyncio.run(async_stream_example())

    print("--- SYNC STREAM ---")
    sync_stream_example()
