import csv

def export_csv(data):
    file = "report.csv"

    with open(file, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Device", "Status", "Latency"])

        for k, v in data.items():
            writer.writerow([k, v["status"], v["latency"]])

    return file