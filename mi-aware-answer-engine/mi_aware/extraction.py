import re
from dataclasses import dataclass
from typing import Set

YEAR_REGEX = re.compile(r"\b(19\d{2}|20\d{2})\b")


@dataclass
class ExtractedFacts:
    facts: Set[str]


def extract_facts(text: str) -> ExtractedFacts:
    facts = set()
    for match in YEAR_REGEX.findall(text):
        facts.add(match)
    return ExtractedFacts(facts=facts)