# Python MCP SDK 研究笔记

这个目录放的是基于 `modelcontextprotocol/python-sdk` 稳定版 `v1.x`
整理出来的一组聚焦示例。

## 这个 SDK 最值得注意的点

1. `FastMCP` 是主要的高层 API。
   它覆盖了 tools、resources、prompts、transport，以及常见的 server
   侧能力。

2. `streamable-http` 是更推荐的生产传输方式。
   官方文档和示例整体更偏向 `stateless_http=True` 和
   `json_response=True` 这组配置，因为更容易部署和扩展。

3. 这个 SDK 不只是“工具调用”。
   server 侧有三种一等能力：
   - tools
   - resources
   - prompts

4. 共享依赖是官方明确支持的模式。
   `lifespan` API 可以让 server 在启动时创建一次共享状态，并通过
   `Context` 注入到请求处理中。

5. client 侧示例设计得很克制。
   官方 client 示例主要演示：
   - 初始化 session
   - 列出 tools/resources/prompts
   - 调用 tool
   - 读取 resource
   - 通过 `stdio` 或 `streamable-http` 连接

## 为什么这里要单独放本地示例

这个仓库已经有一个“真实业务”的文档搜索 MCP server，入口在
[main.py](../main.py)。
这里的示例更窄、更偏研究用途：

1. `01_full_feature_server.py`
   展示一个最小但完整的 FastMCP 形态：
   tool + resource + prompt + structured output。

2. `02_streamable_http_client.py`
   展示官方风格的 HTTP client 怎么检查并调用一个 server。

3. `03_lifespan_server.py`
   展示 typed shared-context 模式。这个能力如果只看 quickstart，
   很容易被忽略。

## 后续建议可以继续补的方向

1. 增加一个“多个 MCP server 挂到同一个 ASGI app” 的示例。
2. 增加一个面向浏览器客户端的 CORS + `Mcp-Session-Id` 示例。
3. 增加一个和 `openai-agents-sdk` 结合的示例。
4. 增加一个 low-level server 示例，覆盖 FastMCP 之外的协议钩子能力。
