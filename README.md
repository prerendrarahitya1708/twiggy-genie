# Twiggy Genie
Run: `pip install -r requirements.txt && LLM_KEY=... uvicorn app:app`
MCP: `<url>/mcp` (Streamable HTTP, `Authorization: Bearer <token>`).
Test token: `curl -X POST <url>/api/eval/token -d '{"diet":"veg","allergens":["peanut"],"city":"Bengaluru","budget":500}'`
Eval: `python eval.py <url>`

## Eval results
(paste the summary line of eval.py here)
