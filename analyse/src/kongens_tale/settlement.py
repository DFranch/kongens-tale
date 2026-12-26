"""Decide whether a bookmaker selection would have paid out on a speech text.

Bookmakers settle on the published text and require the exact wording. A selection
may list alternative forms, written in one of these ways:

    "Krig/-en"              -> krig, krigen          (suffix added to the first form)
    "Grøn/-ne omstilling"   -> grøn omstilling, grønne omstilling
    "Krig / Krigen"         -> krig, krigen          (full alternatives)
    "Folk(et)"              -> folk, folket          (optional ending)

Only the listed forms count: "Danmarks" does not count for "Danmark", and
"rigsfællesskabet" does not count for "fællesskab".

Assumptions (not confirmed by any bookmaker's rules): matching ignores upper and
lower case, and a hyphenated word in the text is one word.
"""
from __future__ import annotations

import re

TOKEN = re.compile(r"[0-9A-Za-zÀ-ÖØ-öø-ÿ]+(?:[-'’][0-9A-Za-zÀ-ÖØ-öø-ÿ]+)*")


def tokenize(text: str) -> list[str]:
    """Lower-cased words of a text; hyphenated words stay together."""
    return [t.lower().replace("’", "'") for t in TOKEN.findall(text)]


def accepted_forms(selection: str) -> list[tuple[str, ...]]:
    """The word sequences that make a selection a winner."""
    raw: list[str] = []
    for part in _split_alternatives(selection.strip()):
        raw.extend(_expand_parentheses(part))
    forms: list[tuple[str, ...]] = []
    for form in raw:
        toks = tuple(tokenize(form))
        if toks and toks not in forms:
            forms.append(toks)
    return forms


def _split_alternatives(sel: str) -> list[str]:
    if "/" not in sel:
        return [sel]
    head, rest = sel.split("/", 1)
    rest = rest.strip()
    if rest.startswith("-"):
        # "Grøn/-ne omstilling": the suffix ends at the first space, the tail is shared.
        suffix, _, tail = rest[1:].partition(" ")
        tail = (" " + tail) if tail else ""
        head = head.strip()
        # "Abdicere/-er" means "abdicerer": a suffix that repeats the word's final
        # vowel replaces it. Consonants double normally ("Tak/-ke" is "takke").
        if suffix and head[-1:].lower() in "aeiouyæøå" and suffix[0].lower() == head[-1].lower():
            inflected = head + suffix[1:]
        else:
            inflected = head + suffix
        return [head + tail, inflected + tail]
    return [head.strip()] + _split_alternatives(rest)


def _expand_parentheses(form: str) -> list[str]:
    m = re.search(r"\(([^)]*)\)", form)
    if not m:
        return [form]
    without = form[:m.start()] + form[m.end():]
    with_ = form[:m.start()] + m.group(1) + form[m.end():]
    return _expand_parentheses(without) + _expand_parentheses(with_)


def count_occurrences(selection: str, tokens: list[str]) -> int:
    """How many times any accepted form of the selection occurs in the text."""
    forms = sorted(accepted_forms(selection), key=len, reverse=True)
    count, i, n = 0, 0, len(tokens)
    while i < n:
        for form in forms:
            if tuple(tokens[i:i + len(form)]) == form:
                count += 1
                i += len(form) - 1
                break
        i += 1
    return count


def is_said(selection: str, tokens: list[str]) -> bool:
    return count_occurrences(selection, tokens) > 0
