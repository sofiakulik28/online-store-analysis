from load_data import load_data
import numpy as np
import matplotlib.pyplot as plt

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

def calculate_by_month(rows, column_name):
    totals = {}

    for row in rows:
        date_parts = row["Order Date"].split("/")
        month = date_parts[0]
        year = date_parts[2]

        if len(month) == 1:
            month = "0" + month

        year_month = year + "-" + month
        number = float(row[column_name])

        if year_month not in totals:
            totals[year_month] = 0.0

        totals[year_month] = totals[year_month] + number

    return totals

def calculate_by_region(rows, column_name):
    totals = {}

    for row in rows:
        region = row["Region"]
        number = float(row[column_name])

        if region not in totals:
            totals[region] = 0.0

        totals[region] = totals[region] + number

    return totals

def calculate_profit_margin(total_profit, total_sales):
    margin = total_profit / total_sales * 100
    return margin

def draw_monthly_chart(months, month_sales):
    sales_values = []

    for month in months:
        sales_values.append(month_sales[month])

    fig, ax = plt.subplots(figsize=(14, 6))
    ax.plot(months, sales_values, marker="o")
    visible_months = months[::3]
    visible_months.append(months[-1])
    ax.set_xticks(visible_months)
    ax.set_title("Продажи по месяцам")
    ax.set_xlabel("Месяц")
    ax.set_ylabel("Продажи, долл.")
    ax.tick_params(axis="x", rotation=45)

    fig.savefig("charts/monthly_sales.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

def draw_category_chart(category_sales):
    categories = []
    sales_values = []

    for category in category_sales:
        categories.append(category)
        sales_values.append(category_sales[category])

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.bar(categories, sales_values)
    ax.set_ylim(bottom=0)
    ax.set_title("Продажи по категориям")
    ax.set_xlabel("Категория")
    ax.set_ylabel("Продажи, долл.")

    fig.savefig("charts/sales_by_category.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

def draw_sales_histogram(sales_values):
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.hist(sales_values, bins=20)
    ax.set_title("Распределение продаж")
    ax.set_xlabel("Продажи, долл.")
    ax.set_ylabel("Количество строк")

    fig.savefig("charts/sales_distribution.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

def draw_discount_profit_scatter(rows):
    discount_values = []
    profit_values = []

    for row in rows:
        discount_values.append(float(row["Discount"]))
        profit_values.append(float(row["Profit"]))

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.scatter(discount_values, profit_values)
    ax.set_title("Связь скидки и прибыли")
    ax.set_xlabel("Скидка")
    ax.set_ylabel("Прибыль, долл.")

    fig.savefig("charts/discount_vs_profit.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


def main():
    rows = load_data()

    draw_discount_profit_scatter(rows)

    sales_values = []
    

    for row in rows:
        sales_values.append(float(row["Sales"]))

    draw_sales_histogram(sales_values)

    values = np.array(sales_values)
    average_value = values.mean()
    above_average = values[values > average_value]

    print("Форма массива продаж:", values.shape)
    print("Средние продажи:", round(average_value, 2))
    print("Максимальные продажи:", round(values.max(), 2))
    print("Значений выше среднего:", len(above_average))

    table_rows = []

    for row in rows:
        table_rows.append([
            float(row["Sales"]),
            float(row["Profit"])
        ])

    table = np.array(table_rows)

    print("Форма таблицы Sales и Profit:", table.shape)
    print("Первые три строки таблицы:")
    print(table[:3, :2])

    total_sales = calculate_sum(rows, "Sales")
    total_profit = calculate_sum(rows, "Profit")
    profit_margin = calculate_profit_margin(total_profit, total_sales)
    average_sales = calculate_average(rows, "Sales")

    category_sales = calculate_by_category(rows, "Sales")
    draw_category_chart(category_sales)
    category_profit = calculate_by_category(rows, "Profit")

    best_sales_category = find_best_category(category_sales)
    best_profit_category = find_best_category(category_profit)

    print("Общие продажи, долл.:", round(total_sales, 2))
    print("Общая прибыль, долл.:", round(total_profit, 2))
    print("Средние продажи на одну строку CSV, долл.:", round(average_sales, 2))
    print("Доля прибыли в продажах, %:", round(profit_margin, 2))

    print("Продажи и прибыль по категориям:")
    for category in category_sales:
        print(
            category,
            "Продажи:", round(category_sales[category], 2),
            "Прибыль:", round(category_profit[category], 2)
        )

    print("Категория с наибольшими продажами:", best_sales_category)
    print("Категория с наибольшей прибылью:", best_profit_category)
    month_sales = calculate_by_month(rows, "Sales")
    month_profit = calculate_by_month(rows, "Profit")
    months = sorted(month_sales)

    draw_monthly_chart(months, month_sales)

    print("Продажи и прибыль по месяцам:")
    for month in months:
        print(
            month,
            "Продажи:", round(month_sales[month], 2),
            "Прибыль:", round(month_profit[month], 2)
        )

    region_sales = calculate_by_region(rows, "Sales")
    region_profit = calculate_by_region(rows, "Profit")

    print("Сравнение West и Central:")
    print(
        "West — продажи:", round(region_sales["West"], 2),
        "прибыль:", round(region_profit["West"], 2)
    )
    print(
        "Central — продажи:", round(region_sales["Central"], 2),
        "прибыль:", round(region_profit["Central"], 2)
    )

    with open("results/answers.txt", "w", encoding="utf-8") as file:
        file.write("Строк в файле: " + str(len(rows)) + "\n")
        file.write("Общие продажи, долл.: " + str(round(total_sales, 2)) + "\n")
        file.write("Общая прибыль, долл.: " + str(round(total_profit, 2)) + "\n")
        file.write("Средние продажи на строку CSV, долл.: " + str(round(average_sales, 2)) + "\n")
        file.write("Доля прибыли в продажах, %: " + str(round(profit_margin, 2)) + "\n")
        file.write("Лидер по продажам: " + best_sales_category + "\n")
        file.write("Лидер по прибыли: " + best_profit_category + "\n")

        file.write("\nПродажи и прибыль по категориям:\n")
        for category in category_sales:
            file.write(
                category
                + ": продажи " + str(round(category_sales[category], 2))
                + ", прибыль " + str(round(category_profit[category], 2))
                + "\n"
            )

        file.write("\nПродажи и прибыль по месяцам:\n")
        for month in months:
            file.write(
                month
                + ": продажи " + str(round(month_sales[month], 2))
                + ", прибыль " + str(round(month_profit[month], 2))
                + "\n"
            )

        file.write("\nСравнение West и Central:\n")
        file.write(
            "West: продажи " + str(round(region_sales["West"], 2))
            + ", прибыль " + str(round(region_profit["West"], 2)) + "\n"
        )
        file.write(
            "Central: продажи " + str(round(region_sales["Central"], 2))
            + ", прибыль " + str(round(region_profit["Central"], 2)) + "\n"
        )
    
       
if __name__ == "__main__":
    main()