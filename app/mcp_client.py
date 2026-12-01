import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def search_docs(query: str) -> str:
    root = Path(__file__).resolve().parents[1]
    params = StdioServerParameters(command=sys.executable, args=['-m', 'app.mcp_server'], cwd=str(root))
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            if 'search_docs' not in {t.name for t in tools.tools}:
                raise RuntimeError('Required MCP tool not available')
            result = await session.call_tool('search_docs', {'query': query, 'limit': 4})
            if result.isError:
                raise RuntimeError('MCP tool returned an error')
            return '\n'.join(block.text for block in result.content if block.type == 'text')
