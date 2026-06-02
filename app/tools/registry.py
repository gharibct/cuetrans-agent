from app.config import PRODUCT_CODE

TOOLS = [
    {
        "product_code": PRODUCT_CODE,
        "name": "count_journeys",
        "description": "Count journey plans by driver, vehicle, status, date range, origin and destination",
        "category": "journey",
        "parameters": [
            "driver_name",
            "vehicle_no",
            "from_date",
            "to_date"
        ],
        "required": ["from_date", "to_date"]
    },

    {
        "product_code": PRODUCT_CODE,
        "name": "list_journeys",
        "description": "List journey plans using filters like driver, route, vehicle, date range and status",
        "category": "journey",
        "parameters": [
            "driver_name",
            "route",
            "vehicle_no",
            "from_date",
            "to_date"
        ],
        "required": ["from_date", "to_date"]
    }
]