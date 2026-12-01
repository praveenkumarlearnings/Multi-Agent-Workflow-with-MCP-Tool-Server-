"""Small, curated demonstration corpus. No live internet search."""
import re
DOCS = {
    'D1': 'RAG retrieves relevant external documents and supplies their content to a language model before generation.',
    'D2': 'LangGraph represents workflows as nodes, edges and shared state. Conditional edges can route failed validation back to a researcher.',
    'D3': 'MCP defines a protocol for discovering and invoking tools exposed by a server. A client can connect using stdio.',
    'D4': 'Amazon Bedrock provides APIs for invoking foundation models. The Converse API supports a common conversational interface for supported models.',
    'D5': 'CloudWatch Logs stores application logs. Trace identifiers correlate events from the same request, and latency measures elapsed execution time.',
    'D6': 'FastAPI exposes HTTP endpoints using Python type annotations and request validation.',
    'D7': 'Embeddings represent text as numerical vectors. Similarity search retrieves vectors that are close to a query vector.',
}

def search(query: str, limit: int = 4) -> list[dict]:
    words = set(re.findall(r'[a-z0-9]+', query.lower())) - {'a','the','is','what','how','and','to','of','in','for','does','can','explain','with'}
    scored = [(len(words & set(re.findall(r'[a-z0-9]+', content.lower()))), key, content) for key, content in DOCS.items()]
    return [{'id': key, 'text': content} for score, key, content in sorted(scored, reverse=True)[:max(1,min(limit,7))] if score > 0]
