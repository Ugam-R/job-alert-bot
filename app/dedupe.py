import hashlib
import re


def normalize(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (text or "").lower()).strip()


def make_hash(title: str, company: str) -> str:
    key = f"{normalize(company)}|{normalize(title)}"
    return hashlib.sha1(key.encode()).hexdigest()
