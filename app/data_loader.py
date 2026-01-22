import json
import csv
from typing import List, Dict


def load_faq_from_json(path: str) -> List[Dict[str, str]]:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data


def load_faq(path: str) -> List[Dict[str, str]]:
    """Load FAQ from JSON or CSV based on file extension.

    Returns a list of objects with `question` and `answer` keys.
    """
    if path.lower().endswith(".json"):
        return load_faq_from_json(path)
    elif path.lower().endswith(".csv"):
        faqs = []
        with open(path, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                faqs.append({"question": row.get("question", ""), "answer": row.get("answer", "")})
        return faqs
    else:
        raise ValueError("Unsupported file format. Use .json or .csv")
