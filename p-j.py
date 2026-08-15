import json
data = {
    "name": "Tom",
    "age": 22
}

text = json.dumps(data, ensure_ascii=False)

print(text)

data = json.loads(text)