"""Regenerate the tables in README.md from data/*.json (the JSON is the source; never edit the tables).

    python3 scripts/render.py
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
START, END = "<!-- results:start -->", "<!-- results:end -->"


def speed(r: dict) -> tuple[str, str]:
    if r.get("audio_s") and r.get("wall_s"):
        rtf = r["wall_s"] / r["audio_s"]
        return f"{rtf:.3f}", f"{1 / rtf:.1f}x"
    if r.get("speed_x"):
        return f"{1 / r['speed_x']:.3f}", f"{r['speed_x']:.1f}x"
    return "", ""


def table(rows: list[dict], machines: dict) -> list[str]:
    out = ["| Date | Model | Engine (quant) | Hardware | Threads | Audio | RTF | Speed | Scope | Notes |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: (r["machine"], r["model"], r["date"])):
        m = machines[r["machine"]]
        hw = m["gpu"] if m.get("gpu", "").startswith("NVIDIA") else m["cpu"]
        rtf, x = speed(r)
        audio = f"{r['audio_s']:g} s" if r.get("audio_s") else ""
        model = r["model"] + (f" `{r['revision']}`" if r.get("revision") else "")
        out.append(f"| {r['date']} | {model} | {r['engine']} ({r['quant']}) | {hw} | {r.get('threads') or ''} | {audio} "
                   f"| {rtf} | {x} | {r['scope']} | {r.get('notes', '')} |")
    return out


def main() -> None:
    machines = {m["id"]: m for m in json.loads((ROOT / "data/machines.json").read_text())}
    results = json.loads((ROOT / "data/results.json").read_text())
    lines = []
    for title, fam in [("Hebrish models", "hebrish"), ("Comparison models (stock)", "stock")]:
        lines += [f"### {title}", ""] + table([r for r in results if r["family"] == fam], machines) + [""]
    lines += ["### Machines", "", "| Id | CPU | Cores | ISA | RAM (GB) | GPU | Kind |", "|---|---|---|---|---|---|---|"]
    for m in machines.values():
        lines.append(f"| `{m['id']}` | {m['cpu']} | {m.get('cores') or ''} | {m['isa']} | {m.get('ram_gb') or ''} | {m['gpu']} | {m['kind']} |")
    readme = ROOT / "README.md"
    s = readme.read_text()
    a, b = s.index(START) + len(START), s.index(END)
    readme.write_text(s[:a] + "\n" + "\n".join(lines) + "\n" + s[b:])
    print(f"{len(results)} results, {len(machines)} machines")


if __name__ == "__main__":
    main()
