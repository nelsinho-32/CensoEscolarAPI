import json


def read(fileName):
    try:
        with open(fileName, "r", encoding="utf-8") as file:
            data = json.load(file)
        return data
    except FileNotFoundError:
        return []


def write(fileName, data):
    with open(fileName, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
