import csv


def load_data():
    rows = []

    with open("data/source.csv", "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            rows.append(row)

    return rows


def main():
    rows = load_data()

    print("Строк данных:", len(rows))
    print("Столбцы:", list(rows[0].keys()))
    print("Первая запись:", rows[0])


if __name__ == "__main__":
    main()