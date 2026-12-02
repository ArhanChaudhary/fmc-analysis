"""Names the write-up sources can use in {= expression =} and {{ table() }} placeholders.  Every number comes from
research/out/results.json and examples.json (analysis.py, examples.py); nothing is typed by hand."""
import json
import os

B = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(B, "..", "..", "out")


def load(name):
    with open(os.path.join(OUT, name + ".json")) as fh:
        return json.load(fh)


R = load("results")
EX = load("examples")
EXACT = R["exact"]
PE = R["per_eo"]
SW = R["per_switch"]
EC = R["edge_checks"]
AXN = {"RL": "R/L", "UD": "U/D", "FB": "F/B"}
COLOUR = {"U": "white", "D": "yellow", "R": "red", "L": "orange", "F": "green", "B": "blue"}
HALF = 16
W3 = 3


def n(x):
    return f"{int(x):,}"


def pc(x, digits=1):
    """A share as a percentage, rounded once from full precision."""
    return f"{100 * x:.{digits}f}%"


def pm(r, digits=1):
    """A sampled rate [p, half-width, n] as '8.2% ± 0.1'; an exact 0 (nothing to check) as '0'."""
    if r[0] is None:
        return "–"
    if r[0] == 0 and r[1] == 0:
        return "0"
    return f"{100 * r[0]:.{digits}f}% ± {100 * r[1]:.{digits}f}"


def f2(x, digits=2):
    return f"{x:.{digits}f}"


def table(head, rows, align=None):
    align = align or ["---"] + ["---:"] * (len(head) - 1)
    out = ["| " + " | ".join(head) + " |", "|" + "|".join(align) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(c) for c in r) + " |")
    return "\n".join(out)


def dig(L):
    return 2 if L == 4 else 1


# ---------------------------------------------------------------- per EO

def base(L, N=11):
    return pm(PE[str(L)][f"base_{N}"], dig(L))


def p(L, N=11):
    return PE[str(L)][f"base_{N}"][0]


def t_lengths():
    rows = []
    for L in range(0, 5):
        o = PE[str(L)]
        rows.append([L, n(o["n"]), pm(o["base_10"], dig(L)), pm(o["base_11"], dig(L)), pm(o["base_12"], dig(L))])
    return table(["Linear EO, turns", "EOs checked (EO and switch pairs)", "Premove abuse DR ≤ 10", "≤ 11 (sub-12)", "≤ 12"], rows)


def indep(k, L=4):
    """The chance of at least one sub-12 from k L-movers if each were its own draw."""
    return 1 - (1 - p(L)) ** k


def linC(L, yes):
    return pm(PE[str(L)]["linC_yes" if yes else "linC_no"], dig(L))


# ---------------------------------------------------------------- edges

def exact_le(k):
    """Exact: P(premoved EO-kept DR <= k) over every EO state, any premove."""
    return EXACT["p_pre_le"][k]


def ple_e(e, k):
    return EXACT["p_le_given_edges"][str(e)][k]


def share_nA0(L):
    return PE[str(L)]["share_nA0"]


def by_edges(L, e):
    return next(x for x in PE[str(L)]["by_edges"] if x["e"] == e)


def t_b_law():
    """Linear edge count on the target axis -> edge count after the premove, exact."""
    rows = []
    for e in range(0, 9, 2):
        law = {int(b): q for b, q in EXACT["b_law"][str(e)].items()}
        after = {e + 4 - 2 * b: q for b, q in law.items()}
        mean = sum(k * q for k, q in after.items())
        rows.append([f"{e}e", pc(EXACT["edges_share"][str(e)], 1)] + [pc(after[k], 1) if k in after else "0" for k in range(0, 9, 2)] + [f2(mean, 2)])
    return table(["Linear edges on the target axis (e)", "Share of EO states", "→ 0e", "→ 2e", "→ 4e", "→ 6e", "→ 8e",
                  "Edges after, on average"], rows)


def t_edges_after():
    rows = []
    for e in range(0, 9, 2):
        r3, r4 = by_edges(3, e), by_edges(4, e)
        rows.append([f"{e}e", pc(EXACT["edges_share"][str(e)], 1), pc(ple_e(e, 6), 1), pc(ple_e(e, 7), 1),
                     pc(r4["share"], 1), pm(r4["rate"], 1), pc(r3["share"], 1), pm(r3["rate"], 1)])
    return table(["Edges after the premove", "Exact: share of EO states", "Exact: DR ≤ 6 (a 4-mover's sub-12)",
                  "Exact: DR ≤ 7 (a 3-mover's sub-12)", "Real 4-movers: share", "Sub-12", "Real 3-movers: share", "Sub-12"], rows)


