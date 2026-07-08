"""
Official-style Streamable HTTP client example.

Start a server first, for example:
    uv run example/01_full_feature_server.py

Then run:
    uv run example/02_streamable_http_client.py
"""

import asyncio

from mcp import ClientSession, types
from mcp.client.streamable_http import streamable_http_client


async def main() -> None:
    async with streamable_http_client("http://127.0.0.1:8040/mcp") as (
        read_stream,
        write_stream,
        _,
    ):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            tools = await session.list_tools()
            print("Tools:", [tool.name for tool in tools.tools])

            resources = await session.list_resources()
            print("Resources:", [resource.uri for resource in resources.resources])

            prompts = await session.list_prompts()
            print("Prompts:", [prompt.name for prompt in prompts.prompts])

            add_result = await session.call_tool("add", {"a": 2, "b": 5})
            print("add() unstructured:", add_result.content[0].text)
            print("add() structured:", add_result.structuredContent)

            weather_result = await session.call_tool("get_weather", {"city": "Shanghai"})
            print("weather structured:", weather_result.structuredContent)

            greeting_result = await session.read_resource("greeting://Codex")
            resource = greeting_result.contents[0]
            if isinstance(resource, types.TextResourceContents):
                print("resource text:", resource.text)

            prompt_result = await session.get_prompt("summarize_city", {"city": "Shanghai"})
            print("prompt messages:", len(prompt_result.messages))


if __name__ == "__main__":
    asyncio.run(main())
