from app.llm.tool_selector import handle_user_message
from app.tools.tool_executor import execute_tool
from app.llm.final_answer import generate_final_answer
from app.cache.conversation_store import add_message, get_history

def process_message(session_id: str, user_message: str):
    add_message(session_id, "user", user_message)
    selection = handle_user_message(session_id, user_message)

    if selection["status"] == "needs_input":
        add_message(session_id, "assistant", selection["message"])
        return {
            "status": "needs_input",
            "message": selection["message"],
            "missing_fields": selection["missing_fields"]
        }

    tool_result = execute_tool(
        selection["tool_name"],
        selection["arguments"]
    )

    answer = generate_final_answer(
        user_message,
        selection["tool_name"],
        selection["arguments"],
        tool_result
    )

    add_message(session_id, "assistant", answer)
    return {
        "status": "completed",
        "answer": answer,
        "tool_name": selection["tool_name"],
        "tool_result": tool_result
    }


if __name__ == "__main__":
    session_id = "user-1"

    while True:
        user_message = input("\nYou: ")

        if user_message.lower() in ["exit", "quit"]:
            break

        response = process_message(session_id, user_message)

        print("\nAI:", response["message"] if response["status"] == "needs_input" else response["answer"])