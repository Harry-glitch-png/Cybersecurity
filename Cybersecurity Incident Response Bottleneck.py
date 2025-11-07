import csv
import pandas as pd

# Show all rows and columns
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)

# Prevent line wrapping in wide columns
pd.set_option('display.width', None)
pd.set_option('display.max_colwidth', None)

# Store rows as a list of dictionaries
rows = []

#Checks if a valid file has been entered and stores it as a dictionary
def file_storage(problem_file):
    try:
        with open(problem_file, "r", newline='', encoding='utf-8') as ci:
            reader = csv.DictReader(ci)
            for row in reader:
                rows.append(row)
    except FileNotFoundError:
        print("Error: The file was not found. Check the filename or path.")

problem_file = input("Please enter the problem file path: ")
file_storage(problem_file)
df = pd.DataFrame(rows)

print("\nProper column-wise DataFrame:\n")
#print(df)
print("\n", df[df["category"] == "Phishing"])