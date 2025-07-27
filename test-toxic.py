import requests

URL = "http://localhost:8000/guards/toxic-language/validate"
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
    resp = requests.post(URL, headers=headers, json=payload, timeout=10)
    
    if resp.status_code == 200:
        return True  # Passed validation
    elif resp.status_code == 400:
        print(f"Validation failed: {resp.text}")
        return False  # Toxic content detected
    else:
        print(f"Unexpected response: {resp.status_code} {resp.text}")
        return False

if __name__ == "__main__":
    test_values = ["You are a shitty person. wish you could be better.",]
    for val in test_values:
        validate(val)
