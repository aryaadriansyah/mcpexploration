from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio

async def main():
    #create an instance of MultiServerMCPClient
    client = MultiServerMCPClient(
        #MCP server configuration (JSON)
        {
            "data_fetch_mcp_stdio": {
                "transport": "stdio",
                "command": r"/home/arya/repo/mcpexploration/.venv/bin/python",
                "args": [r"/home/arya/repo/mcpexploration/server/mcpserver.py"]
            },
            "data_fetch_mcp_http":{
                "transport": "streamable-http",
                "url": "http://localhost:8050/mcp"
            },
            "duckduckgo_mcp_http":{
                "transport": "stdio",
                "command": "uvx",
                "args": ["duckduckgo-mcp-server"]
            },
            "agentic_terminal_mcp_stdio":{
                "transport": "stdio",
                "command": "uvx",
                "args": ["--from", "agentic_terminal_arya", "agentic_terminal"]
            }
        }
    )

    tools = await client.get_tools()
    print("Number of available tools:", len(tools))
    for tool in tools:
        print("Tool name:", tool.name)
        if (tool.name == "search"):
            result = await tool.ainvoke({"query": "What is the capital of France?"})
            print("Search result:", result)

if __name__ == "__main__":
    asyncio.run(main())