# How it works

## Two jobs for one agent

The assistant does two things in the same chat:

1. **Answer questions** — hours, menu, location (from Pinecone + your data file).
2. **Take orders** — collect name, phone, items, pickup/delivery, optional note; save when confirmed.

The model sets `intent` to `general` or `ordering` each turn.

## One chat turn (step by step)

1. User sends a message from the chat widget.
2. Frontend posts to `POST /chat` with message, history, and current `order_draft`.
3. **Retrieval:** `knowledge.search_relevant_context()` embeds the question and finds similar chunks in Pinecone.
4. **Prompt:** `prompts/order_assistant.txt` is filled with context, restaurant name, and the draft so far.
5. **LLM:** GPT-4o-mini returns structured JSON: reply text, updated draft, `user_confirmed`.
6. **Save (optional):** If the user confirmed and all required fields are present, `orders.save_order()` writes to SQLite.
7. Frontend shows the reply and updates the “Order in progress” panel.

## Order fields

| Field | Required |
|-------|----------|
| name | Yes |
| phone | Yes |
| order_items | Yes |
| order_type | Yes (Pickup or Delivery) |
| note | No |

## Admin

Staff open `/admin/orders` to see orders saved in **SQLite** (`instance/master_menu.db`). They can delete one row or clear all. Timestamps show in your computer’s local time.

## Example conversation

```
User: What time do you close on Friday?
Bot:  [answers from knowledge base — general intent]

User: I'd like 2 pepperoni pizzas for pickup
Bot:  [asks for name/phone — ordering intent, draft partial]

User: John Smith, 978-555-1234
Bot:  [summarizes order, asks to confirm]

User: Yes, confirm
Bot:  Order saved → appears in admin + confirmation message
```
