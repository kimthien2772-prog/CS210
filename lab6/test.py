import json
import statistics as stat
import pandas

def filter_arr(an_arr, low_lim=0):
    return [x for x in an_arr if x >= low_lim]

def read_data(file_name, keys):
    with open(file_name, "r") as f:
        data = json.load(f)

    arrays = []
    for key in keys:
        arrays.append([city[key] for city in data])

    return arrays

def stats(an_array: list) -> dict:
    return {
        'min': min(an_array),
        'max': max(an_array),
        'range': max(an_array) - min(an_array),
        'mean': stat.mean(an_array),
        'mode': stat.mode(an_array),
        'var': stat.variance(an_array),
        'stdev': stat.stdev(an_array)
    }

def print_stats(file_name: str):
    keys = ["pop2023", "growth", "density"]
    arrays = read_data(file_name, keys)

    pop_arr, growth_arr, density_arr = arrays

    pop_arr = [p for p in pop_arr if p != -1 and p >= 10000]

    pop_stats = stats(pop_arr)
    growth_stats = stats(growth_arr)
    density_stats = stats(density_arr)

    rows = [pop_stats, growth_stats, density_stats]
    row_names = ["population", "growth", "density"]

    table = pandas.DataFrame(rows, index=row_names)
    print(table)

if __name__ == "__main__":
    print_stats('population.json')