"""Chat agent: RAG context + customer support replies via OpenAI."""

from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
from pydantic import BaseModel

from backend.config import CHAT_MODEL, RESTAURANT_NAME, SUPPORT_ASSISTANT_PROMPT
from backend.services.knowledge import search_relevant_context

load_dotenv()


class ChatTurnResult(BaseModel):
    reply: str


def load_system_prompt(context: str) -> str:
    template = SUPPORT_ASSISTANT_PROMPT.read_text(encoding="utf-8")
    return template.format(restaurant_name=RESTAURANT_NAME, context=context)


def chat_turn(user_message: str, history: list[dict]) -> dict:
    context = search_relevant_context(user_message)
    if not context.strip():
        raise ValueError("No knowledge found in Pinecone. Run: python scripts/ingest.py")

    llm = ChatOpenAI(model=CHAT_MODEL, temperature=0.3).with_structured_output(
        ChatTurnResult
    )

    messages = [SystemMessage(content=load_system_prompt(context))]
    for turn in history:
        role, content = turn.get("role"), turn.get("content", "")
        if role == "user":
            messages.append(HumanMessage(content=content))
        elif role == "assistant":
            messages.append(AIMessage(content=content))
    messages.append(HumanMessage(content=user_message))

    result: ChatTurnResult = llm.invoke(messages)

    return {"reply": result.reply}
