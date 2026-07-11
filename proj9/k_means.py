import random
import math
import csv
import matplotlib.pyplot as plt


# 3.1 Load only selected columns from a CSV file and store them in a dictionary
def load_numerical_data(filename: str, column_titles: list) -> dict:
    """Load data from a CSV file and return a dictionary with keys being the
    row number and values as tuples of the data in each row, converted to float.

    Args:
        filename: The name of the CSV file to load.
        column_titles: A list of columns to load.

    Returns:
        A dictionary where each element corresponds to a data point, with keys
        corresponding to the row number and values as a tuple of floats.

    Example:
        If column_titles = ['Col1', 'Col3'], and the CSV file has the following data:
            Col1, Col2, Col3
             2.4,  5.6,  7.8
            10.0, 42.5, -3.2
            31.4,  0.5, 12.3
        Then the return dictionary will be:
            {0: (2.4, 7.8), 1: (10, -3.2), 2: (31.4, 12.3)}
    """
    data = {}

    with open(filename, "r") as file:
        reader = csv.Dictreader(file)
        
        row_index = 0

        for row in reader:
            values = tuple(float(row[col]) for col in column_titles)
            data[row_index] = values
            row_index +=1

    return data

data = (load_numerical_data("earthquakes.csv", ("latitude","longitude")))
print(data[0])
print(data[1])


# 3.2 Implement a distance function
def euclid_dist(point1: tuple, point2: tuple) -> float:
    """Compute the Eucledian distance between two points represented as tuples.
    Listing 7.1 in PPC, with modifications for compliance to PEP8

    Args:
        point1: A tuple representing a point in n-dimensional space.
        point2: A tuple representing a point in n-dimensional space.

    Returns:
        float: The Euclidean distance between the two points.

    Example:
        euclid_dist((1, 2.5), (2.1, 4)) should return 1.86 (approximately).
    """
    total = 0

    for i in range(len(point1)):
        total += (point1[i] - point2[i]) ** 2

    return math.sqrt(total)


# 3.3 Initialize centroids
def create_centroids(k: int, data: dict) -> list:
    """Create k centroids by picking random points from the data until
    you have k unique centroids.

    Args:
        k: The number of centroids to create.
        data: A dictionary where each element corresponds to a data point, with keys
            corresponding to the row number and values as tuples of floats.

    Returns:
        list: a list of centroids, each centroid is a tuple of floats.
    """
    centroids = []
    values = list(data.values())

    while len(centroids) < k:
        point = random.choice(values)

        if point not in centroids:
            centroids.append(point)

    return centroids

centroids = create_centroids(5, data)
print(centroids) # prints a list coordinate tuples


# 3.4 Compute clusters
def create_clusters(k: int, centroids: list, data: dict, repeats=100) -> tuple:
    """Create clusters using the k-means algorithm
    From Listing 7.8, modified to comply with PEP8
    Args:
        k: how many clusters to create
        centroids: the list of centroids, one per cluster
        values: list of tuples
        repeats: how many iterations to run

    Returns:
        list, list: two lists are returned -- one is a list of clusters and the
            second one is the list of centroids
    """
    values = list(data.values())

    for i in range(repeats):

        clusters = []
        for j in range(k):
            clusters.append([])

        # assign each point to closest centroid
        for point in values:
            distances = []

            for c in centroids:
                distances.append(euclid_dict(point, c))

            min_index = distances.index(min(distances))
            clusters[index].append(point)

        # recompute centroids
        new_centroids = []
        
        for i in range(len(clusters)):
            cluster = clusters[i]

            if len(cluster) == 0:
                new_centroids.append(centroids[i])
                continue

            dimensions = len(cluster[0])
            new_point = []

            for d in range(dimensions):
                total = 0

                for point in cluster:
                    total += point[d]

                avg = total / len(cluster)
                new_point.append(avg)

            new_centroids.append(tuple(new_point))

        centroids = new_centroids

    return clusters, centroids


# 3.5 Extra Credit: cluster visualization
def visualize_clusters(dataset_name: str, titles: list, clusters: list, centroids: list) -> plt.Figure:
    """OPTIONAL - Extra credit
    Visualize the clusters and centroids. Use a different color for each cluster.
    Args:
        dataset_name: The name of the dataset
        titles: list of string column titles
        clusters: list of lists of tuples
        centroids: list of tuples
    Returns:
        matplotlib.pyplot.Figure: The figure object
    """
    colors = ['r', 'g', 'b', 'y', 'c', 'm', 'k']

    plt.figure()

    # plot clusters
    for i in range(len(clusters)):
        cluster = clusters[i]

        x_vals = []
        y_vals = []

        for point in cluster:
                x_vals.append(point[0])
                y_vals.append(point[1])


        plt.scatter(x_vals, y_vals, color=colors[i % len(colors)])

    # plot centroids
    for centroid in centroids:
        plt.scatter(centroid[0], centroid[1], marker="*", color="k", s=200)

    plt.xlabel(titles[0])
    plt.ylabel(titles[1])
    plt.title(f"{dataset_name} Clusters k = 5")

    plt.savefig(f"clusters_{dataset_name}_{'_'.join(titles)}.png")

    return plt.gcf()


def main():
    """Main driver for the program."""

    # Specifies the files and columns to analyze in the keys, and the number
    # of clusters in the values.
    datasets = {
        ("earthquakes", ("latitude", "longitude")): 5,
        ("earthquakes", ("depth", "mag")): 5,
        ("cs210_scores", ("Projects", "Exams")): 5,
    }
    # Feel free to add more datasets or column pairs and experiment with different values of k

    # Compute clusters for all datasets
    for (dataset, titles), k in datasets.items():
        print(f"\nDataset: {dataset} {titles}")
        # Part 8.1
        data = load_numerical_data(dataset + ".csv", column_titles=titles)

        # Part 8.3
        centroids = create_centroids(k, data)
        print("Initialized the centroids.")

        # Parts 8.2 and 8.4 (create_clusters calls euclid_dist)
        clusters, centroids = create_clusters(k, centroids, data)
        print("\nCreated the clusters.")

        # Optional extra-credit 8.5
        visualize_clusters(dataset, titles, clusters, centroids)
        print("Visualized the clusters.")


if __name__ == "__main__":
    main()