"""Run as a subprocess over stdio; do not print to stdout."""
from mcp.server.fastmcp import FastMCP
from app.knowledge import search, DOCS

mcp = FastMCP('research-knowledge')

@mcp.tool()
def search_docs(query: str, limit: int = 4) -> list[dict]:
    """Search the curated AI engineering knowledge base."""
    return search(query, limit)

@mcp.tool()
def get_doc(document_id: str) -> dict:
    """Retrieve a document by its ID, such as D1."""
    return {'id': document_id, 'text': DOCS[document_id]} if document_id in DOCS else {'error': 'Unknown document'}

if __name__ == '__main__':
    mcp.run(transport='stdio')
