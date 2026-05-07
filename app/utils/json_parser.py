import json


def extract_json(response: str):

    try:

        start = response.find("{")
        end = response.rfind("}") + 1

        json_string = response[start:end]

        return json.loads(json_string)

    except Exception:

        return None