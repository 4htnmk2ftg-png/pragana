"""Regenerate effects.svg from resultados.json with Python 3.10+."""
import json
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent
SAMPLES = [
    ("total", "All pairs"),
    ("novos", "New pairs"),
    ("sem_base", "New blocks only"),
    ("unico", "One per new block"),
    ("originais", "Originals (rerun)"),
]
INK, MUTED, TEAL = "#14262d", "#415560", "#086d69"
LEFT, RIGHT = 502, 866
TICKS = range(-5, 21, 5)  # Hundredths of a point


def x(value):
    return LEFT + (RIGHT - LEFT) * (value * 100 - TICKS[0]) / (TICKS[-1] - TICKS[0])


def fmt(value):
    return f"{value:.3f}".replace("-", "−")


def render(results):
    title = "Paired difference in mean net score"
    subtitle = "Simultaneous minus dominant, in points per pair"
    note = "Groups overlap. New blocks contain no original pairs."
    description = [subtitle + ".", "Intervals are 95% block bootstrap confidence intervals."]
    body = []

    def text(px, py, label, size, color=INK, weight=400, anchor="start"):
        body.append(f'<text x="{px}" y="{py}" fill="{color}" font-size="{size}" '
                    f'font-weight="{weight}" text-anchor="{anchor}">{escape(label)}</text>')

    def line(x1, y1, x2, y2, color, width=2):
        body.append(f'<line x1="{x1:.3f}" y1="{y1}" x2="{x2:.3f}" y2="{y2}" '
                    f'stroke="{color}" stroke-width="{width}"/>')

    def dot(px, py):
        body.append(f'<circle cx="{px:.3f}" cy="{py}" r="10" fill="{TEAL}"/>')

    def interval(lo, hi, py):
        line(lo, py, hi, py, TEAL, 5)
        for tip in (lo, hi):
            line(tip, py - 10, tip, py + 10, TEAL, 4)

    text(32, 59, title, 42, weight=700)
    text(32, 105, subtitle, 31, MUTED)
    dot(44, 153)
    text(70, 162, "Estimate", 27)
    interval(234, 290, 153)
    text(310, 162, "95% block bootstrap confidence interval", 27)
    line(32, 191, 896, 191, "#cbd7db")
    for tick in TICKS:
        px = x(tick / 100)
        label = f"{tick / 100:.2f}".replace("-", "−") if tick else "0"
        line(px, 210, px, 708, "#dae4e6" if tick else "#637880", 2 if tick else 3)
        text(px, 745, label, 25, MUTED if tick else INK, 400 if tick else 700, "middle")

    for index, (key, name) in enumerate(SAMPLES):
        row = results[key]
        # One point deducted per unsupported claim. Use the block CI, not the pair CI.
        n, result = row["n"], row["1"]
        mean = result["media"]
        low, high = result["ic"]
        if not TICKS[0] / 100 <= low <= mean <= high <= TICKS[-1] / 100:
            raise ValueError(f"Check interval or expand axis for {key}")
        description.append(f"{name}, {n:,} pairs, {mean:+.3f} ({low:.3f} to {high:.3f}).")
        y = 254 + index * 102
        text(32, y - 6, name, 29, weight=700)
        text(462, y - 6, f"n = {n:,}", 27, MUTED, anchor="end")
        text(32, y + 33, f"{mean:+.3f}".replace("-", "−"), 31, TEAL, weight=700)
        text(172, y + 33, f"[{fmt(low)}, {fmt(high)}]", 29, MUTED)
        interval(x(low), x(high), y)
        dot(x(mean), y)

    line(32, 773, 896, 773, "#cbd7db")
    text(32, 818, note, 27, MUTED)
    description.append(note)
    return "\n".join([
        '<svg xmlns="http://www.w3.org/2000/svg" width="928" height="850" '
        'viewBox="0 0 928 850" role="img" aria-labelledby="title desc" xml:lang="en">',
        f'<title id="title">{title}</title>',
        f'<desc id="desc">{escape(" ".join(description))}</desc>',
        '<rect width="928" height="850" fill="#fff"/>',
        '<g font-family="Arial, Helvetica, sans-serif">',
        *body, '</g>', '</svg>', '',
    ])


if __name__ == "__main__":
    data = json.loads((ROOT / "resultados.json").read_text(encoding="utf-8"))
    (ROOT / "effects.svg").write_text(render(data), encoding="utf-8")
