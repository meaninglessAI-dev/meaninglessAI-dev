#!/usr/bin/env python3
"""Decorate Platane/snk contribution-snake SVGs.

Adds, synced to the snake's own animation cycle:
  * a status line that cycles meaningful messages instead of a progress bar
    ("EATING CONTRIBUTIONS" -> "90 TESTS PASSING" -> "EXPLORING — BACK TO START")
  * an explorer phase at the end of each cycle: an amber scout with a fading
    trail travels the perimeter of the grid and returns to the start,
    with small sparkles, before the loop restarts.

The snake itself is coloured amber in the workflow (color_snake), contrasting
with the teal contribution cells it eats.

Usage: decorate_snake.py dist/*.svg
"""

import re
import sys
from pathlib import Path


def cycle_seconds(svg: str) -> float:
    """Longest animation duration in the SVG = one full snake cycle."""
    durations = [float(v) for v in re.findall(r"animation(?:-duration)?\s*:[^;}]*?([\d.]+)s", svg)]
    durations += [float(v) for v in re.findall(r'\bdur="([\d.]+)s"', svg)]
    durations = [d for d in durations if d > 1]
    return max(durations) if durations else 30.0


def view_box(svg: str) -> tuple[float, float, float, float]:
    m = re.search(r'viewBox="([-\d.]+)[ ,]+([-\d.]+)[ ,]+([-\d.]+)[ ,]+([-\d.]+)"', svg)
    if m:
        return tuple(float(v) for v in m.groups())  # type: ignore[return-value]
    return (-16.0, -32.0, 880.0, 192.0)


def overlay(svg: str, dark: bool) -> str:
    x, y, w, h = view_box(svg)
    t = cycle_seconds(svg)
    cx = x + w / 2

    amber = "#f59e0b" if dark else "#d97706"
    pill_fill = "#0a0a0b" if dark else "#ffffff"
    pill_stroke = "#2dd4bf" if dark else "#0f766e"
    text_fill = "#fafafa" if dark else "#18181b"
    sub_fill = "#a1a1aa" if dark else "#52525b"

    # Status pill, bottom centre.
    pill_w, pill_h = 430, 30
    pill_x, pill_y = cx - pill_w / 2, y + h - pill_h - 6
    text_y = pill_y + 20

    def status(text: str, dot: str, values: str, key_times: str) -> str:
        return (
            f'<g opacity="0">'
            f'<animate attributeName="opacity" values="{values}" keyTimes="{key_times}" '
            f'dur="{t}s" repeatCount="indefinite"/>'
            f'<circle cx="{pill_x + 24}" cy="{pill_y + pill_h / 2}" r="4.5" fill="{dot}"/>'
            f'<text x="{cx + 8}" y="{text_y}" text-anchor="middle" '
            f'font-family="ui-monospace, Consolas, monospace" font-size="13" '
            f'letter-spacing="2.5" fill="{text_fill}">{text}</text></g>'
        )

    # Explorer scout: travels the grid perimeter during the last 18% of the
    # cycle, then the loop restarts. A smaller trailing dot follows it.
    inset = 10
    x0, y0 = x + inset, y + inset
    x1, y1 = x + w - inset, y + h - inset - 34  # stay clear of the status pill
    path = f"M {x0} {y0} H {x1} V {y1} H {x0} Z"

    def scout(radius: float, opacity: float, lag: float) -> str:
        start = 0.82 + lag
        return (
            f'<circle r="{radius}" fill="{amber}" opacity="0">'
            f'<animate attributeName="opacity" values="0;0;{opacity};{opacity};0" '
            f'keyTimes="0;{start:.3f};{start + 0.02:.3f};0.98;1" dur="{t}s" '
            f'repeatCount="indefinite"/>'
            f'<animateMotion dur="{t}s" repeatCount="indefinite" calcMode="linear" '
            f'keyPoints="0;0;1" keyTimes="0;{start:.3f};1" path="{path}"/>'
            f"</circle>"
        )

    sparkles = ""
    for sx, sy, delay in [
        (x + w * 0.18, y + 26, 0.84),
        (x + w * 0.5, y + 18, 0.88),
        (x + w * 0.82, y + 26, 0.92),
        (x + w * 0.34, y + h - 52, 0.9),
        (x + w * 0.66, y + h - 52, 0.86),
    ]:
        sparkles += (
            f'<path d="M {sx} {sy - 7} L {sx + 2} {sy - 2} L {sx + 7} {sy} '
            f'L {sx + 2} {sy + 2} L {sx} {sy + 7} L {sx - 2} {sy + 2} '
            f'L {sx - 7} {sy} L {sx - 2} {sy - 2} Z" fill="{amber}" opacity="0">'
            f'<animate attributeName="opacity" values="0;0;1;0" '
            f'keyTimes="0;{delay};{delay + 0.04:.3f};{delay + 0.09:.3f}" '
            f'dur="{t}s" repeatCount="indefinite"/></path>'
        )

    return f"""
  <!-- meaninglessAI overlay: status line + explorer phase -->
  <g>
    <rect x="{pill_x}" y="{pill_y}" width="{pill_w}" height="{pill_h}" rx="{pill_h / 2}"
          fill="{pill_fill}" fill-opacity="0.88" stroke="{pill_stroke}" stroke-opacity="0.55"/>
    {status("EATING CONTRIBUTIONS", amber, "1;1;0;0;0", "0;0.5;0.55;0.97;1")}
    {status("90 TESTS PASSING · 29/29 SHIPPED", pill_stroke, "0;0;1;1;0;0", "0;0.55;0.6;0.79;0.82;1")}
    {status("EXPLORING — BACK TO START", amber, "0;0;1;1;0", "0;0.82;0.86;0.97;1")}
    <text x="{cx}" y="{pill_y - 8}" text-anchor="middle"
          font-family="ui-monospace, Consolas, monospace" font-size="10.5"
          letter-spacing="3" fill="{sub_fill}" opacity="0">
      <animate attributeName="opacity" values="0;0;0.9;0" keyTimes="0;0.82;0.88;1"
               dur="{t}s" repeatCount="indefinite"/>
      ALL CONTRIBUTIONS CLEARED
    </text>
    {sparkles}
    {scout(4, 0.45, 0.035)}
    {scout(5, 0.7, 0.018)}
    {scout(6.5, 1, 0)}
  </g>
"""


def decorate(path: Path) -> None:
    svg = path.read_text(encoding="utf-8")
    if "meaninglessAI overlay" in svg:
        print(f"{path}: already decorated, skipping")
        return
    dark = "dark" in path.name
    decorated = svg.replace("</svg>", overlay(svg, dark) + "</svg>", 1)
    path.write_text(decorated, encoding="utf-8")
    print(f"{path}: decorated (cycle {cycle_seconds(svg):.1f}s, dark={dark})")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("usage: decorate_snake.py <snake.svg> [...]")
    for arg in sys.argv[1:]:
        decorate(Path(arg))
