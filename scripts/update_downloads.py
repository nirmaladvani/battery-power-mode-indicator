
#!/usr/bin/env python3
"""Fetch GNOME Extensions download count, update history, graph, and README badge."""

from __future__ import annotations

import json
import math
import re
import urllib.request
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

API_URL = "https://extensions.gnome.org/extension-info/?pk=9204"

EXTENSION_URL = (
    "https://extensions.gnome.org/extension/9204/"
    "battery-power-mode-indicator/"
)

DATA_FILE = ROOT / "data" / "downloads.json"
GRAPH_FILE = ROOT / "assets" / "downloads-graph.svg"
README_FILE = ROOT / "README.md"
METADATA_FILE = ROOT / "metadata.json"

# Match the exact uppercase markers used in README.md.
BADGE_BLOCK_RE = re.compile(
    r"<!-- DOWNLOADS-BADGE-START -->.*?"
    r"<!-- DOWNLOADS-BADGE-END -->",
    re.DOTALL,
)


def fetch_downloads() -> int:
    """Fetch the current download count from GNOME Extensions."""

    request = urllib.request.Request(
        API_URL,
        headers={
            "User-Agent": "battery-power-mode-indicator-readme-updater"
        },
    )

    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)

    downloads = int(payload["downloads"])

    if downloads < 0:
        raise ValueError(
            "Invalid download count received from GNOME Extensions"
        )

    return downloads


def load_history() -> list[dict[str, object]]:
    """Load historical download data."""

    if not DATA_FILE.exists():
        return []

    with DATA_FILE.open(encoding="utf-8") as handle:
        content = json.load(handle)

    history = content.get("history", [])

    return sorted(
        history,
        key=lambda item: item["date"],
    )


def save_history(history: list[dict[str, object]]) -> None:
    """Save historical download data."""

    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    payload = {
        "extension": "battery-power-mode-indicator",
        "pk": 9204,
        "history": history,
    }

    DATA_FILE.write_text(
        json.dumps(payload, indent=2) + "\n",
        encoding="utf-8",
    )


def nice_number(value: float, round_result: bool) -> float:
    """Calculate a readable graph axis interval."""

    if value <= 0:
        return 1.0

    exponent = math.floor(math.log10(value))
    fraction = value / (10**exponent)

    if round_result:
        if fraction < 1.5:
            nice_fraction = 1
        elif fraction < 3:
            nice_fraction = 2
        elif fraction < 7:
            nice_fraction = 5
        else:
            nice_fraction = 10
    else:
        if fraction <= 1:
            nice_fraction = 1
        elif fraction <= 2:
            nice_fraction = 2
        elif fraction <= 5:
            nice_fraction = 5
        else:
            nice_fraction = 10

    return nice_fraction * (10**exponent)


