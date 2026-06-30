import json


def save_output(candidate, file_path):
    with open(file_path, "w") as file:
        json.dump(candidate, file, indent=4)