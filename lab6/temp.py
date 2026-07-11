import matplotlib.pyplot as plt

def read_data(file_name: str) -> list:
    with open(file_name, "r") as f:
        data = f.read()
    # return data.split("\n")
    return [i.split(",") for i in data.split("\n")][:-1]

def plot_avg(rain_list: list) -> None:
    rain = [float(i[1]) for i in rain_list]
    years = [int([0]) for i in rain_list]

    plt.plot(years, rain)
    plt.xlabel("year")
    plt.ylabel("Rainfall (inches)")
    plt.axhline(y=mean_rainfall(rain_list), color="r", linestyle=":")
    plt.show()

def high_rain_years() -> list:
    data = dict_to_list(list_to_dict(read_data("november_rain.csv")))
    mean = mean_rainfall(data)
    return[i for i in data if i[1] >= mean * 1.5]

def percentage_increase() -> None:
    high_rain = high_rain_years()

    with open("out.txt", "w") as f:
        for i in high_rain:
            f.write(f"Year: {}, Average Rainfall in Inches {}, Percentage Increase Over Mean: {}\n")
            # 100 * ((rain - mean) / mean)

if __name__ == "__main__":
    print(read_data("november_rain.csv"))
    plot_avg(read_data("november_rain.csv"))