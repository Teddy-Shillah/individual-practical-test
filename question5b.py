# q5_multithreaded_data.py
"""
This script demonstrates creating three threads that download datasets and then process them.

It uses requests to fetch datasets and threading for concurrency. The processing steps are separated per thread.
"""
import threading
import requests
import csv
from functools import reduce

DATASETS = {
    'population': 'https://raw.githubusercontent.com/datasets/population/master/data/population.csv',
    'covid': 'https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/latest/owid-covid-latest.csv',
    'temp': 'https://datahub.io/core/global-temp/r/annual.csv'
}

results = {}
lock = threading.Lock()

def download_and_store(key, url):
    print(f"Starting download {key}")
    r = requests.get(url, timeout=30)
    r.raise_for_status()
    print(f"Completed download {key}")
    with lock:
        results[key] = r.text

def process_population(text):
    rows = list(csv.DictReader(text.splitlines()))
    rows_2020 = [r for r in rows if r['Year'] == '2020']
    mapped = [(r['Country Name'], int(float(r['Value']))) for r in rows_2020]
    total = reduce(lambda a,b: a+b, (p for _,p in mapped), 0)
    print('Total population (2020):', total)

def process_covid(text):
    rows = list(csv.DictReader(text.splitlines()))
    total_new = 0
    for r in rows:
        try:
            total_new += float(r.get('new_cases', 0) or 0)
        except Exception:
            pass
    print('Total new COVID cases (sum):', total_new)

def process_temp(text):
    rows = list(csv.reader(text.splitlines()))
    header = rows[0]
    data_rows = rows[1:]
    # Assume temperature column is the last one
    temps = [float(r[-1]) for r in data_rows if r[-1]]
    avg_temp = sum(temps) / len(temps) if temps else 0
    print('Average global temperature (annual):', avg_temp)

if __name__ == "__main__":
    threads = []

    # Download threads
    for key, url in DATASETS.items():
        t = threading.Thread(target=download_and_store, args=(key, url))
        threads.append(t)
        t.start()

    # Wait for all downloads to complete
    for t in threads:
        t.join()

    print("\nProcessing downloaded data...\n")

    # Process each dataset
    if 'population' in results:
        process_population(results['population'])
    if 'covid' in results:
        process_covid(results['covid'])
    if 'temp' in results:
        process_temp(results['temp'])

    print("\nAll processing complete.")
