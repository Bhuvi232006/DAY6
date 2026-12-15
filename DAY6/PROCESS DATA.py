import csv
try:
    f = open("data.csv", "r")
    reader = csv.reader(f)
    next(reader)
    for row in reader:
        age = int(row[1])
        if age > 20:
            print(row)
    f.close()
except FileNotFoundError:
    print("File not found!")

except ValueError:
    print("Invalid age value!")

except Exception as e:
    print("Error:", e)