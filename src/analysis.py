from load_data import load_data


def calculate_sum(rows, column_name):
    total = 0.0

    for row in rows:
        number = float(row[column_name])
        total = total + number

    return total


def calculate_average(rows, column_name):
    total = calculate_sum(rows, column_name)
    average = total / len(rows)

    return average


def main():
    rows = load_data()

    total_sales = calculate_sum(rows, "Sales")
    total_profit = calculate_sum(rows, "Profit")
    average_sales = calculate_average(rows, "Sales")

    print("Общие продажи, долл.:", round(total_sales, 2))
    print("Общая прибыль, долл.:", round(total_profit, 2))
    print("Средние продажи на одну строку CSV, долл.:", round(average_sales, 2))


if __name__ == "__main__":
    main()