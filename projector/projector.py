import json


def get_value(candidate, source):
    """
    Get a value from the candidate object.
    Supports list indexing like emails[0].
    """

    # Handle list indexing
    if "[" in source and "]" in source:
        field = source.split("[")[0]
        index = int(source.split("[")[1].split("]")[0])

        values = candidate.get(field, [])

        if isinstance(values, list) and len(values) > index:
            return values[index]

        return None

    return candidate.get(source)


def project_candidate(candidate, config_path):
    """
    Project a canonical candidate into the requested output schema.
    """

    with open(config_path, "r") as file:
        config = json.load(file)

    projected = {}

    for item in config["fields"]:

        output_field = item["path"]

        source_field = item.get("from", output_field)

        value = get_value(candidate, source_field)

        if value is None:

            if config.get("on_missing") == "null":
                projected[output_field] = None

            elif config.get("on_missing") == "omit":
                continue

        else:
            projected[output_field] = value

    return projected