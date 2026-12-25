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

def calculate_by_category(rows, column_name):
    totals = {}

    for row in rows:
        category = row["Category"]
        number = float(row[column_name])

        if category not in totals:
            totals[category] = 0.0

        totals[category] = totals[category] + number

    return totals


def find_best_category(totals):
    best_category = ""
    best_value = 0.0

    for category in totals:
        if best_category == "" or totals[category] > best_value:
            best_category = category
            best_value = totals[category]

    return best_category

def main():
    rows = load_data()

    total_sales = calculate_sum(rows, "Sales")
    total_profit = calculate_sum(rows, "Profit")
    average_sales = calculate_average(rows, "Sales")

    category_sales = calculate_by_category(rows, "Sales")
    category_profit = calculate_by_category(rows, "Profit")

    best_sales_category = find_best_category(category_sales)
    best_profit_category = find_best_category(category_profit)

    print("Общие продажи, долл.:", round(total_sales, 2))
    print("Общая прибыль, долл.:", round(total_profit, 2))
    print("Средние продажи на одну строку CSV, долл.:", round(average_sales, 2))

    print("Продажи и прибыль по категориям:")
    for category in category_sales:
        print(
            category,
            "Продажи:", round(category_sales[category], 2),
            "Прибыль:", round(category_profit[category], 2)
        )

    print("Категория с наибольшими продажами:", best_sales_category)
    print("Категория с наибольшей прибылью:", best_profit_category)

if __name__ == "__main__":
    
    main()