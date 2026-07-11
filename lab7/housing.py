import csv
import matplotlib.pyplot as plt
from pprint import pprint

# credits: 

def read_data(filename: str) -> dict:
    with open(filename, "r") as f:
        csv_reader = csv.reader(f)
        header = next(csv_reader)

        city_dict = {}

        for row in csv_reader:
            city = row[0]
            country = row[1]

            scores = {}
            for i in range(2, len(header)):
                scores[header[i]] = row[i]

            city_dict[(city, country)] = scores

        return city_dict

def create_total_score(data_dict: dict) -> None:
    metrics = ["Housing", "Cost_of_Living", "Commute", "Safety", "Healthcare", "Education"]

    for scores in data_dict.values():
        total = 0.0
        for m in metrics:
            total += float(scores[m])
        scores["total_score"] = total


def plot_data(data_dict: dict) -> None:
    housing_scores = []
    cost_scores = []

    for scores in data_dict.values():
        housing_scores.append(float(scores["Housing"]))
        cost_scores.append(float(scores["Cost_of_Living"]))

    plt.scatter(housing_scores, cost_scores, color="pink")
    plt.xlabel("Housing")
    plt.ylabel("Cost_of_Living")
    plt.title("Housing vs Cost of Living")
    plt.savefig("housing.png")
    plt.show()


if __name__ == "__main__":
    data = read_data("city-scores.csv")
    create_total_score(data)

    pprint(data)
    plot_data(data)