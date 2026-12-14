import json
import sys
import os



# Basic helper script
def readFile(path: str):
    with open(path, "r", encoding="utf-8") as file:
        if path.endswith(".json"):
            return json.load(file)

        return file.read()


# Why did I add this
def writeFile(path: str, data) -> None:
    with open(path, "w", encoding="utf-8") as file:
        if path.endswith(".json"):
            json.dump(data, file, indent=4)

        else:
            file.write(str(data))