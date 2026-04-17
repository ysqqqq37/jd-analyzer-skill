"""
JD Analyzer - 雷达图生成器（纯 Python + SVG，无外部依赖）
根据五维评分生成雷达图，保存为 SVG 文件。
"""

import json
import sys
import math

DIMENSIONS = ['岗位身份', '工作内容', 'DirtyWork', '发展前景', '待遇评估']

COLORS = ['#4CAF50', '#2196F3', '#FF9800', '#E91E63', '#9C27B0', '#00BCD4']
BG_COLOR = '#1a1a2e'
GRID_COLOR = '#333333'
TEXT_COLOR = '#e0e0e0'
LABEL_COLOR = '#cccccc'


def polar_to_cart(cx, cy, r, angle_deg):
    """极坐标转直角坐标"""
    angle_rad = math.radians(angle_deg - 90)
    x = cx + r * math.cos(angle_rad)
    y = cy + r * math.sin(angle_rad)
    return x, y


def polygon_points(cx, cy, r, n, offset=0):
    """生成正多边形的顶点"""
    points = []
    for i in range(n):
        angle = (360 / n) * i + offset
        x, y = polar_to_cart(cx, cy, r, angle)
        points.append((x, y))
    return points


def generate_radar_svg(scores_list, names, title, output_path):
    """
    生成雷达图 SVG
    """
    n = len(DIMENSIONS)
    # 画布尺寸增大，留足边距
    canvas_w, canvas_h = 520, 560
    cx, cy = 260, 280  # 圆心居中偏下
    max_r = 160  # 最大半径
    label_r = max_r + 45  # 标签距离圆心的半径

    svg_parts = []
    svg_parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {canvas_w} {canvas_h}" width="{canvas_w}" height="{canvas_h}">')
    svg_parts.append(f'<rect width="{canvas_w}" height="{canvas_h}" fill="{BG_COLOR}" rx="12"/>')

    # Title - 顶部居中，留足空间
    svg_parts.append(f'<text x="{canvas_w/2:.0f}" y="40" text-anchor="middle" fill="{TEXT_COLOR}" '
                     f'font-size="18" font-weight="bold" font-family="sans-serif">{title}</text>')

    # Grid rings (20, 40, 60, 80, 100)
    for level in [20, 40, 60, 80, 100]:
        r = max_r * level / 100
        pts = polygon_points(cx, cy, r, n)
        points_str = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        svg_parts.append(f'<polygon points="{points_str}" fill="none" stroke="{GRID_COLOR}" '
                         f'stroke-width="0.8"/>')
        # Level label - 只在顶部显示
        if level in [20, 60, 100]:
            svg_parts.append(f'<text x="{cx:.0f}" y="{cy - r - 6:.0f}" text-anchor="middle" '
                             f'fill="#666666" font-size="10" font-family="sans-serif">{level}</text>')

    # Axis lines
    for i in range(n):
        angle = (360 / n) * i
        ex, ey = polar_to_cart(cx, cy, max_r, angle)
        svg_parts.append(f'<line x1="{cx}" y1="{cy}" x2="{ex:.1f}" y2="{ey:.1f}" '
                         f'stroke="{GRID_COLOR}" stroke-width="0.8"/>')

    # Dimension labels - 智能定位，避免重叠
    for i, dim in enumerate(DIMENSIONS):
        angle = (360 / n) * i
        lx, ly = polar_to_cart(cx, cy, label_r, angle)
        
        # 根据位置调整锚点和偏移
        if abs(angle) < 15 or abs(angle - 360) < 15:  # 顶部
            anchor = 'middle'
            ly -= 8
        elif abs(angle - 72) < 15:  # 右上
            anchor = 'start'
            lx += 5
        elif abs(angle - 144) < 15:  # 右下
            anchor = 'start'
            lx += 5
        elif abs(angle - 216) < 15:  # 左下
            anchor = 'end'
            lx -= 5
        elif abs(angle - 288) < 15:  # 左上
            anchor = 'end'
            lx -= 5
        else:
            anchor = 'middle'
        
        svg_parts.append(f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anchor}" '
                         f'dominant-baseline="middle" fill="{LABEL_COLOR}" '
                         f'font-size="13" font-weight="bold" font-family="sans-serif">{dim}</text>')

    # Data polygons
    for idx, scores in enumerate(scores_list):
        values = [
            scores.get('identity', 0),
            scores.get('content', 0),
            100 - scores.get('dirty_work', 0),  # 反转
            scores.get('development', 0),
            scores.get('salary', 0),
        ]
        color = COLORS[idx % len(COLORS)]
        
        pts = []
        for i in range(n):
            r = max_r * values[i] / 100
            x, y = polar_to_cart(cx, cy, r, (360 / n) * i)
            pts.append((x, y))

        points_str = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        svg_parts.append(f'<polygon points="{points_str}" fill="{color}" fill-opacity="0.2" '
                         f'stroke="{color}" stroke-width="2.5" stroke-linejoin="round"/>')
        for x, y in pts:
            svg_parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{color}"/>')

    # Legend - 底部居中，自动换行
    legend_y = canvas_h - 45
    total_width = sum(len(name) * 13 + 50 for name in names)
    legend_x = (canvas_w - total_width) / 2 + 10
    
    for idx, name in enumerate(names):
        color = COLORS[idx % len(COLORS)]
        svg_parts.append(f'<rect x="{legend_x:.0f}" y="{legend_y:.0f}" width="16" height="16" '
                         f'fill="{color}" rx="3"/>')
        svg_parts.append(f'<text x="{legend_x + 22:.0f}" y="{legend_y + 12:.0f}" fill="{TEXT_COLOR}" '
                         f'font-size="13" font-family="sans-serif">{name}</text>')
        legend_x += len(name) * 13 + 55

    svg_parts.append('</svg>')

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(svg_parts))
    print(f"雷达图已保存: {output_path}")


def main():
    args = {a: v for a, v in zip(sys.argv[1::2], sys.argv[2::2])}
    
    mode = args.get('--mode', 'single')
    title = args.get('--title', 'JD 分析')
    output = args.get('--output', '/tmp/jd-radar.svg')
    
    if mode == 'single':
        scores = {
            'identity': int(args.get('--identity', 50)),
            'content': int(args.get('--content', 50)),
            'dirty_work': int(args.get('--dirty', 50)),
            'development': int(args.get('--dev', 50)),
            'salary': int(args.get('--salary', 50)),
        }
        name = args.get('--name', title.split('-')[0] if '-' in title else '岗位')
        generate_radar_svg([scores], [name], title, output)
    
    elif mode == 'compare':
        data = json.loads(args.get('--data', '[]'))
        scores_list = []
        names = []
        for item in data:
            scores_list.append({
                'identity': item.get('identity', 50),
                'content': item.get('content', 50),
                'dirty_work': item.get('dirty', 50),
                'development': item.get('dev', 50),
                'salary': item.get('salary', 50),
            })
            names.append(item.get('name', '?'))
        generate_radar_svg(scores_list, names, title, output)


if __name__ == '__main__':
    main()
