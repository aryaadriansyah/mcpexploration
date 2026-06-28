from fastmcp import FastMCP

#create instance of FastMCP
mcp = FastMCP()

@mcp.tool()
def fetch():
    '''HTTP version: This function fetch data from some source and return it as a dictionary.'''
    #simulate some data fetched from somewhere
    '''You can make some API calls here'''
    return {"data": "Hello, MCP via HTTP!"}

@mcp.tool()
def process():
    '''HTTP version: This function starts a process and returns a message indicating that the process has started.'''
    return {"data": "Process via HTTP has started!"}

if __name__ == "__main__":
    #run the FastMCP server using HTTP transport
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8050)