def t_edge_rule(L):
    o = PE[str(L)]["edge_rule"]
    rows = []
    for b in (2, 4, 6, 8):
        z = next(x for x in o if x["badP"] == b and x["qtA"] == 0)
        q = next(x for x in o if x["badP"] == b and x["qtA"] == 1)
        rows.append([b, f"{b}e", pm(z["rate"], dig(L)), pc(z["share"], 1), pm(q["rate"], dig(L)), pc(q["share"], 1)])
    return table(["NISS EO's bad edges after the premove", "Edges after, EO with no qt of the premove's axis",
                  f"Sub-12 ({L}-movers with no qt)", "Share of the EOs", "Sub-12 (with one or more)", "Share of the EOs"], rows)


def edge_rule(L, b, q):
    return next(x for x in PE[str(L)]["edge_rule"] if x["badP"] == b and x["qtA"] == q)["rate"]


def reweighted(L=4, k=6):
    """The exact odds by the edges after the premove, weighted by the real switched L-movers' edge counts."""
    return sum(x["share"] * ple_e(x["e"], k) for x in PE[str(L)]["by_edges"])


# ---------------------------------------------------------------- counts

def t_grid():
    cols = [x["n4"] for x in SW["grid"] if x["n3"] == 0]
    rows = []
    for t in (0, 2, 4, 6):
        cells = [x for x in SW["grid"] if x["n3"] == t]
        sh = sum(x["share"] for x in cells)
        rows.append([f"{t}+" if t == 6 else t, pc(sh, 1)] + [pm(x["reach"], 1) if x["reach"][2] >= 300 else "–" for x in cells])
    return table(["3-movers", "Share of the switches"] + [f"{c} 4-movers" for c in cols], rows)


def grid(n3, n4):
    return next(x for x in SW["grid"] if x["n3"] == n3 and x["n4"] == n4)["reach"]


def byw(w):
    return next(x for x in SW["by_w"] if x["w"] == w)


def rule(w):
    return 1 - 2 ** (-w / HALF)


def t_by_w():
    rows = []
    for x in SW["by_w"]:
        rows.append([x["w"], pc(x["share"], 1), pm(x["reach10"], 1), pm(x["reach11"], 1), pm(x["reach12"], 1), f2(x["k"][0], 2), pc(x["rule"], 1)])
    return table(["Count: 4-movers + 3 × 3-movers", "Share of the switches", "Premove abuse DR ≤ 10", "≤ 11 (sub-12)", "≤ 12",
                  "Sub-12 DRs it gives, mean", "The rule 1 − 2^(−count/16)"], rows)


def t_rule_card():
    rows = [[w, pc(rule(w), 0)] for w in (4, 8, 12, 16, 24, 32, 48)]
    return table(["Count", "Sub-12 chance by the rule"], rows)


def chance(w):
    """The table's sub-12 rate for a switch with this count (examples page)."""
    for x in SW["by_w"]:
        lo, hi = (x["w"].rstrip("+").split("–") + [None])[:2]
        lo = int(lo)
        hi = int(hi) if hi else (999 if x["w"].endswith("+") else lo)
        if lo <= w <= hi:
            return x
    raise KeyError(w)


def t_by_badP():
    cols = [c["w"] for c in SW["by_badP"][0]["cells"]]
    rows = []
    for b in SW["by_badP"]:
        rows.append([b["badP"], pc(b["share"], 1), f2(b["half"], 0)] + [pm(c["reach"], 1) if c["reach"][2] >= 300 else "–" for c in b["cells"]])
    return table(["NISS EO's bad edges after the premove", "Share of the switches", "Count that halves the chance of no sub-12"]
                 + [f"Count {c}" for c in cols], rows)


def badP_share(bs):
    return sum(x["share"] for x in SW["by_badP"] if x["badP"] in bs)


def half_badP(b):
    return next(x["half"] for x in SW["by_badP"] if x["badP"] == b)


def t_group4():
    rows = [[f"{x['n']}+" if x["n"] == 12 else x["n"], pc(x["share"], 1), pm(x["reach"], 1)] for x in SW["group4"]]
    return table(["4-movers on one axis (no 3-mover)", "Share of these axes", "Sub-12 through them"], rows)


def group4(k):
    return next(x for x in SW["group4"] if x["n"] == k)["reach"]


# ---------------------------------------------------------------- examples page

def _inv(m):
    return m[:-1] if m.endswith("'") else (m if m.endswith("2") else m + "'")


def colour(P):
    return COLOUR[P[0]]


def count_line(s):
    w = s["n4"] + W3 * s["n3"]
    c = chance(w)
    parts = []
    if s["n3"]:
        parts.append(f"{s['n3']} 3-movers")
    parts.append(f"{s['n4']} 4-movers")
    cnt = f"{s['n4']} + 3 × {s['n3']} = {w}" if s["n3"] else f"{w}"
    return (f"On the other two axes: {' and '.join(parts)}, a count of {cnt}. A switch with a count of {c['w']} gives a "
            f"sub-12 {pc(c['reach11'][0], 0)} of the time (write-up, 4.3).")


