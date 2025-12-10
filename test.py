import requests

URL = "http://localhost:8000/guards/name-case/validate"

headers = {
    "accept": "application/json",
    "Content-Type": "application/json",
    "x-openai-api-key": "dummy"
}

def validate(value: str) -> bool:
    payload = {
        "llmOutput": value,
        "numReasks": 0,
        "promptParams": {},
        "llmApi": ""
    }
    try:
        resp = requests.post(URL, headers=headers, json=payload, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        # If validation fails, 'validation_passed' may be False or in 'failures'
        return data
    except Exception:
        raise Exception

if __name__ == "__main__":
    test_values = ["John Doe", "john doe", "JANE DOE"]

    for val in test_values:
        result = validate(val)
        print(f"{val}: {result}")


