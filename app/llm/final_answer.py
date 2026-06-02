from openai import OpenAI

client = OpenAI()


def generate_final_answer(question: str, tool_name: str, arguments: dict, tool_result: dict):
    prompt = f"""
User question:
{question}

Tool used:
{tool_name}

Tool arguments:
{arguments}

Tool result:
{tool_result}

Write a short, clear answer for the user.
Do not invent anything.
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    return response.choices[0].message.content