def ex_switch(s, num, title=None):
    """One switch: the scramble, the NISS EO, the count, the list with the edge rule, and the answers folded."""
    a = AXN[s["axis"]]
    P = s["P"]
    col = colour(P)
    eos = s["eos"]
    out = [f"**{num}.{' ' + title if title else ''}**", "", "```",
           f"{s['scramble']}  // scramble",
           f"({P}) {s['niss']}  // NISS EO on {a}, 1 + {s['nd']}: switch, so {_inv(P)} goes in front of the scramble",
           "```", "",
           f"After the switch the {a} axis has {s['badP']} bad edges (the ones `{s['niss']}` fixes). {count_line(s)}", ""]
    head = ["#", "Linear EO", "EO on", "DR on", f"Qt of {a} in the EO", "Linear case on the DR axis (turns in all)",
            f"Bad {col} edges (b)", "Edges after: e + 4 − 2b"]
    body = []
    for k, e in enumerate(eos, 1):
        lay = ", ".join(e["lay"]) if e["lay"] else "none"
        body.append([k, f"`{e['eo']}`", AXN[e["b"]], AXN[e["c"]], e["nA"], f"{e['drmC']} ({e['linC']})", lay,
                     f"{e['eC']} + 4 − {2 * len(e['lay'])} = {e['eP']}"])
    out.append(table(head, body, ["---:", "---", "---", "---", "---:", "---", "---", "---"]))
    best = min(e["pre"] for e in eos)
    hits = [k for k, e in enumerate(eos, 1) if e["pre"] <= 11]
    out += ["", "<details><summary>Premove abuse DRs</summary>", ""]
    out.append(table(["#", "Linear EO", "Case after the premove", "Premove abuse DR, turns in all", "Linear DR on the DR axis"],
                     [[k, f"`{e['eo']}`", e["drmP"], f"**{e['pre']}**" if e["pre"] <= 11 else e["pre"], e["linC"]] for k, e in enumerate(eos, 1)],
                     ["---:", "---", "---", "---:", "---:"]))
    out += ["", f"Sub-12: {len(hits)} of {len(eos)}" + (f" (#{', #'.join(map(str, hits))})." if hits else ".") + f" Best: {best}.", ""]
    lines = [(k, e) for k, e in enumerate(eos, 1) if "line" in e]
    if lines:
        out.append("```")
        full = {k: f"{e['eo']} {e['dr']} ({P})" for k, e in lines}
        w = max(max(len(x) for x in full.values()), max(len(f"= {e['line']} ({P})") for _, e in lines))
        for k, e in lines:
            out.append(full[k].ljust(w) + f"  // #{k}: DR on {AXN[e['c']]}, 1 + {e['len']} + {e['pre'] - 1 - e['len']} = {e['pre']}")
            if e["line_len"] < e["pre"]:
                same = [j for j, f in lines if j != k and f["line"] == e["line"] and f["line_len"] == f["pre"]]
                c = f"  // merges into the EO: {e['line_len']}" + (f", the line of #{same[0]}" if same else "")
                out.append(f"= {e['line']} ({P})".ljust(w) + c)
        out.append("```")
    out += ["", "</details>", ""]
    return "\n".join(out)


def ex_part(which):
    return "\n".join(ex_switch(s, k) for k, s in enumerate(EX[which], 1))


def walk(k):
    return EX["walk"][k]


def wrow(k, eo):
    return next(e for e in EX["walk"][k]["eos"] if e["eo"] == eo)


def wcount(k):
    s = EX["walk"][k]
    return s["n4"] + W3 * s["n3"]


def ex_stats(which):
    sw = EX[which]
    nh = [sum(e["pre"] <= 11 for e in s["eos"]) for s in sw]
    return {"n": len(sw), "eos": sum(len(s["eos"]) for s in sw), "hits": sum(nh), "with_hit": sum(x > 0 for x in nh)}


def n_lines():
    return sum("line" in e for k in ("walk", "switches", "hits") for s in EX[k] for e in s["eos"])


def n_cancel():
    return sum("line" in e and e["line_len"] < e["pre"] for k in ("walk", "switches", "hits") for s in EX[k] for e in s["eos"])


def n_eos_all():
    return sum(len(s["eos"]) for k in ("walk", "switches", "hits") for s in EX[k])


def _lean_lines():
    d = os.path.join(B, "..", "..", "..", "lean", "PremoveAbuse", "PremoveAbuse")
    t = sum(sum(1 for _ in open(os.path.join(d, f))) for f in os.listdir(d) if f.endswith(".lean"))
    return int(round(t, -1))


LEAN_LINES = _lean_lines()

ENV = {k: v for k, v in globals().items() if not k.startswith("__")}
