import asyncio
import pytest
pytest.importorskip('langgraph')
from app.workflow import execute
from app.tracing import Trace

class FakeModel:
    def __init__(self): self.calls=0
    async def generate(self, system, prompt):
        if 'planner' in system: return 'RAG'
        if 'researcher' in system: return 'RAG retrieves documents [D1].'
        self.calls+=1
        return '{"valid":'+('true' if self.calls>1 else 'false')+',"feedback":"check"}'

async def tool(query): return '[{"id":"D1","text":"RAG retrieves documents."}]'

def test_retry():
    result=asyncio.run(execute('Explain RAG',FakeModel(),tool,Trace('test'),3))
    assert result['validated'] and result['attempts']==2

def test_bounded():
    result=asyncio.run(execute('Explain RAG',FakeModel(),tool,Trace('test'),1))
    assert not result['validated'] and result['attempts']==1
