import csv
try:
    f = open("data.csv", "r")
    reader = csv.reader(f)
    for row in reader:
        print(row)
    f.close()
except FileNotFoundError:
    print("File not found!")
except Exception as e:
    print("Error:", e)