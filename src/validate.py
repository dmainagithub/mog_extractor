def validate_data(data):
    # Age validation
    try:
        if data.get("age") and int(data["age"]) > 120:
            data["age"] = None
    except:
        data["age"] = None

    # Blood pressure validation
    try:
        if data.get("bp_systolic") and int(data["bp_systolic"]) > 300:
            data["bp_systolic"] = None
    except:
        data["bp_systolic"] = None

    return data