
schema_version = 1

expected_fields = {
    "device_id",
    "temperature",
    "humidity",
    "timestamp"
}

def detect_schema_drift(data):

    global schema_version

    incoming_fields = set(data.keys())

    new_fields = incoming_fields - expected_fields
    missing_fields = expected_fields - incoming_fields

    if new_fields or missing_fields:

        schema_version += 1

        print("SCHEMA CHANGE DETECTED!")
        print("New fields:", new_fields)
        print("Missing fields:", missing_fields)
        print("Current Schema Version:", schema_version)

        expected_fields.update(new_fields)

    else:
        print("Schema is unchanged.")
        print("Current Schema Version:", schema_version)

    return new_fields, missing_fields
