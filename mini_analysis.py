import csv

print("Mini Sales Analysis - Day 03 (CSV Version)")
daily_sales = []

with open("daily_sales.csv", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        daily_sales.append(int(row["sales"]))


def calculate_total_sales(sales_list):
    total = 0
    for sale in sales_list:
        total += sale
    return total

def calculate_average_sales(sales_list):
    total = calculate_total_sales(sales_list)
    average = total / len(sales_list)
    return average

def find_max_min_sales(sales_list):
    max_sale = sales_list[0]
    min_sale = sales_list[0]

    for sale in sales_list:
        if sale > max_sale:
            max_sale = sale
        if sale < min_sale:
            min_sale = sale

    return max_sale, min_sale

def filter_high_sales(sales_list, threshold):
    high_sales = []

    for sale in sales_list:
        if sale > threshold:
            high_sales.append(sale)

    return high_sales

daily_sales = [1200, 3400, 560, 2300, 1800]

total_sales = calculate_total_sales(daily_sales)
average_sales = calculate_average_sales(daily_sales)
max_sale, min_sale = find_max_min_sales(daily_sales)

max_sale, min_sale = find_max_min_sales(daily_sales)

print("Total Sales:", total_sales)
print("Average Sales:", average_sales)
print("Max Sale:", max_sale)
print("Min Sale:", min_sale)

high_sales = filter_high_sales(daily_sales, average_sales)
print("High Sales (Above Average):", high_sales)

threshold = int(input("Enter a sales threshold: "))
filtered_sales = filter_high_sales(daily_sales, threshold)

print("Filtered Sales:", filtered_sales)

if average_sales > 2000:
    print("Sales performance is GOOD")
else:
    print("Sales performance needs IMPROVEMENT")

