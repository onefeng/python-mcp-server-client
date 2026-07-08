"""
Typed lifespan example adapted from the official python-sdk docs.

Run:
    uv run example/03_lifespan_server.py
"""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from dataclasses import dataclass

from mcp.server.fastmcp import Context, FastMCP
from mcp.server.session import ServerSession


class FakeKnowledgeBase:
    def __init__(self, docs: dict[str, str]):
        self.docs = docs

    @classmethod
    async def create(cls) -> "FakeKnowledgeBase":
        return cls(
            docs={
                "mcp": "Model Context Protocol standardizes how models use tools and context.",
                "fastmcp": "FastMCP is the high-level Python API for building MCP servers.",
            }
        )

    async def close(self) -> None:
        return None

    def lookup(self, key: str) -> str:
        return self.docs.get(key, f"No entry found for {key}")


@dataclass
class AppContext:
    kb: FakeKnowledgeBase


@asynccontextmanager
async def lifespan(_: FastMCP) -> AsyncIterator[AppContext]:
    kb = await FakeKnowledgeBase.create()
    try:
        yield AppContext(kb=kb)
    finally:
        await kb.close()


mcp = FastMCP(
    "LifespanStudyServer",
    host="127.0.0.1",
    port=8041,
    stateless_http=True,
    json_response=True,
    lifespan=lifespan,
)


@mcp.tool()
def lookup_topic(topic: str, ctx: Context[ServerSession, AppContext]) -> str:
    """Read from shared typed application state."""
    return ctx.request_context.lifespan_context.kb.lookup(topic)


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
