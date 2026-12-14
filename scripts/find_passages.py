#!/usr/bin/env python3
"""Find passages in a local JSON corpus. This script makes no network requests."""
import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import urlsplit


def normal(s):
    return " ".join(unicodedata.normalize("NFC", s).split())


def clean(s):
    return normal(s).casefold()


def identifiers(p, *, allow_title_only=False):
    # Version identifiers may differ. A title collision requires manual review.
    doi = re.sub(r"^doi:\s*", "", clean(p.get("doi") or ""))
    resolver = re.match(r"^(?:https?://)?(?:dx\.)?doi\.org/", doi)
    if resolver:
        doi = re.split(r"[?#]", doi[resolver.end():], maxsplit=1)[0]
    pmid = str(p.get("pmid","")).strip()
    keys = set()
    if re.fullmatch(r"10\.\d{4,9}/\S+", doi):
        keys.add("doi:" + doi)
    if re.fullmatch("[1-9][0-9]*", pmid):
        keys.add("pmid:" + pmid)
    if (keys or allow_title_only) and isinstance(p.get("title"), str):
        title = re.sub(r"[\W_]", "", clean(p["title"]))
        if title:
            keys.add("title:" + title)
    return keys


def version_groups(papers, supplied):
    """Join all identifier links before ranking copies, including DOI–PMID bridges."""
    parent = {}

    def root(k):
        parent.setdefault(k, k)
        while parent[k] != k:
            parent[k] = parent[parent[k]]
            k = parent[k]
        return k

    excluded = set()
    for records, prior in ((papers, False), (supplied, True)):
        for p in records:
            keys = identifiers(p, allow_title_only=prior)
            if prior:
                if not keys:
                    raise ValueError("An already_read entry needs a DOI, PMID or title")
                excluded.update(keys)
            if keys:
                first = root(next(iter(keys)))
                for k in keys:
                    parent[root(k)] = first
    return {k: root(k) for k in parent}, {root(k) for k in excluded}


def eligible(p, journals, section):
    if not all(isinstance(p.get(k),str) and p[k].strip()
               for k in ("title","journal","url","id")) or not re.fullmatch(r"\d{4}",str(p.get("year",""))):
        return "missing metadata"
    if not identifiers(p):
        return "missing DOI or PMID"
    u=urlsplit(p["url"])
    if u.scheme not in ("http","https") or not u.hostname:
        return "missing article URL"
    if journals and clean(p["journal"]) not in journals:
        return "outside journal scope"
    if p.get("status") != "original":
        return "check publication status"
    if not any(valid(b,section) for b in p.get("blocks",[])):
        return "no eligible article body"
    return ""


def valid(b, section):
    return (b.get("kind") == "body" and clean(b.get("section","")) == section
            and b.get("location","").strip() and b.get("text","").strip())


def lookup(data):
    section=clean(data["section"])
    journals=set(map(clean,data.get("journals",[])))
    if not section or section in {"abstract","title","caption","references","supplement"}:
        raise ValueError("Select an article body section")
    tasks=data["tasks"]
    if not isinstance(tasks,dict) or not tasks or any(not isinstance(terms,list) or not terms or
            any(not isinstance(t,str) or not clean(t) for t in terms) for terms in tasks.values()):
        raise ValueError("Each writing task needs a list of search phrases")
    groups,banned=version_groups(data["papers"],data.get("already_read",[]))
    selected=data.get("selected",[])
    chosen={entry["id"] for entry in selected}
    seen=set()
    rows=[]
    hits=[]
    ids=set()
    # Prefer the selected eligible version, then task and paragraph coverage.
    def coverage(p):
        if eligible(p,journals,section):
            return (-1,0,0)
        blocks=[clean(b["text"]) for b in p["blocks"] if valid(b,section)]
        count=sum(any(re.search(r"(?<!\w)"+re.escape(clean(t))+r"(?!\w)",b)
                      for t in values for b in blocks) for values in tasks.values())
        return (p["id"] in chosen,count,len(blocks))
    for p in sorted(data["papers"],key=coverage,reverse=True):
        pid=p["id"]
        if pid in ids:
            raise ValueError("Duplicate record ID " + pid)
        ids.add(pid)
        reason=eligible(p,journals,section)
        group=groups[next(iter(identifiers(p)))] if not reason else None
        if group in banned:
            reason="already supplied"
        if group in seen:
            reason="duplicate or matching title, review"
        if reason:
            rows.append([pid,reason])
            continue
        seen.add(group)
        blocks=[b for b in p["blocks"] if valid(b,section)]
        for task, terms in tasks.items():
            ranked=[]
            for n,b in enumerate(blocks):
                body=clean(b["text"])
                words=[term for term in dict.fromkeys(map(clean,terms))
                       if re.search(r"(?<!\w)"+re.escape(term)+r"(?!\w)",body)]
                if words:
                    ranked.append((len(words),-n,words))
            for rank,(_,neg,terms_found) in enumerate(sorted(ranked,reverse=True)[:3],1):
                hits.append({"id":pid,"task":task,"rank":rank,"location":blocks[-neg]["location"],"matched":terms_found})
        rows.append([pid,"candidate" if any(h["id"]==pid for h in hits) else "no phrase hit, read manually"])
    # Author-selected extracts must be continuous and traceable to a specific paragraph.
    errors=[]
    used=set()
    for entry in selected:
        pid=entry["id"]
        key=pid+" / "+entry["task"]
        quote=normal(entry["quote"])
        if pid in used or not 6 <= len(quote.split()) <= 18:
            errors.append(key+" use one short passage of 6–18 words per paper")
        used.add(pid)
        if entry['task'] not in tasks or not any(k==pid and result in ("candidate","no phrase hit, read manually")
                                                 for k,result in rows):
            errors.append(key+" ineligible source or unknown task")
            continue
        p=next(p for p in data['papers'] if p['id']==pid)
        blocks=[b for b in p["blocks"] if valid(b,section) and b["location"]==entry["location"]]
        prefix=r"(?<!\w)" + (r"(?<!\d[.,])(?<!\d )" if quote[:1].isdigit() else "")
        suffix=r"(?!\w)" + (r"(?![., ]\d|[%‰])" if quote[-1:].isdigit() else "")
        if len(blocks)!=1 or not quote or not re.search(prefix+re.escape(quote)+suffix,normal(blocks[0]['text'])):
            errors.append(key+" check exact wording and paragraph")
        if not entry.get("limit","").strip() or not entry.get("use","").strip():
            errors.append(key+" state transfer and limit")
    return {"records":rows,"candidates":hits,"selected_checked":len(selected),
            "unmatched_tasks":[t for t in tasks if not any(h["task"]==t for h in hits)],
            "errors":errors}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("corpus",type=Path)
    try:
        result=lookup(json.loads(parser.parse_args().corpus.read_text(encoding="utf-8-sig")))
    except (OSError,ValueError,TypeError,KeyError,AttributeError) as exc:
        print("Invalid corpus:",exc,file=sys.stderr)
        return 2
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return int(bool(result["errors"]))


if __name__=="__main__":
    sys.exit(main())
