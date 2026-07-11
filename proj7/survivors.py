import matplotlib.pyplot as plt
from titanic import load_data

# Categorize ages into groups
def age_group(age):
    if age <= 12:
        return "0-12"
    elif age <= 19:
        return "13-19"
    elif age <= 39:
        return "20-39"
    elif age <= 59:
        return "40-59"
    else:
        return "60+"

def main():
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

    ages = data[('Age', float)]
    survived = data[('Survived', int)]

    groups = ["0-12", "13-19", "20-39", "40-59", "60+"]

    survived_counts = [0, 0, 0, 0, 0]
    died_counts = [0, 0, 0, 0, 0]

    for i in range(len(ages)):
        group = age_group(ages[i])
        index = groups.index(group)

        if survived[i] == 1:
            survived_counts[index] += 1
        else:
            died_counts[index] += 1

    # total count
    plt.figure(figsize=(8,4))

    plt.bar(groups, survived_counts, label="Survived")
    plt.bar(groups, died_counts, bottom=survived_counts, label="Died")

    plt.title("Count of survivors by age group")
    plt.ylabel("Count")
    plt.legend()
    plt.savefig("survivors_age_counts.png")
    plt.show(block=False)

if __name__ == "__main__":
    main()