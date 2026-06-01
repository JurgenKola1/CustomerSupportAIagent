# Prompts

| File | Used by | Purpose |
|------|---------|---------|
| `order_assistant.txt` | `backend/services/agent.py` | System prompt for chat: Q&A + order collection |

Placeholders filled at runtime: `{restaurant_name}`, `{order_draft_json}`, `{context}`.

Edit this file to change tone, rules, or what the agent collects before confirming an order.
