def overall_function(event , type="basic", *tags, **details):
    print(f"Event: {event} detected !")
    print(f"Event type: {type}")
    print(f"Tags: {tags}")
    print(f"Details: {details}")

overall_function("Security Breach", "severe", "cyber attack", 12032, code=342, address_code=532312)
overall_function("Security Breach", "severe", 12032, 342, 532312)