def escape_xml(text: str) -> str:
    """Escape text for SVG XML."""

    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def generate_graph(history: list[dict[str, object]]) -> str:
    """Generate the downloads history SVG graph."""

    if not history:
        raise ValueError("Cannot generate graph without download history")

    width, height = 800, 320

    left, right, top, bottom = 84, 32, 56, 52

    plot_width = width - left - right
    plot_height = height - top - bottom

    points = [
        (
            date.fromisoformat(str(item["date"])),
            int(item["downloads"]),
        )
        for item in history
    ]

    points.sort(key=lambda point: point[0])

    counts = [count for _, count in points]

    count_min = min(counts)
    count_max = max(counts)

    latest_count = points[-1][1]

    if len(points) == 1:
        min_value = 0.0
        max_value = max(count_max * 1.1, 10.0)
    else:
        span = count_max - count_min

        pad = (
            span * 0.15
            if span
            else max(count_max * 0.05, 10)
        )

        min_value = max(0.0, count_min - pad)
        max_value = count_max + pad

    step = nice_number(
        (max_value - min_value) / 5,
        True,
    )

    y_min = math.floor(min_value / step) * step
    y_max = math.ceil(max_value / step) * step

    if y_max <= y_min:
        y_max = y_min + step

    def y_position(value: float) -> float:
        ratio = (value - y_min) / (y_max - y_min)

        return (
            top
            + plot_height
            - ratio * plot_height
        )

    first_date = points[0][0]
    last_date = points[-1][0]

    date_span = (last_date - first_date).days

    def x_position(day: date) -> float:
        if len(points) == 1 or date_span == 0:
            return left + plot_width / 2

        ratio = (day - first_date).days / date_span

        return left + ratio * plot_width

    coordinates = [
        (x_position(day), y_position(count))
        for day, count in points
    ]

    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" '
        'aria-label="Battery Power Mode Indicator downloads over time">',

        "<style>",

        "text { font-family: -apple-system, BlinkMacSystemFont, "
        "'Segoe UI', Helvetica, Arial, sans-serif; }",

        "</style>",

        f'<rect width="{width}" height="{height}" rx="12" '
        'fill="#ffffff" stroke="#e5e7eb"/>',

        f'<text x="{left}" y="32" font-size="16" '
        'font-weight="600" fill="#111827">'
        "Battery Power Mode Indicator — Downloads</text>",

        f'<text x="{width - right}" y="32" '
        'font-size="12" fill="#6b7280" '
        f'text-anchor="end">Latest: {latest_count:,}</text>',
    ]

    # Horizontal grid lines and Y-axis labels.

    tick_count = int(
        round((y_max - y_min) / step)
    )

    tick_count = min(tick_count, 10)

    tick_step = (
        (y_max - y_min) / tick_count
        if tick_count
        else step
    )

    for index in range(tick_count + 1):
        value = y_min + index * tick_step

        y = y_position(value)

        parts.append(
            f'<line x1="{left}" y1="{y:.1f}" '
            f'x2="{width - right}" y2="{y:.1f}" '
            'stroke="#e5e7eb" stroke-width="1"/>'
        )

        parts.append(
            f'<text x="{left - 10}" y="{y + 4:.1f}" '
            'font-size="11" fill="#6b7280" '
            f'text-anchor="end">{value:,.0f}</text>'
        )

    # X-axis labels with automatic overlap prevention.

    same_year = first_date.year == last_date.year

    date_format = (
        "%b %d"
        if same_year
        else "%Y-%m-%d"
    )

    min_label_spacing = 85

    label_indices = [0]

    last_label_x = x_position(points[0][0])

    for index in range(1, len(points) - 1):
        day, _ = points[index]

        x = x_position(day)

        if x - last_label_x >= min_label_spacing:
            label_indices.append(index)
            last_label_x = x

    # Always prioritize displaying the latest date.

    if len(points) > 1:
        last_index = len(points) - 1
        last_x = x_position(points[-1][0])

        if last_x - last_label_x >= min_label_spacing:
            label_indices.append(last_index)
        elif len(label_indices) > 1:
            label_indices[-1] = last_index
        else:
            label_indices.append(last_index)

    for index in label_indices:
        day, _ = points[index]

        x = x_position(day)

        anchor = "middle"

        if index == 0:
            anchor = "start"
        elif index == len(points) - 1:
            anchor = "end"

        parts.append(
            f'<text x="{x:.1f}" y="{height - 18}" '
            'font-size="11" fill="#6b7280" '
            f'text-anchor="{anchor}">'
            f'{day.strftime(date_format)}</text>'
        )

    # Downloads area.

    baseline = top + plot_height

    if len(points) > 1:
        area_path = (
            f"M {coordinates[0][0]:.1f} {baseline:.1f} "
            + " ".join(
                f"L {x:.1f} {y:.1f}"
                for x, y in coordinates
            )
            + f" L {coordinates[-1][0]:.1f} "
            f"{baseline:.1f} Z"
        )

        parts.append(
            f'<path d="{area_path}" '
            'fill="#3b82f6" fill-opacity="0.12"/>'
        )

    # Downloads line.

    line_path = " ".join(
        f"{'M' if index == 0 else 'L'} {x:.1f} {y:.1f}"
        for index, (x, y) in enumerate(coordinates)
    )

    parts.append(
        f'<path d="{line_path}" fill="none" '
        'stroke="#2563eb" stroke-width="2.5" '
        'stroke-linejoin="round" stroke-linecap="round"/>'
    )

    # Data points.

    if len(coordinates) <= 60:
        for x, y in coordinates:
            parts.append(
                f'<circle cx="{x:.1f}" cy="{y:.1f}" '
                'r="3" fill="#2563eb"/>'
            )

    # Latest download count.

    last_x, last_y = coordinates[-1]

    parts.append(
        f'<circle cx="{last_x:.1f}" cy="{last_y:.1f}" '
        'r="4.5" fill="#2563eb" '
        'stroke="#ffffff" stroke-width="2"/>'
    )

    label_anchor = "middle"

    if last_x > width - right - 40:
        label_anchor = "end"
    elif last_x < left + 40:
        label_anchor = "start"

    label_offset = (
        6 if label_anchor == "start"
        else -6 if label_anchor == "end"
        else 0
    )

    parts.append(
        f'<text x="{last_x + label_offset:.1f}" '
        f'y="{last_y - 12:.1f}" '
        'font-size="12" font-weight="600" '
        'fill="#1d4ed8" '
        f'text-anchor="{label_anchor}">'
        f'{latest_count:,}</text>'
    )

    # Source and update date.

    updated = points[-1][0].strftime("%B %d, %Y")

    parts.append(
        f'<text x="{left}" y="{height - 4}" '
        'font-size="10" fill="#9ca3af">'
        'Source: extensions.gnome.org · Updated '
        f'{escape_xml(updated)}</text>'
    )

    parts.append("</svg>")

    return "\n".join(parts) + "\n"


