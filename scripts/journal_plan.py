#!/usr/bin/env python3
"""Offline journal selection and review ledger. No network, no manuscript input."""
import argparse
import json
import re
from pathlib import Path

if __package__:
    from .find_passages import clean, lookup
else:
    from find_passages import clean, lookup

DATA = json.loads((Path(__file__).resolve().parents[1] /
                   "references/journals.json").read_text(encoding="utf-8"))
JOURNALS = DATA["journals"]
PROFILES = DATA["profiles"]


def key(name):
    if not isinstance(name, str):
        raise ValueError("A journal must be a title, abbreviation or ISSN")
    return re.sub(r"[\W_]+", "", re.sub(r"^the\s+", "", clean(name).replace("&", " and ")))


def make_index():
    index = {}
    for code, rec in JOURNALS.items():
        for name in [code, rec["title"], rec["nlm"], *rec["aliases"], *rec["issn"]]:
            if not key(name) or index.setdefault(key(name), code) != code:
                raise ValueError("Conflicting journal name: " + name)
    return index


INDEX = make_index()


def resolve(names):
    if not isinstance(names, (list, tuple)):
        raise ValueError("Expected a list of journal names")
    codes = []
    for name in names:
        code = INDEX.get(key(name))
        if not code:
            raise ValueError(f"Unknown or ambiguous journal {name!r}. Check NLM and search manually.")
        if code not in codes:
            codes.append(code)
    return codes


def ordered(profile, prefer=(), only=()):
    if prefer and only:
        raise ValueError("Choose either preferred or exclusive journals")
    specified = resolve(only or prefer)
    if len(specified) > 10:
        raise ValueError("More than 10 specified journals: retain the full list and plan manually.")
    if only:
        return specified
    return list(dict.fromkeys(specified + PROFILES[profile]["journals"]))[:10]


def selector(codes):
    return "(" + " OR ".join(f'"{c}"[ta]' for c in codes) + ")" if codes else ""


def sentence_key(text):
    # Preserve numbers, internal punctuation and statistical operators.
    value = clean(text).strip(" .!?。！？“”‘’「」『』'\"")
    if not value:
        raise ValueError("Missing source sentence")
    return value


def coverage(review):
    """Match reviewed source sentences to individual draft sentences.

    Selected external quotes have already passed lookup. Repeat occurrences
    retain their reading notes but contribute once to a given target.
    """
    matches = {task: {} for task in review["tasks"]}
    supplied = review.get("supplied", [])
    pending, ids = [], set()

    def assign(text, links, source):
        if not isinstance(links, dict):
            raise ValueError("Provide a transfer note for each linked sentence")
        for task, note in links.items():
            if task not in matches or not isinstance(note, str) or not note.strip():
                raise ValueError("Check target sentence and transfer note for " + source)
            matches[task].setdefault(sentence_key(text), source)

    for item in supplied:
        sid = item["id"]
        if not sid.strip() or sid in ids or not clean(item["text"]):
            raise ValueError("Supply unique occurrence IDs and nonempty source sentences")
        ids.add(sid)
        if not item.get("note", "").strip():
            pending.append(sid)
            continue
        assign(item["text"], item.get("links", {}), "A/" + sid)

    quotes = set()
    for entry in review.get("selected", []):
        links = entry.get("also", {})
        if not isinstance(links, dict) or entry["task"] in links:
            raise ValueError("Use also for different target sentences")
        assign(entry["quote"], {entry["task"]: entry["use"], **links}, "E/" + entry["id"])
        quotes.add(sentence_key(entry["quote"]))
    return (len(quotes), {t: list(v.values()) for t, v in matches.items()}, pending)


def verified(review, searched):
    """Count only human-checked, in-scope bodies. Never infer reading from hits."""
    if "journals" in review and set(resolve(review["journals"])) != set(searched):
        raise ValueError("Use the same journals for searched and journals, or omit journals")
    if not review.get("tasks") or any(not t.strip() for t in review["tasks"]):
        raise ValueError("Name the writing tasks")
    papers = []
    for p in review["papers"]:
        code = INDEX.get(key(p.get("journal", "")))
        if p.get("checked") is True and p.get("in_scope") is True and code in searched:
            papers.append(dict(p, journal=code))
    results = lookup(dict(review, papers=papers, journals=searched))
    if results["errors"]:
        raise ValueError("Recheck selected passages: " + " / ".join(results["errors"]))
    counted = [i for i, status in results["records"]
               if status in ("candidate", "no phrase hit, read manually")]
    return counted, *coverage(review)


def plan(profile, *, start=5, prefer=(), only=(), target=10, minimum=None, review=None):
    if start not in (3, 5) or type(target) is not int or target < 1:
        raise ValueError("Use start 3 or 5 and a positive article target")
    if minimum is None:
        minimum = min(5, target)
    if type(minimum) is not int or minimum < 1:
        raise ValueError("At least one confirmed example is required")
    codes = ordered(profile, prefer, only)
    boundaries = sorted({min(x, len(codes)) for x in (start, 5, 8, 10)})
    groups = [codes[a:b] for a, b in zip([0] + boundaries, boundaries)]
    searched, read, selected, links, pending = [], [], 0, {}, []
    if review is not None:
        searched = resolve(review["searched"])
        if set(searched) != set(codes[:len(searched)]):
            raise ValueError("Searched journals must cover a prefix of this plan. Check your profile and priority.")
        read, selected, links, pending = verified(review, searched)
    next_codes = next(([c for c in group if c not in searched]
                       for group in groups if not set(group) <= set(searched)), [])
    missing = [task for task, refs in links.items() if len(refs) < 3]
    below_goal = [task for task, refs in links.items() if len(refs) < 5]
    journal_min = min(5, len(codes))
    ready = (len(searched) >= journal_min and len(read) >= target
             and selected >= minimum and not missing)
    if pending:
        status, next_codes = "read_supplied", []
    elif ready and (not below_goal or not next_codes):
        status, next_codes = "complete", []
    elif not next_codes:
        status = "report_gap"
    else:
        status = "search"
    return dict(profile=profile, scope="only" if only else "priority", stages=groups,
                status=status, searched=searched, read_ids=read, verified_articles=len(read),
                target_articles=target, verified_examples=selected, minimum_examples=minimum,
                minimum_journals=journal_min, unread_supplied=pending,
                sentence_sources=links, uncovered_tasks=missing, below_goal=below_goal,
                remaining_articles=max(0, target-len(read)),
                remaining_examples=max(0, minimum-selected), next_journals=next_codes,
                pubmed_filter=selector(next_codes),
                next_details=[dict(abbreviation=c, title=JOURNALS[c]["title"],
                                   focus=JOURNALS[c]["focus"]) for c in next_codes])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", choices=PROFILES, nargs="?")
    parser.add_argument("--start", type=int, choices=[3, 5], default=5)
    parser.add_argument("--target", type=int, default=10)
    parser.add_argument("--minimum", type=int)
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument("--only", action="append", default=[])
    scope.add_argument("--prefer", action="append", default=[])
    parser.add_argument("--review", type=Path)
    opts = vars(parser.parse_args())
    if not opts["profile"]:
        if opts["only"] or opts["prefer"] or opts["review"]:
            parser.error("Choose a profile")
        for code, rec in PROFILES.items():
            print(code, rec["name"], " / ".join(rec["journals"][:3]))
        return
    try:
        if opts["review"]:
            opts["review"] = json.loads(opts["review"].read_text(encoding="utf-8-sig"))
        print(json.dumps(plan(**opts), ensure_ascii=False, indent=2))
    except (ValueError, KeyError, TypeError, AttributeError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
