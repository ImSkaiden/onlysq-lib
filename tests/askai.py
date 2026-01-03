from onlysq import AsyncOnlySq
import asyncio

async def main():
    async with AsyncOnlySq() as c:
        print(await c.ask("qwen3-235b-a22b", [{"role":"user","content":"hi"}]))

asyncio.run(main())
