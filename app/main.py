from uuid import uuid4
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from app.bedrock import Bedrock
from app.mcp_client import search_docs
from app.tracing import Trace
from app.workflow import execute
from app.config import LOG_ENABLED

app = FastAPI(title='Multi-Agent MCP Research Workflow')

class ResearchRequest(BaseModel):
    question: str = Field(min_length=3,max_length=2000)

@app.get('/health')
def health():
    return {'status':'ok','cloudwatch_enabled':LOG_ENABLED}

@app.post('/research')
async def research(request: ResearchRequest):
    trace = Trace(str(uuid4()))
    try:
        result = await execute(request.question, Bedrock(), search_docs, trace)
    except Exception:
        await trace.flush()
        raise HTTPException(status_code=502,detail={'message':'Workflow failed; inspect server logs and AWS configuration.','trace_id':trace.trace_id})
    delivered = await trace.flush()
    return {**result,'trace_id':trace.trace_id,'steps':trace.events,'cloudwatch_delivered':delivered}
