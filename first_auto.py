import csv

# Writing to a CSV file
data = [
    ['Name', 'Age', 'City'],
    ['Alice', 30, 'New York'],
    ['Bob', 25, 'London'],
    ['Charlie', 35, 'Paris']
]

with open('output.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerows(data)

print("Data written to output.csv")

# Reading from a CSV file
with open('output.csv', 'r') as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)



def index_of_max(lst):
    """Returns the index of the maximum element in a list."""
    if not lst:
        return None
    max_value = max(lst)
    return lst.index(max_value)