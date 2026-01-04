import asyncio
from onlysq import AsyncOnlySq


tools = [
    {
        "type": "function",
        "function": {
            "name": "get_crypto_price",
            "description": "Получить текущую цену криптовалюты",
            "parameters": {
                "type": "object",
                "properties": {
                    "symbol": {
                        "type": "string",
                        "description": "Тикер криптовалюты, например TON",
                    }
                },
                "required": ["symbol"],
            },
        },
    }
]


async def test_tools():
    async with AsyncOnlySq(api_key="openai", model="gpt-4o-mini") as client:
        print("--- Тест Tool Calls ---")

        messages = [
            {"role": "user", "content": "Сколько сейчас стоит TON?"},
        ]
        response = await client.conversation(
            messages=messages,
            tools=tools,
            tool_choice="auto",
        )

        message = response["choices"][0]["message"]

        if "tool_calls" in message:
            print("Модель решила вызвать функцию!")
            for tool_call in message["tool_calls"]:
                func_name = tool_call["function"]["name"]
                args = tool_call["function"]["arguments"]
                print(f"Функция: {func_name}")
                print(f"Аргументы: {args}")
        else:
            print("Модель не вызвала функцию. Ответ:")
            print(message.get("content"))


if __name__ == "__main__":
    asyncio.run(test_tools())
