# Multi-Agent Workflow with MCP Tool Server

A personal learning prototype for evidence-based research using three role-specific Bedrock prompts orchestrated by LangGraph, a real MCP stdio tool server, FastAPI, and optional CloudWatch Logs. Not a production deployment or company project.

## Architecture

```mermaid
flowchart TD
 A[POST /research] --> B[Planner]
 B --> C[Researcher]
 C --> M[MCP client and tool server]
 M --> C
 C --> D[Validator]
 D -->|Invalid and attempts remain| C
 D -->|Valid or attempts exhausted| E[Response]
 B -. trace .-> F[CloudWatch Logs]
 C -. trace .-> F
 D -. trace .-> F
```

The researcher calls a fixed, allowlisted MCP search tool; the model does not autonomously select arbitrary tools. The local knowledge corpus contains seven short AI engineering facts, not live web search. The validator combines LLM judgment with citation-ID checks; this does not prove factual accuracy. Invalid answers are withheld after a bounded number of attempts.

## Windows setup (Python 3.11 recommended)

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python -m pytest -q
```

Configure AWS credentials using a short-lived AWS CLI profile or IAM Identity Center; never commit credentials. Set AWS_PROFILE in your shell if needed. Verify with `aws sts get-caller-identity`. Select a Bedrock region and model ID that your account can invoke; the example Nova Lite ID is not guaranteed available in every account/region. IAM needs bedrock:InvokeModel for the chosen model or inference profile. Requests cost money.

CloudWatch is off by default. To enable, create the log group specified in .env in the same region, set a retention policy, and set CLOUDWATCH_ENABLED=true. Grant logs:CreateLogStream and logs:PutLogEvents on the relevant log group/stream. No prompt, answer or evidence content is deliberately logged by the trace module. Delivery failures are reported separately and do not invalidate an answer. Use CloudWatch Logs Insights:

```
fields @timestamp, trace_id, step, latency_ms, status
| filter trace_id = "YOUR_TRACE_ID"
| sort @timestamp asc
```

## Run

```powershell
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000/docs and execute POST /research with `{"question":"How does LangGraph use conditional edges?"}`. GET /health reports service process status, not AWS connectivity. The MCP server is spawned automatically. To smoke-test the MCP transport independently of AWS:

```powershell
python -c "import asyncio; from app.mcp_client import search_docs; print(asyncio.run(search_docs('LangGraph')))"
```

Check supported queries, an unsupported query, retry limits, trace IDs, and CloudWatch delivery. Response includes answer, validated, attempts, trace_id, steps, cloudwatch_delivered. No actual AWS calls have been tested in the packaging environment.

## Files

- app/workflow.py: graph nodes, conditional routing and retry bounds
- app/mcp_server.py / mcp_client.py: actual MCP stdio server and client
- app/knowledge.py: sample corpus and keyword search
- app/bedrock.py: asynchronous wrapper over Boto3 Converse
- app/validation.py: structured verdict and citation checks
- app/tracing.py: event timing and optional CloudWatch delivery
- app/main.py: API
- tests/: core and mocked workflow tests

## Verification and limitations

Six core tests passed in the packaging environment; workflow tests were skipped because LangGraph was unavailable there. MCP and LangGraph integration, dependency installation, Windows subprocess behavior, live Bedrock and CloudWatch have not been tested. Install dependencies and run all tests locally. This prototype has no authentication, rate limiting, durable state, external research sources, or production deployment. Do not expose it publicly. LLM validation can be wrong. A failed validator format triggers a retry. Search is simple keyword matching. Model responses and latency vary; no performance improvement is claimed without measurement.

## GitHub

Clone https://github.com/praveenkumarlearnings/Multi-Agent-Workflow-with-MCP-Tool-Server-.git and copy these files into the clone without replacing .git. Run `git status`, `git add .`, `git diff --cached --stat`, `git commit -m "Add multi-agent MCP research prototype"`, `git push origin HEAD`. Verify .env is ignored. Do not backdate commits or describe this as earlier professional work.

## References

- https://github.com/modelcontextprotocol/python-sdk
- https://docs.langchain.com/oss/python/langgraph/overview
- https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference.html
- https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutLogEvents.html



[![M8ven Score](https://m8ven.ai/badge/mcp/praveenkumarlearnings-multi-agent-workflow-with-mcp-tool-server-huu3pj?v=fbd24a3017d949f4455c8f576a9543ed)](https://m8ven.ai/mcp/praveenkumarlearnings-multi-agent-workflow-with-mcp-tool-server-huu3pj?s=readme)


