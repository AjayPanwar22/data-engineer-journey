import csv

with open("student.csv") as f : 
    for row in csv.DictReader(f) : 
        print(f"name : {row["name"]} , marks : {row["marks"]}")