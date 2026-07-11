# credits: slides from class

import matplotlib.pyplot as plt

# 1a
def read_data(file_name: str) -> list:
    with open(file_name, "r") as f:
        data = f.read()
    # return data.split("\n")
    return [i.split(",") for i in data.split("\n")][:-1]

# 1b
def list_to_dict(a_list: list) -> dict:
    # {year:int : rainfall:float}
    return {int(item[0][:4]): float(item[1]) for item in a_list}

# 1c
def dict_to_list(a_dict: dict) -> list:
    return [[year, value] for year, value in a_dict.items()]

# 2a
def mean_rainfall(values: list) -> float:
    rain = [float(i[1]) for i in values]
    return sum(rain) / len(rain)

# 2b
def plot_avg(rain_list: list) -> None:
    rain = [float(i[1]) for i in rain_list]
    years = [int(i[0][:4]) for i in rain_list]

    plt.plot(years, rain)
    plt.xlabel("year")
    plt.ylabel("Rainfall (inches)")
    plt.axhline(y=mean_rainfall(rain_list), color="r", linestyle=":")
    plt.show()

# 3a
def high_rain_years() -> list:
    data = dict_to_list(list_to_dict(read_data("november_rain.csv")))
    mean = mean_rainfall(data)
    return[i for i in data if i[1] >= mean * 1.5]

#3b
def percentage_increase() -> None:
    data_dict = list_to_dict(read_data("november_rain.csv"))
    data_list = dict_to_list(data_dict)
    mean = mean_rainfall(data_list)
    high_rain = high_rain_years()

    with open("out.txt", "w") as f:
        for year, rain in high_rain:
            percent = 100 * ((rain - mean) / mean)
            f.write(f"Year: {year}, Average Rainfall in Inches {rain}, Percentage Increase Over Mean: {percent:.2f}%\n")
            # 100 * ((rain - mean) / mean)

if __name__ == "__main__":
    print(read_data("november_rain.csv"))
    plot_avg(read_data("november_rain.csv"))