

def transform_data(data):

    transformed = {}

    transformed["device_id"] = str(data["device_id"]).upper()

    transformed["temperature"] = float(data["temperature"])

    transformed["humidity"] = float(data["humidity"])

    transformed["battery_level"] = int(data.get("battery_level", 100))

    transformed["timestamp"] = data["timestamp"]

    transformed["ingestion_status"] = "Processed"

    return transformed
