def render_orbit_svg(mood_data):
    svg = "<svg width='600' height='600' xmlns='http://www.w3.org/2000/svg'>\n"
    svg += "<circle cx='300' cy='300' r='280' stroke='gray' fill='black'/>\n"

    for i, mood in enumerate(mood_data):
        angle = i * (360 / len(mood_data))
        x = 300 + 250 * math.cos(math.radians(angle))
        y = 300 + 250 * math.sin(math.radians(angle))
        svg += f"<circle cx='{x:.1f}' cy='{y:.1f}' r='10' fill='{mood['color']}' />\n"

    svg += "</svg>"
    return svg
