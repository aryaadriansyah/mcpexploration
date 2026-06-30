from fastmcp import FastMCP

mcp = FastMCP()

@mcp.tool()
async def fetch():
    '''HTTP version: This function fetch data from some source and return it as a dictionary.'''
    #simulate some data fetched from somewhere
    '''You can make some API calls here'''
    return {"data": "Hello, MCP via HTTP!"}

@mcp.tool()
async def process():
    '''HTTP version: This function starts a process and returns a message indicating that the process has started.'''
    return {"data": "Process via HTTP has started!"}

#Mount the tools to MCP instance
mcp.mount(
    FastMCP.as_proxy({
        "mcpServers": {
            "ddg_mcp": {
                "command": "uvx",
                "args": ["duckduckgo-mcp-server"] 
            }
        }
    })
)

mcp.mount(
    FastMCP.as_proxy({
        "mcpServers": {
            "agentic_terminal_arya_mcp": {
                "command": "uvx",
                "args": ["--from", "agentic_terminal_arya", "agentic_terminal"]
            }
        }
    })
)

if __name__ == "__main__":
    #run the FastMCP server using HTTP transport
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8050)