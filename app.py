"""Entry point for local development and Flask CLI (migrations).

Customer support agent: RAG answers from Pinecone + conversation history in SQLite.
"""

from backend import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True, port=5000)
