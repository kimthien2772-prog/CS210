import titanic
import csv
import statistics as stat
import math
import matplotlib.pyplot as plt

#credits: slides from class, titanic.py code provided in files

# 3.1 Load the dataset
def load_data(file_name: str, types: dict) -> dict:
    '''
    Load Titanic data from a CSV file into a dictionary.

    Each key in the returned dictionary is a tuple (column, data_type),
    and each value is a list containing the converted column data.

    Args:
        file_name (str): Name of the CSV file to read.
        types (dict): Dictionary mapping column names (str) to their data types.

    Returns:
        dict: Dictionary containing the dataset, where keys are tuples
            (column_name, data_type) and values are lists of column values.
    '''
    data = {}
    for column, data_type in types.items():
        data[(column, data_type)] = []

    with open(file_name, "r") as f:
        reader = csv.reader(f)
        headers = next(reader)

        col_index = {}
        for column in types:
            col_index[column] = headers.index(column)
        
        for row in reader:
            for column, data_type in types.items():
                value = row[col_index[column]]
                data[(column, data_type)].append(data_type(value))

    return data

# 3.2 Data summaries
def summarize(data: dict) -> None:
    '''
    Print summary statistics for each column in the dataset.

    For numerical columns, the function prints the minimum, maximum, mean,
    standard deviation, and mode. For non-numerical columns, the function
    prints the number of unique values and the most common value.

    Args:
        data (dict): Dictionary containing the dataset columns and values.

    Returns:
        None
    '''
    for (column, data_type), values in data.items():
        print(f"Statistics for {column}:")

        # numerical columns
        if data_type in (int, float):

            min_val = min(values)
            max_val = max(values)
            mean_val = stat.mean(values)
            stdev_val = stat.stdev(values)
            mode_val = stat.mode(values)
            
            print(f"{'min:':>10} {min_val:>6.1f}")
            print(f"{'max:':>10} {max_val:>6.1f}")
            print(f"{'mean:':>10} {mean_val:>6.1f}")
            print(f"{'stdev:':>10} {stdev_val:>6.1f}")
            print(f"{'mode:':>10} {mode_val:>6.1f}")
        # non-numerical columns
        else:
            unique_count = len(set(values))
            most_common = stat.mode(values)

            print(f"Number of unique values: {unique_count}")
            print(f"Most common value: {most_common}")

        print()

# 3.3 Data correlations (Pearson formula)
def pearson_corr(x: list, y: list) -> float:
    '''
    Computes the Pearson correlation coefficient between two lists of numbers.

    The Pearson correlation coefficient measures the strength and direction
    of the linear relationship between two variables and ranges from -1 to 1.

    Args:
        x (list): List of numerical values (ints or floats).
        y (list): List of numerical values (ints or floats).

    Returns:
        float: Pearson correlation coefficient rounded to two decimal places.
    '''
    if len(x) != len(y):
        raise ValueError("Lists must have same length")

    n = len(x)
    mean_x = sum(x) / n
    mean_y = sum(y) / n

    numerator = 0
    sum_x = 0
    sum_y = 0

    for i in range(n):
        dx = x[i] - mean_x
        dy = y[i] - mean_y
        numerator += dx * dy
        sum_x += dx ** 2
        sum_y += dy ** 2

    denominator = math.sqrt(sum_x) * math.sqrt(sum_y)

    r = numerator / denominator
    return round(r, 2)

# 3.4 Visualization
def survivor_vis(data: dict, col_1: tuple, col_2: tuple):
    '''
    Create a scatter plot visualizing survival in the Titanic dataset.

    Survivors and non-survivors are displayed using different colors and
    marker styles. The plot is saved as a PNG file and displayed.

    Args:
        data (dict): Dictionary containing the Titanic dataset.
        col_1 (tuple): Tuple containing the column name and data type for the
                       x-axis variable.
        col_2 (tuple): Tuple containing the column name and data type for the
                       y-axis variable.

    Returns:
        The generated matplotlib figure.
    '''
    x_values = data[col_1]
    y_values = data[col_2]
    survived = data[('Survived', int)]

    x_survived = []
    y_survived = []
    x_died = []
    y_died = []

    for i in range(len(survived)):
        if survived[i] == 1:
            x_survived.append(x_values[i])
            y_survived.append(y_values[i])
        else:
            x_died.append(x_values[i])
            y_died.append(y_values[i])

    fig = plt.figure(figsize=(8, 4))

    plt.scatter(x_survived, y_survived,
                marker='o', c='green', label='Survived')

    plt.scatter(x_died, y_died,
                marker='x', c='red', label='Died')

    plt.xlabel(col_1[0])
    plt.ylabel(col_2[0])
    plt.title("Survival of Titanic Passengers")
    plt.legend()

    filename = f"scatter_{col_1[0]}_{col_2[0]}.png"
    plt.savefig(filename)

    plt.show(block=False)

    return fig

# Main program
def main():
    '''
    Loads the Titanic dataset, prints summary statistics, computes Pearson
    correlations between selected variables and survival, and generates
    scatter plots to visualize data relationships.
    '''
    titanic_types = {
        'PassengerId': int,
        'Survived': int,
        'Pclass': int,
        'Sex': str,
        'Age': float,
        'SibSp': int,
        'Parch': int,
        'Fare': float,
        'Embarked': str,
        'FamilySize': int,
        'age_group': str
    }

    data = load_data("titanic_clean.csv", titanic_types)

    print("\nPart 3.2")
    summarize(data)

    print("\nPart 3.3")

    corr_age = pearson_corr(data[('Age', float)],
                            data[('Survived', int)])
    print(f"Correlation between age and survival is {corr_age:.2f}")

    corr_fare = pearson_corr(data[('Fare', float)],
                             data[('Survived', int)])
    print(f"Correlation between fare and survival is {corr_fare:.2f}")

    corr_family = pearson_corr(data[('FamilySize', int)],
                               data[('Survived', int)])
    print(f"Correlation between family size and survival is {corr_family:.2f}")

    print("\nPart 3.4")

    survivor_vis(data, ('Age', float), ('Fare', float))
    survivor_vis(data, ('Age', float), ('Pclass', int))
    survivor_vis(data, ('Age', float), ('Parch', int))


if __name__ == "__main__":
    main()