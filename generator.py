import requests
from prompts import TESTCASE_PROMPT

def generate_testcases(requirement):

    prompt = TESTCASE_PROMPT.format(
        requirement=requirement
    )

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    print(response.json())
    return response.json()["response"]