import json
import queue
from datetime import datetime

from schema_manager import detect_schema_drift
from transformation import transform_data
from validation import validate_data
from storage import save_data
from monitoring import (
    log_schema_change,
    log_data_error,
    log_success
)

sensor_queue = queue.Queue()

sensor_data = [
    {
        "device_id": "D101",
        "temperature": "32",
        "humidity": 60,
        "timestamp": str(datetime.now()),
        "battery_level": 85
    },
    {
        "device_id": "D102",
        "temperature": "28",
        "humidity": 55,
        "timestamp": str(datetime.now()),
        "battery_level": 90
    },
    {
        "device_id": "D103",
        "temperature": "35",
        "humidity": 150,
        "timestamp": str(datetime.now()),
        "battery_level": 75
    }
]
for sensor in sensor_data:
    sensor_queue.put(json.dumps(sensor))

print("IOT DATA INGESTION PIPELINE")
print("---------------------------")

while not sensor_queue.empty():

    received_message = sensor_queue.get()
    data = json.loads(received_message)

    print("\nRECEIVED DATA:")
    print(data)

    print("\nSCHEMA DRIFT CHECK:")
    new_fields, missing_fields = detect_schema_drift(data)

    if new_fields or missing_fields:
        log_schema_change(
            f"Schema changed for {data['device_id']}"
        )

    print("\nDATA TRANSFORMATION:")
    transformed_data = transform_data(data)
    print(transformed_data)

    print("\nDATA VALIDATION:")
    is_valid = validate_data(transformed_data)

    if is_valid:
        save_data(transformed_data)
        log_success(
            f"Data stored for {data['device_id']}"
        )
    else:
        log_data_error(
            f"Invalid data from {data['device_id']}"
        )

print("\nALL SENSOR RECORDS PROCESSED!")
