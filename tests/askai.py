import asyncio
from onlysq import AsyncOnlySq, OnlySq


print("-" * 10 + " ASYNC " + "-" * 10)


async def main_async():
    async with AsyncOnlySq() as c:
        c.set_system("You are a friendly assistant")
        print(await c.ask("hi"))
        full = await c.ask_raw("Solve this complex logic puzzle: ...", reasoning="high")
        msg = full["choices"][0]["message"]
        print("Thinking:", msg.get("reasoning_content"))
        print("Answer:", msg.get("content"))


asyncio.run(main_async())

print("-" * 10 + " SYNC " + "-" * 10)


def main_sync():
    with OnlySq() as c:
        c.set_system("You are a friendly assistant")
        print(c.ask("hi"))

        full = c.ask_raw("Solve this complex logic puzzle: ...", reasoning="high")
        msg = full["choices"][0]["message"]
        print("Thinking:", msg.get("reasoning_content"))
        print("Answer:", msg.get("content"))


if __name__ == "__main__":
    main_sync()
