"""Chat agent: RAG context + structured order extraction via OpenAI."""

import json
from typing import Literal, Optional

from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field

from backend.config import CHAT_MODEL, ORDER_ASSISTANT_PROMPT, RESTAURANT_NAME
from backend.services.knowledge import search_relevant_context
from backend.services.orders import ORDER_FIELDS, draft_is_complete, merge_draft

load_dotenv()


class OrderDraftUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    order_items: Optional[str] = None
    order_type: Optional[str] = None
    note: Optional[str] = None


class ChatTurnResult(BaseModel):
    reply: str
    intent: Literal["general", "ordering"]
    order_draft: OrderDraftUpdate
    user_confirmed: bool


def load_system_prompt(context: str, order_draft: dict) -> str:
    template = ORDER_ASSISTANT_PROMPT.read_text(encoding="utf-8")
    draft_json = json.dumps({k: order_draft.get(k) for k in ORDER_FIELDS}, indent=2)
    return template.format(
        restaurant_name=RESTAURANT_NAME,
        order_draft_json=draft_json,
        context=context,
    )


def chat_turn(
    user_message: str,
    history: list[dict],
    order_draft: dict | None,
) -> dict:
    context = search_relevant_context(user_message)
    if not context.strip():
        raise ValueError("No knowledge found in Pinecone. Run: python scripts/ingest.py")

    merged_draft = merge_draft(order_draft, None)
    llm = ChatOpenAI(model=CHAT_MODEL, temperature=0.3).with_structured_output(
        ChatTurnResult
    )

    messages = [SystemMessage(content=load_system_prompt(context, merged_draft))]
    for turn in history:
        role, content = turn.get("role"), turn.get("content", "")
        if role == "user":
            messages.append(HumanMessage(content=content))
        elif role == "assistant":
            messages.append(AIMessage(content=content))
    messages.append(HumanMessage(content=user_message))

    result: ChatTurnResult = llm.invoke(messages)
    updated_draft = merge_draft(merged_draft, result.order_draft.model_dump())

    return {
        "reply": result.reply,
        "intent": result.intent,
        "order_draft": updated_draft,
        "user_confirmed": result.user_confirmed,
        "order_complete": draft_is_complete(updated_draft),
    }
