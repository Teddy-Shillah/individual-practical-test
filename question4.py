# q4_population.py
import csv
import requests
from functools import reduce

POP_URL = "https://raw.githubusercontent.com/datasets/population/master/data/population.csv"


def download_csv(url: str) -> str:
    r = requests.get(url, timeout=20)
    r.raise_for_status()
    return r.text


def parse_population(csv_text: str):
    rows = list(csv.DictReader(csv_text.splitlines()))
    return rows


if __name__ == "__main__":
    print("Downloading population data...")
    text = download_csv(POP_URL)
    rows = parse_population(text)

    # show immutability: original sample head
    print("Rows before transformations (first 5):")
    for r in rows[:5]:
        print(r)

    # filter Year == '2020'
    rows_2020 = list(filter(lambda r: r['Year'] == '2020', rows))

    # map to (Country Name, Population)
    mapped = list(map(lambda r: (r['Country Name'], int(float(r['Value']))), rows_2020))

    # sort desc and show top 5
    top5 = sorted(mapped, key=lambda x: x[1], reverse=True)[:5]
    print("\nTop 5 countries by population (2020):")
    for name, pop in top5:
        print(name, pop)

    # total world population (reduce)
    total_world = reduce(lambda a, b: a + b, (p for _, p in mapped), 0)
    print("\nTotal world population (sum of countries in file for 2020):", total_world)

    # NOTE: Average for African countries requires a mapping from country -> region.
    # One approach: fetch restcou
