"""
Focused FastMCP example based on the stable python-sdk v1.x examples.

Run:
    uv run example/01_full_feature_server.py

Then connect with an MCP client to:
    http://127.0.0.1:8040/mcp
"""

from pydantic import BaseModel, Field

from mcp.server.fastmcp import FastMCP


class WeatherReport(BaseModel):
    city: str = Field(description="Requested city name")
    temperature_c: float = Field(description="Temperature in Celsius")
    condition: str = Field(description="Weather condition summary")


mcp = FastMCP(
    "StudyServer",
    host="127.0.0.1",
    port=8040,
    stateless_http=True,
    json_response=True,
)


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b


@mcp.tool()
def get_weather(city: str) -> WeatherReport:
    """Return structured weather data for a city."""
    return WeatherReport(
        city=city,
        temperature_c=24.5,
        condition="sunny",
    )


@mcp.resource("greeting://{name}")
def greeting(name: str) -> str:
    """Return a greeting resource."""
    return f"Hello, {name}! This content came from a resource."


@mcp.prompt()
def summarize_city(city: str) -> str:
    """Prompt template example."""
    return f"Please summarize the current status of the city {city}."


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
