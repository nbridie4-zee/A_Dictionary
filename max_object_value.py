def max_object_value(data):
    max_key = None
    max_value = None
    
    for key, value in data.items():
        if max_value is None or value > max_value:
            max_value = value
            max_key = key
    
    return [max_key, max_value]
