import json
import statistics as stat
import pandas
#credit: slides from class

def read_data(file_name: str, keys: list) -> list:
    with open(file_name, "r") as f:
        data = json.load(f)
    
    arrays = []
    for key in keys:
        arrays.append([city[key] for city in data])
        return arrays

def filter_arr(an_arr, low_lim=0):
    return [x for x in an_arr if x >= low_lim]    
        
def stats(an_array):
    stats_dict = {
        'min': min(an_array), 
        'max': max(an_array), 
        'range': max(an_array) - min(an_array),
        'mean': stat.mean(an_array), 
        'mode': stat.mode(an_array),
        'var': stat.variance(an_array), 
        'stdev': stat.stdev(an_array)
    }
    return stats_dict

def print_stats(file_name):
    keys = ["pop2023", "pop2020", "density", "growth"]

    arrays = read_data(file_name, keys)

    for i in range(len(keys)):
        key = keys
        arr = arrays[i]

        arr = filter_arr(arr, 0)

        print(f"\nStats for {key}:")
        s = stats(arr)
        for stat_name in s:
            print(f" {stat_name}: {s[stat_name]}")

if __name__ == "__main__":
    print_stats('population.json')

#2.2 Compute the statistics for an Array

def stats(an_array: list) -> dict:
    arr_stats = {
        'min': min(an_array), 
        'max': max(an_array), 
        'range': max(an_array) - min(an_array),
        'mean': stat.mean(an_array), 
        'mode': stat.mode(an_array),
        'var': stat.variance(an_array), 
        'stdev': stat.stdev(an_array)
    }
    return arr_stats

# 2.3 Print the Statistics

def print_stats(file_name: str):
    keys = ["pop2023", "growth", "density"]
    arrays = read_data(file_name, keys)

    pop_arr = arrays[0]
    growth_arr = arrays[1]
    density_arr = arrays[2]
    pop_arr = [p for p in pop_arr if p!= -1 and p>=10000]
    
    pop_stats = stats(pop_arr)
    growth_stats = stats(growth_arr)
    density_stats = stats(density_arr)

# table
    rows = [pop_stats, growth_stats, density_stats]
    row_names = ["population", "growth", "density"]

    table = pandas.DataFrame(rows, index=row_names)
    print(table)

if __name__ == "__main__":
    print_stats('population.json')

#3.2 histograms

def plot_hist(data, nbins=10):
    plt.hist(data, bins=nbins)
    plt.xlabel('Density')
    plt.ylabel('Count')
    plt.title('DensityHistogram')
    plt.show()  

if __name__ == "__main__":
    file_name = 'population.json'
    [pop, lat, lon, dens] = read_data(
        file_name,
        ['pop2023', 'lat', 'lon', 'density']
    )

    plot_pop_data(pop, lat, lon)
    plot_hist(dens)