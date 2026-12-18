"""Deterministic SVG chart from the demo result."""


def grafico_svg(res):
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 360">\n',
             '<rect width="720" height="360" fill="#070b14"/>\n',
             '<text x="36" y="48" fill="#eef4fb" font-family="sans-serif" '
             'font-size="26" font-weight="700">ARA 1918 — Smoking and Barbecue Planner</text>\n']
    for i, bar in enumerate(res["chart"]):
        y = 92 + i * 62
        w = max(8, min(100, bar["value"]) * 4.6)
        parts.append('<text x="36" y="%d" fill="#a9bccd" font-family="sans-serif" '
                     'font-size="16">%s</text>\n' % (y + 20, bar["label"]))
        parts.append('<rect x="36" y="%d" width="%.0f" height="22" rx="11" '
                     'fill="#22d3ee"/>\n' % (y + 28, w))
        parts.append('<text x="%.0f" y="%d" fill="#eef4fb" font-family="sans-serif" '
                     'font-size="16" font-weight="700">%.0f</text>\n' % (48 + w, y + 45, bar["value"]))
    parts.append("</svg>\n")
    return "".join(parts)
