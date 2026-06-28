import os
from mcp.client.stdio import stdio_client
from mcp import ClientSession, StdioServerParameters, client
import asyncio

#path to the MCP server script
mcp_server_script = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "server/mcpserver.py")
print(mcp_server_script)

#create server parameter
server_params = StdioServerParameters(
    command = "python",
    args = [str(mcp_server_script)],
    env={}
)

#create a client
async def main():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            #fetch the tools
            tools = await session.list_tools()
            print("Available tools:", tools)

if __name__ == "__main__":
    asyncio.run(main())