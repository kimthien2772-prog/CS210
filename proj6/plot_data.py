#credit: slides from class, https://plotly.com/python/scatter-plots-on-maps/

import json
import matplotlib.pyplot as plt
import plotly.express as px

#3.1 Data Visualization
def read_data(file_name, keys):
    with open(file_name) as f:
        data = json.load(f)

    arrays = []

    for key in keys:
        one_key_arr = []
        for city in data:
            one_key_arr.append(city[key])
        arrays.append(one_key_arr)

    return arrays

def plot_pop_data(pop, lat, lon):
    sizes = [p / 500 for p in pop]

    plt.scatter(lon, lat, s=sizes, color="blue")
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.title("Oregon City Populations")
    plt.show()

# 3.2 histograms
def plot_hist(data, nbins=10):
    plt.hist(data, bins=nbins, color="blue")
    plt.xlabel("Density")
    plt.ylabel("Count")
    plt.title("Density Histogram")
    plt.show()


# Extra Credit Map (Plotly)
def plot_pop_map(pop, lat, lon):
    new_pop = []
    new_lat = []
    new_lon = []

    for i in range(len(pop)):
        if pop[i] != -1 and pop[i] >= 10000:
            new_pop.append(pop[i])
            new_lat.append(lat[i])
            new_lon.append(lon[i])

    fig = px.scatter_geo(
        lat=new_lat,
        lon=new_lon,
        size=new_pop,
        scope="usa",
        projection="albers usa",
        title="Oregon City Populations"
    )

    fig.write_html("screenshot_map.html")
    print("Saved screenshot_map.html -> open in browser to view the map")

def main():
    file_name = "population.json"

    [pop, lat, lon, dens] = read_data(file_name, ["pop2023", "lat", "lon", "density"])

    plot_pop_data(pop, lat, lon)
    plot_hist(dens)
    plot_map(pop, lat, lon)

if __name__ == "__main__":
    main()