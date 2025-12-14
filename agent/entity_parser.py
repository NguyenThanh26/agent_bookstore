import re

def extract_number(text: str):
    match = re.search(r"\d+", text)
    return int(match.group()) if match else None
