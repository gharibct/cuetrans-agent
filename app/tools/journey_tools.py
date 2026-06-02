def count_journeys(
    driver_name=None,
    vehicle_no=None,
    from_date=None,
    to_date=None
):
    return {
        "count": 127,
        "driver_name": driver_name,
        "from_date": from_date,
        "to_date": to_date
    }


def list_journeys(
    driver_name=None,
    route=None,
    vehicle_no=None,
    from_date=None,
    to_date=None
):
    return [
        {
            "journey_no": "JP-1001",
            "driver_name": driver_name
        }
    ]