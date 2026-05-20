from pathlib import Path
from xml.sax.saxutils import escape


AUTO = "#85B7EB"
AUTO_EDGE = "#378ADD"
MANUAL = "#5DCAA5"
MANUAL_EDGE = "#1D9E75"
TEXT = "#5F5E5A"
GRID = "#ECECEA"
AXIS = "#D8D7D4"


auto_city = [33, 42, 33, 29, 31, 28, 31, 29, 28, 27, 27, 28, 29, 27, 22, 19, 19, 20, 18, 19, 25, 28, 27, 24, 26, 25, 26, 30, 19, 22, 20, 19, 21, 18, 21, 20, 19, 20, 18, 19, 16, 18, 36, 19, 19, 19, 17, 20, 18, 18, 25, 16, 19, 25, 14, 20]
manual_city = [28, 26, 29, 23, 27, 27, 28, 19, 22, 27, 26, 16, 16, 24, 13, 14, 15, 15, 15, 14, 17, 24, 22, 17, 17, 23, 25, 27, 17, 17, 16, 15, 21, 19, 22, 18, 16, 17, 19, 18, 18, 20, 21, 22, 24, 23, 22, 25, 24, 15, 20, 20, 18, 17, 16, 16]
auto_hwy = [42, 41, 42, 39, 41, 37, 41, 37, 39, 37, 37, 39, 36, 35, 31, 30, 30, 30, 25, 28, 31, 34, 35, 30, 33, 32, 33, 37, 27, 29, 26, 26, 28, 27, 27, 26, 22, 25, 24, 23, 21, 24, 36, 28, 28, 26, 25, 27, 24, 24, 32, 24, 28, 32, 23, 28]
manual_hwy = [37, 36, 43, 31, 37, 35, 36, 26, 32, 39, 35, 23, 24, 34, 21, 21, 22, 23, 22, 19, 25, 31, 29, 23, 18, 32, 31, 33, 23, 18, 20, 20, 28, 23, 29, 22, 23, 22, 25, 23, 24, 26, 28, 29, 31, 30, 29, 33, 32, 24, 27, 27, 24, 24, 24, 23]

classes = [
    "Compact sedan",
    "Midsize sedan",
    "Full-size sedan",
    "Compact SUV",
    "Midsize SUV",
    "Pickup truck",
    "Minivan",
    "Sports car",
]

avg_auto_city = [31.0, 27.9, 20.3, 26.6, 20.0, 18.6, 21.1, 19.6]
avg_manual_city = [26.9, 21.4, 14.7, 22.1, 18.1, 18.0, 23.0, 17.4]
avg_auto_hwy = [40.4, 37.1, 29.3, 33.4, 27.1, 23.6, 27.7, 27.3]
avg_manual_hwy = [36.4, 30.4, 21.9, 28.1, 23.0, 23.6, 30.3, 24.7]


def count_bins(values, start, stop, step):
    return [
        (f"{low}-{low + step}", sum(low <= value < low + step for value in values))
        for low in range(start, stop, step)
    ]


def text(x, y, value, size=12, anchor="middle", weight="400", color=TEXT, rotate=None):
    rotation = f' transform="rotate({rotate} {x} {y})"' if rotate else ""
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-family="Arial, sans-serif" '
        f'font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" '
        f'fill="{color}"{rotation}>{escape(str(value))}</text>'
    )


def rect(x, y, width, height, fill, stroke="none", radius=2, opacity=1):
    return (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(width, 0):.1f}" '
        f'height="{max(height, 0):.1f}" rx="{radius}" fill="{fill}" '
        f'stroke="{stroke}" stroke-width="0.6" opacity="{opacity}"/>'
    )


def chart_start(width, height, title):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="white"/>',
        text(24, 28, title, 13, anchor="start", weight="500"),
        rect(24, 44, 10, 10, AUTO, AUTO_EDGE),
        text(40, 53, "Automatic", 12, anchor="start"),
        rect(129, 44, 10, 10, MANUAL, MANUAL_EDGE),
        text(145, 53, "Manual", 12, anchor="start"),
    ]


def y_axis(svg, left, right, top, plot_h, width, y_max, tick_step, unit):
    for tick in range(0, y_max + 1, tick_step):
        y = top + plot_h - (tick / y_max) * plot_h
        svg.append(f'<line x1="{left}" y1="{y:.1f}" x2="{width - right}" y2="{y:.1f}" stroke="{GRID}" stroke-width="1"/>')
        svg.append(text(left - 10, y + 4, f"{tick} {unit}", 11, anchor="end"))

    svg.append(f'<line x1="{left}" y1="{top + plot_h:.1f}" x2="{width - right}" y2="{top + plot_h:.1f}" stroke="{AXIS}" stroke-width="1"/>')


