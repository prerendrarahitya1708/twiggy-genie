# Architecture
One Python service (app.py): commerce functions, MCP server and Genie agent share the same tool functions. SQLite storage.
- Guardrails live in code: allergen/diet check in add_to_cart and search, budget and ₹2,000 checks in preview_order.
- place_order needs an unexpired confirmation id bound to the exact cart. In Genie it also needs a "yes" in a later turn.
- Restaurant descriptions are never returned by any tool (prompt injection defence).
- ETA = prep minutes + 3 min per km. Order status advances one stage per minute.
