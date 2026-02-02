def key_pair(dict1, dict2, key):
    return [dict1[key], dict2[key]]

d1 = {"name": "Zinhle", "age": 23}
d2 = {"name": "Faith", "age": 25}

print(key_pair(d1, d2, "name"))
print(key_pair(d1, d2, "age"))
