"""Conservative literal matching for local manuscript and quotation checks."""
import re
import unicodedata


def normal(text):
    return " ".join(unicodedata.normalize("NFC", text).split())


# Do not match the leading part of a decimal, percentage or scientific notation.
NUMBER_END = (
    r"(?![., ]\d| ?[%‰％]"
    r"| ?[×x·*] ?10(?:\b|[⁺⁻⁰¹²³⁴⁵⁶⁷⁸⁹])"
    r"| ?(?:\^|\*\*) ?[+−-]?\d|[⁺⁻][⁰¹²³⁴⁵⁶⁷⁸⁹])"
)


def contains(text, part, *, strict_edges=False):
    """Match literal text. Published excerpts require both outer word boundaries."""
    if not isinstance(text, str) or not isinstance(part, str) or not any(c.isalnum() for c in part):
        return False
    phrase = normal(part)
    left = r"(?<!\w)" if strict_edges or re.match(r"\w", phrase) else ""
    right = r"(?!\w)" if strict_edges or re.search(r"\w$", phrase) else ""
    if phrase[0].isdigit() or re.match(r"\.\d", phrase):
        # A leading minus sign belongs to the number, even across a thin space.
        left += r"(?<!\d[., ])(?<![+−±-])(?<![+−±-] )(?<!\.)(?<!\d)"
    if phrase[-1].isdigit():
        right += NUMBER_END
    elif re.search(r"\d[.,]$", phrase):
        right += r"(?!\d)"
    return bool(re.search(left + re.escape(phrase) + right, normal(text)))


def sentences(text):
    """Split ordinary manuscript prose, keeping decimal points and common abbreviations."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    start = 0
    stops = r"\n[ \t]*\n|[。！？][”’」』）]*|[.!?][”’\"')\]]*(?=\s|$)"
    for stop in re.finditer(stops, text):
        if stop.group() == "." and re.search(
            r"\b(?:figs?|eqs?|refs?|vs|e\.g|i\.e|et al)$", text[start:stop.start()], re.I
        ):
            continue
        yield text[start:stop.end()]
        start = stop.end()
    if start < len(text):
        yield text[start:]