def update_readme(downloads: int) -> None:
    """Update only the README downloads badge."""

    if not README_FILE.exists():
        raise FileNotFoundError(
            f"README.md not found: {README_FILE}"
        )

    content = README_FILE.read_text(
        encoding="utf-8"
    )

    badge_block = (
        "<!-- DOWNLOADS-BADGE-START -->\n"
        f'<a href="{EXTENSION_URL}">'
        f'<img src="https://img.shields.io/badge/'
        f'Downloads-{downloads}-blue" alt="Downloads">'
        "</a>\n"
        "<!-- DOWNLOADS-BADGE-END -->"
    )

    matches = list(
        BADGE_BLOCK_RE.finditer(content)
    )

    if len(matches) != 1:
        raise RuntimeError(
            "README.md must contain exactly one downloads badge block. "
            "Expected markers: "
            "<!-- DOWNLOADS-BADGE-START --> and "
            "<!-- DOWNLOADS-BADGE-END -->"
        )

    updated = BADGE_BLOCK_RE.sub(
        lambda _: badge_block,
        content,
        count=1,
    )

    README_FILE.write_text(
        updated,
        encoding="utf-8",
    )


def update_version_badge() -> None:
    """Update the GNOME extension version badge in README."""

    with METADATA_FILE.open(encoding="utf-8") as handle:
        metadata = json.load(handle)

    version = int(metadata["version"])

    content = README_FILE.read_text(encoding="utf-8")

    pattern = r'(img\.shields\.io/badge/Version-)\d+(-blue)'

    updated, count = re.subn(
        pattern,
        rf'\g<1>{version}\g<2>',
        content,
        count=1,
    )

    if count != 1:
        raise RuntimeError("Could not find version badge in README.md")

    README_FILE.write_text(updated, encoding="utf-8")


def main() -> None:
    """Update downloads, history, graph, and README."""

    downloads = fetch_downloads()

    today = datetime.now(
        timezone.utc
    ).date().isoformat()

    history = load_history()

    # Replace today's entry instead of creating duplicates.

    history = [
        item
        for item in history
        if item["date"] != today
    ]

    history.append(
        {
            "date": today,
            "downloads": downloads,
        }
    )

    history.sort(
        key=lambda item: item["date"]
    )

    save_history(history)

    GRAPH_FILE.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    GRAPH_FILE.write_text(
        generate_graph(history),
        encoding="utf-8",
    )

    update_readme(downloads)
    update_version_badge()

    print(
        f"Successfully recorded {downloads:,} downloads "
        f"for {today}"
    )


if __name__ == "__main__":
    main()
