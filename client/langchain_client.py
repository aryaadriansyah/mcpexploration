from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio

async def main():
    #create an instance of MultiServerMCPClient
    client = MultiServerMCPClient(
        #MCP server configuration (JSON)
        {
            "data_fetch_mcp_stdio": {
                "transport": "stdio",
                "command": r"/home/arya/sandbox/mcpexploration/.venv/bin/python",
                "args": [r"/home/arya/sandbox/mcpexploration/server/mcpserver.py"]
            },
            "data_fetch_mcp_http":{
                "transport": "streamable-http",
                "url": "http://localhost:8050/mcp"
            }
        }
    )

    tools = await client.get_tools()
    print("Available tools:", tools)

if __name__ == "__main__":
    asyncio.run(main())