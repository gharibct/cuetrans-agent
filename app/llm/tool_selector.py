import json
from openai import OpenAI

from app.retrieval.search_tools import search_tools
from app.tools.registry import TOOLS

from app.llm.session_state import save_pending, get_pending, clear_pending
from app.cache.conversation_store import get_history

client = OpenAI()

def get_tool_definition(tool_name: str) -> dict | None:
    for tool in TOOLS:
        if tool["name"] == tool_name:
            return tool
    return None


def validate_required_fields(tool_name: str, arguments: dict) -> list[str]:
    tool = get_tool_definition(tool_name)

    if not tool:
        return []

    missing = []

    for field in tool.get("required", []):
        value = arguments.get(field)

        if value is None or value == "":
            missing.append(field)

    return missing


def build_missing_input_message(missing_fields: list[str]) -> str:
    readable = ", ".join(missing_fields)

    return f"Please provide the missing required information: {readable}."

def select_tool(session_id: str, question: str):
    candidate_tools = search_tools(question)

    history = get_history(session_id)

    history_text = "\n".join(
        [
            f"{msg['role']}: {msg['content']}"
            for msg in history[-10:]
        ]
    )

    prompt = f"""
You are a tool selector.

Conversation History:

{history_text}

User question:
{question}

Available tools:
{json.dumps(candidate_tools, indent=2)}

Select the best tool and extract arguments.

Rules:
- Return only valid JSON
- Do not explain
- Use only one tool
- If a value is not present, use null
- Dates must be returned in YYYY-MM-DD format when possible

Output format:
{{
  "tool_name": "",
  "arguments": {{}}
}}
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    selected = json.loads(response.choices[0].message.content)

    tool_name = selected.get("tool_name")
    arguments = selected.get("arguments", {})

    missing_fields = validate_required_fields(tool_name, arguments)

    if missing_fields:
        return {
            "status": "needs_input",
            "tool_name": tool_name,
            "arguments": arguments,
            "missing_fields": missing_fields,
            "message": build_missing_input_message(missing_fields)
        }

    return {
        "status": "ready",
        "tool_name": tool_name,
        "arguments": arguments
    }


def handle_user_message(session_id: str, user_message: str):
    pending = get_pending(session_id)

    # Second message: user is answering missing fields
    if pending:
        old_args = pending["arguments"]

        fill_prompt = f"""
Previous arguments:
{json.dumps(old_args, indent=2)}

Missing fields:
{json.dumps(pending["missing_fields"])}

User reply:
{user_message}

Extract only the missing field values.

Return JSON only.
Example:
{{
  "from_date": "2026-05-01",
  "to_date": "2026-05-31"
}}
"""

        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[{"role": "user", "content": fill_prompt}],
            temperature=0
        )

        new_args = json.loads(response.choices[0].message.content)
        merged_args = {**old_args, **new_args}

        missing_fields = validate_required_fields(
            pending["tool_name"],
            merged_args
        )

        if missing_fields:
            pending["arguments"] = merged_args
            pending["missing_fields"] = missing_fields
            save_pending(session_id, pending)

            return {
                "status": "needs_input",
                "tool_name": pending["tool_name"],
                "arguments": merged_args,
                "missing_fields": missing_fields,
                "message": build_missing_input_message(missing_fields)
            }

        clear_pending(session_id)

        return {
            "status": "ready",
            "tool_name": pending["tool_name"],
            "arguments": merged_args
        }

    # First message
    selected = select_tool(session_id,user_message)

    if selected["status"] == "needs_input":
        save_pending(session_id, selected)

    return selected

# if __name__ == "__main__":
#     question = "How many journey plans for driver Ravi?"

#     result = select_tool(question)

#     print(json.dumps(result, indent=2))

if __name__ == "__main__":
    session_id = "user-1"

    print(json.dumps(handle_user_message(
        session_id,
        "How many journey plans for driver Ravi?"
    ), indent=2))

    print(json.dumps(handle_user_message(
        session_id,
        "From 2026-05-01 to 2026-05-31"
    ), indent=2))