# Frontend — Master Menu

HTML templates for the **Master Menu** restaurant site and admin panel.

| Path | Purpose |
|------|---------|
| `templates/index.html` | Public Master Menu site + floating chat (Powered by Master Menu) |
| `templates/admin/orders.html` | Staff order dashboard |

The browser calls the Flask API (`POST /chat`). No separate frontend build step.

Orders are stored in **SQLite** on the server (`instance/master_menu.db`), not in the browser.
