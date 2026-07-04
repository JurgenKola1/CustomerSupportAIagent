# Frontend

| Path | Purpose |
|------|---------|
| `templates/index.html` | Public restaurant site + chat widget |
| `templates/admin/conversations.html` | Staff conversation list |
| `templates/admin/conversation_detail.html` | Full chat thread view |

Conversations are stored in **SQLite** on the server (`instance/master_menu.db`), not in the browser. The browser only keeps a `session_id` in `sessionStorage` to group messages into one conversation.
