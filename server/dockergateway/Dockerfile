FROM python:3.11-slim

#install uv and uvx
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

#set working directory to /app
WORKDIR /app

#pre-install tool into /usr/local/bin so they are globally accessible 
#this avoids 'uvx' needing to download them inside the container
RUN uv tool install duckduckgo-mcp-server
RUN uv tool install agentic_terminal_arya

#install FastMCP and other dependencies
RUN pip install fastmcp

#copy entire project into the container
COPY . .

#ensure the uv tools path is in the system path
ENV PATH="/root/.local/bin:${PATH}"

#run the gateway using the module path
CMD ["python", "-u", "app/mcpgateway.py"]