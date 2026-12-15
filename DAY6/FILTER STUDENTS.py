import csv
try:
    f = open("data.csv", "r")
    reader = csv.reader(f)
    next(reader)
    out = open("filtered.csv", "w", newline="")
    writer = csv.writer(out)
    writer.writerow(["Name", "Age", "City"])
    for row in reader:
        age = int(row[1])
        if age > 20:
            writer.writerow(row)
    f.close()
    out.close()
    print("Filtered data saved successfully!")
except FileNotFoundError:
    print("File not found!")
except ValueError:
    print("Invalid age value!")
except Exception as e:
    print("Error:", e)