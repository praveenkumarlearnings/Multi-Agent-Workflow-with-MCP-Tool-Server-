import json
import re

def verdict(raw: str, evidence: str, answer: str) -> tuple[bool,str]:
    try:
        obj = json.loads(raw.strip())
        if not isinstance(obj, dict) or type(obj.get('valid')) is not bool:
            raise ValueError('Invalid schema')
        feedback = str(obj.get('feedback',''))[:1000]
    except (ValueError, TypeError):
        return False, 'Validator did not return valid JSON.'
    citations = set(re.findall(r'\[(D\d+)\]', answer))
    allowed = set(re.findall(r'"id"\s*:\s*"(D\d+)"', evidence))
    if not citations or not citations <= allowed:
        return False, 'Use only citations present in the retrieved evidence.'
    return obj['valid'], feedback

def route(valid: bool, attempt: int, limit: int) -> str:
    return 'finish' if valid else ('retry' if attempt < limit else 'finish')
