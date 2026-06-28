from fastmcp import FastMCP

#create instance of FastMCP
mcp = FastMCP()

@mcp.tool()
def fetch():
    '''This function fetch data from some source and return it as a dictionary.'''
    #simulate some data fetched from somewhere
    '''You can make some API calls here'''
    return {"data": "Hello, MCP!"}

@mcp.tool()
def process():
    '''This function starts a process and returns a message indicating that the process has started.'''
    return {"data": "Process has started!"}

if __name__ == "__main__":
    #run the FastMCP server
    mcp.run(transport="stdio")