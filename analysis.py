"""Reproduce the descriptive results and two charts for the Hong Kong case study."""

import csv
import json
from pathlib import Path
from statistics import correlation

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent


def chart_font(size, bold=False):
    names = ('DejaVuSans-Bold.ttf', 'segoeuib.ttf') if bold else ('DejaVuSans.ttf', 'segoeui.ttf')
    for name in names:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default(size=size)


def load_series():
    with (ROOT / 'annual-series.csv').open(encoding='utf-8', newline='') as file:
        rows = list(csv.DictReader(file))

    years = [int(row['year']) for row in rows]
    if years != list(range(1997, 2026)):
        raise ValueError('Expected 29 consecutive annual observations for 1997–2025.')

    price = [float(row['price_index']) for row in rows]
    men = [float(row['men_median_age']) for row in rows]
    women = [float(row['women_median_age']) for row in rows]
    return years, price, men, women


def draw_chart(name, title, subtitle, source, years, series, ticks):
    image = Image.new('RGB', (1160, 590), '#ffffff')
    draw = ImageDraw.Draw(image)
    heading = chart_font(35, bold=True)
    body = chart_font(22)
    label = chart_font(19)
    draw.text((42, 30), title, font=heading, fill='#132c38')
    draw.text((44, 82), subtitle, font=body, fill='#49616d')

    left, top, right, bottom = 92, 145, 1110, 464

    def x(year):
        return left + (year - years[0]) * (right - left) / (years[-1] - years[0])

    def y(value):
        return bottom - (value - ticks[0]) * (bottom - top) / (ticks[-1] - ticks[0])

    for tick in ticks:
        draw.line((left, y(tick), right, y(tick)), fill='#dbe5e7', width=2)
        draw.text((left - 13, y(tick)), str(tick), font=label, fill='#49616d', anchor='rm')
    for year in (1997, 2000, 2005, 2010, 2015, 2020, 2025):
        draw.text((x(year), bottom + 14), str(year), font=label, fill='#49616d', anchor='mt')

    legend_x = left
    for series_name, values, color in series:
        points = [(x(year), y(value)) for year, value in zip(years, values)]
        draw.line(points, fill=color, width=5, joint='curve')
        for px, py in points:
            draw.ellipse((px - 4, py - 4, px + 4, py + 4), fill=color)
        draw.line((legend_x, 529, legend_x + 30, 529), fill=color, width=5)
        draw.text((legend_x + 42, 529), series_name, font=label, fill='#132c38', anchor='lm')
        legend_x += round(draw.textlength(series_name, font=label)) + 84

    draw.text((left, 559), source, font=label, fill='#49616d')
    image.save(ROOT / name, optimize=True)


def main():
    years, price, men, women = load_series()
    price_growth = [100 * (current / previous - 1) for previous, current in zip(price, price[1:])]
    men_change = [current - previous for previous, current in zip(men, men[1:])]
    women_change = [current - previous for previous, current in zip(women, women[1:])]
    results = {
        'years': len(years),
        'annual_changes': len(price_growth),
        'price_index_change_1997_2025_pct': round(100 * (price[-1] / price[0] - 1), 2),
        'price_index_change_2021_2025_pct': round(100 * (price[-1] / price[years.index(2021)] - 1), 2),
        'men_median_age_change_years': round(men[-1] - men[0], 1),
        'women_median_age_change_years': round(women[-1] - women[0], 1),
        'men_same_year_pearson_r': round(correlation(price_growth, men_change), 3),
        'women_same_year_pearson_r': round(correlation(price_growth, women_change), 3),
    }
    draw_chart(
        'price-index.png', 'Private domestic property prices',
        'Territory-wide all-classes index, 1999 = 100',
        'Source: Hong Kong Rating and Valuation Department', years,
        [('All classes', price, '#006c65')], (0, 100, 200, 300, 400, 450),
    )
    draw_chart(
        'first-marriage-age.png', 'Median age at first marriage',
        'Hong Kong, in years', 'Source: Hong Kong Census and Statistics Department, Table 115-01011',
        years, [('Men', men, '#00667c'), ('Women', women, '#a24130')], (25, 27, 29, 31, 33, 35),
    )
    print(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
