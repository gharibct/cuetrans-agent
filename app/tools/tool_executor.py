from app.tools.journey_tools import (
    count_journeys,
    list_journeys
)

TOOL_MAP = {
    "count_journeys": count_journeys,
    "list_journeys": list_journeys
}


def execute_tool(tool_name: str, arguments: dict):
    tool = TOOL_MAP.get(tool_name)

    print(f"Executing tool: {tool_name} with arguments: {arguments}")

    if not tool:
        raise Exception(f"Tool not found: {tool_name}")

    return tool(**arguments)