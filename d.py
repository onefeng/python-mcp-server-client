import asyncio
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

async def run():
    async with streamable_http_client('http://127.0.0.1:8020/mcp') as (r, w, _):
        async with ClientSession(r, w) as session:
            await session.initialize()
            result = await session.call_tool('get_docs', {
                'query': 'handoffs overview',
                'library': 'openai-agents-sdk',
            })
            print(result)

asyncio.run(run())