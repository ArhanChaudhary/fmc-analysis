#!/usr/bin/env python3
"""Build report/WRITEUP.md and report/EXAMPLES.md from writeup.md and examples.md:
{{ table() }} and {= number =} from env.py, [[T123]] to dated Discord links, the contents table from the headings.

usage: assemble.py"""
import os
import re
import sys

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
import env  # noqa: E402
import links  # noqa: E402

ROOT = os.path.join(B, "..", "..", "..", "report")
DESC = {
    "The short version": "The answer: the count rule, the edge rule, what is new, what is confirmed.",
    "What was asked": "The question, and the parts the server asked before.",
    "The edges after the premove": "**e + 4 − 2b**; at a glance without a quarter turn of the premove's axis; how the count moves; what it's worth.",
    "How many EOs make a switch pay": "**The count rule** 1 − 2^(−count/16), by 3- and 4-movers; the NISS EO's edges; the server's thresholds.",
    "The claims, checked": "Everything said on the server that the numbers or the proofs can check.",
    "What this does not cover": "Limits.",
    "Appendix: how it was computed, and what is proved in Lean": "The engine, the checks, the Lean theorems by name.",
}


def build(src, dst, contents):
    doc = open(os.path.join(B, src)).read()

    def one(m):
        v = eval(m.group(1), env.ENV)
        return v if isinstance(v, str) else str(v)

    doc = re.sub(r"\{\{\s*(.+?)\s*\}\}", lambda m: m.group(0) if m.group(1) == "CONTENTS" else one(m), doc)
    doc = re.sub(r"\{=\s*(.+?)\s*=\}", one, doc)
    used = []
    doc = links.expand(doc, used)
    if contents:
        def anchor(h):
            return re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-")

        rows = ["| Section | What is in it |", "|---|---|"]
        for h in re.findall(r"(?m)^## (.+)$", doc):
            k = re.sub(r"^\d+\. ", "", h)
            assert k in DESC, h
            rows.append(f"| [{h}](#{anchor(h)}) | {DESC[k]} |")
        doc = doc.replace("{{CONTENTS}}", "\n".join(rows))
    left = re.findall(r"\{\{[^}]*\}\}|\[\[[^\]]*\]\]|\{=[^=]*=\}", doc)
    assert not left, left[:5]
    os.makedirs(ROOT, exist_ok=True)
    with open(os.path.join(ROOT, dst), "w") as fh:
        fh.write(doc)
    print(dst, len(doc.split("\n")), "lines", len(doc), "bytes; links:", len(used))


build("writeup.md", "WRITEUP.md", True)
build("examples.md", "EXAMPLES.md", False)
