

def validate_data(data):

    errors = []

    if not data.get("device_id"):
        errors.append("Device ID is missing")

    if not 0 <= data["temperature"] <= 100:
        errors.append("Invalid temperature")

    if not 0 <= data["humidity"] <= 100:
        errors.append("Invalid humidity")

    if not 0 <= data["battery_level"] <= 100:
        errors.append("Invalid battery level")

    if errors:
        print("DATA VALIDATION FAILED!")
        for error in errors:
            print(error)
        return False

    print("Data validation successful!")
    return True
