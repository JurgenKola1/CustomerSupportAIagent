# How it works

## One job for the agent

The assistant answers customer questions about hours, menu, location, and policies using your knowledge base (Pinecone + your data file).

## One chat turn (step by step)

1. User sends a message from the chat widget.
2. Frontend posts to `POST /chat` with message, history, and `session_id` (browser session).
3. **Retrieval:** `knowledge.search_relevant_context()` embeds the question and finds similar chunks in Pinecone.
4. **Prompt:** `prompts/support_assistant.txt` is filled with context and restaurant name.
5. **LLM:** GPT-4o-mini returns a reply.
6. **Save:** User message and assistant reply are written to SQLite under that session’s conversation.
7. Frontend shows the reply.

## Sessions (per visitor)

Each browser tab gets a `session_id` stored in `sessionStorage`. All messages in that session belong to one conversation in the database. Staff can review them in admin.

## Admin

Staff open `/admin/conversations` to see all saved chats in **SQLite** (`instance/master_menu.db`). Click a conversation to read the full thread. Delete one or clear all. Timestamps show in your computer’s local time.

## Example conversation

```
User: What time do you close on Friday?
Bot:  [answers from knowledge base]

User: Do you have gluten-free pasta?
Bot:  [answers from knowledge base]

→ Full thread saved and visible in Admin → Conversations
```