def draw_grouped_bars(svg, labels, auto_values, manual_values, y_max,
                      left, top, plot_w, plot_h, bar_width, gap,
                      group_offset, label_y, radius=2):
    group_w = plot_w / len(labels)

    for i, label in enumerate(labels):
        x = left + i * group_w + group_w * group_offset
        auto_h = (auto_values[i] / y_max) * plot_h
        manual_h = (manual_values[i] / y_max) * plot_h

        svg.append(rect(x, top + plot_h - auto_h, bar_width, auto_h, AUTO, AUTO_EDGE, radius=radius))
        svg.append(rect(x + bar_width + gap, top + plot_h - manual_h, bar_width, manual_h, MANUAL, MANUAL_EDGE, radius=radius))

        for line_number, line in enumerate(label if isinstance(label, list) else [label]):
            svg.append(text(left + i * group_w + group_w / 2, label_y + line_number * 13, line, 10 if isinstance(label, list) else 11))


def histogram_svg(title, first, second, start, stop, step, y_step=2, width=980, height=330):
    auto_bins = count_bins(first, start, stop, step)
    manual_bins = count_bins(second, start, stop, step)
    labels = [label for label, count in auto_bins]
    auto_counts = [count for label, count in auto_bins]
    manual_counts = [count for label, count in manual_bins]
    y_max = ((max(auto_counts + manual_counts) + y_step - 1) // y_step) * y_step

    left, right, top, bottom = 78, 26, 78, 62
    plot_w = width - left - right
    plot_h = height - top - bottom
    group_w = plot_w / len(labels)

    svg = chart_start(width, height, title)
    svg.append(text(18, top + plot_h / 2, "Frequency", 11, rotate=-90))
    y_axis(svg, left, right, top, plot_h, width, y_max, y_step, "cars")
    draw_grouped_bars(
        svg,
        labels,
        auto_counts,
        manual_counts,
        y_max,
        left,
        top,
        plot_w,
        plot_h,
        group_w * 0.33,
        group_w * 0.04,
        0.17,
        top + plot_h + 22,
    )
    svg.append("</svg>")
    return "\n".join(svg)


def split_label(label):
    words = label.split()
    return [label] if len(words) == 1 else [" ".join(words[:-1]), words[-1]]


def bar_svg(title, auto_values, manual_values, y_max, width=980, height=370):
    left, right, top, bottom = 70, 26, 78, 82
    plot_w = width - left - right
    plot_h = height - top - bottom
    group_w = plot_w / len(classes)

    svg = chart_start(width, height, title)
    y_axis(svg, left, right, top, plot_h, width, y_max, 5, "MPG")
    draw_grouped_bars(
        svg,
        [split_label(label) for label in classes],
        auto_values,
        manual_values,
        y_max,
        left,
        top,
        plot_w,
        plot_h,
        group_w * 0.28,
        group_w * 0.06,
        0.18,
        top + plot_h + 23,
        radius=3,
    )
    svg.append("</svg>")
    return "\n".join(svg)


def make_charts():
    return {
        "histogram_city_mpg.svg": histogram_svg("Histogram - City MPG (all vehicles, auto + manual)", auto_city, manual_city, 12, 40, 4),
        "histogram_highway_mpg.svg": histogram_svg("Histogram - Highway MPG (all vehicles, auto + manual)", auto_hwy, manual_hwy, 18, 46, 4),
        "average_city_mpg_by_vehicle_class.svg": bar_svg("Average City MPG by vehicle class", avg_auto_city, avg_manual_city, 45),
        "average_highway_mpg_by_vehicle_class.svg": bar_svg("Average Highway MPG by vehicle class", avg_auto_hwy, avg_manual_hwy, 50),
    }


def combine_charts(charts):
    combined = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="1500" viewBox="0 0 1040 1500">',
        '<rect width="100%" height="100%" fill="white"/>',
    ]

    y = 10
    for chart in charts.values():
        inside_svg = chart.split(">", 1)[1].rsplit("</svg>", 1)[0]
        combined.append(f'<g transform="translate(30 {y})">{inside_svg}</g>')
        y += 365 if "Histogram" in chart else 410

    combined.append("</svg>")
    return "\n".join(combined)


def main():
    output_folder = Path(__file__).with_name("mpg_chart_outputs")
    output_folder.mkdir(exist_ok=True)

    charts = make_charts()
    charts["all_mpg_charts.svg"] = combine_charts(charts)

    for filename, content in charts.items():
        (output_folder / filename).write_text(content, encoding="utf-8")

    print(f"Wrote {len(charts)} SVG files to {output_folder}")


if __name__ == "__main__":
    main()
