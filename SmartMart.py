
product_codes = []
product_names = []
prices = []
quantities = []
reorder_levels = []

products = ["Milk", "Rice", "Juice", "Bread"]
stocks = [25, 10, 5, 30]
standard_reorder_levels = [10, 15, 8, 12]


def display_standard_products():
    print("\n=== Standard Product List ===")
    print(f"{'Product':<15}{'Stock':>10}")
    print("-" * 25)

    for i in range(len(products)):
        print(f"{products[i]:<15}{stocks[i]:>10}")


def search_standard_product(name):
    if name in products:
        return products.index(name)
    else:
        return -1


def update_standard_stock(name, quantity):
    index = search_standard_product(name)

    if index != -1:
        stocks[index] += quantity
        print("Stock updated successfully.")
    else:
        print("Product not found.")


def inventory_statistics():
    print("\n=== Inventory Statistics ===")
    print("Minimum Stock:", min(stocks))
    print("Maximum Stock:", max(stocks))
    print("Average Stock:", sum(stocks) / len(stocks))


def reorder_recommendations():
    print("\n=== Reorder Recommendations ===")

    for i in range(len(products)):
        if stocks[i] <= standard_reorder_levels[i]:
            print(products[i], "needs reorder.")


while True:
    print("\n=== SmartMart UAE Main Menu ===")
    print("1. Add Product")
    print("2. Display Inventory")
    print("3. Update Stock")
    print("4. Calculate Discount")
    print("5. Evaluate Branch Performance")
    print("6. Daily Sales Summary")
    print("7. Weekly Inventory Report")
    print("8. Function and Array Report")
    print("9. Two-Dimensional Sales Report")
    print("10. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        code = input("Enter product code: ")
        name = input("Enter product name: ")
        price = float(input("Enter product price: "))
        quantity = int(input("Enter stock quantity: "))
        reorder = int(input("Enter reorder level: "))

        if price < 0 or quantity < 0 or reorder < 0:
            print("Invalid input. Values cannot be negative.")
        else:
            product_codes.append(code)
            product_names.append(name)
            prices.append(price)
            quantities.append(quantity)
            reorder_levels.append(reorder)
            print("Product added successfully.")

    elif choice == "2":
        print("\n=== Inventory Report ===")

        if len(product_codes) == 0:
            print("No products available.")
        else:
            print(
                f"{'Code':<10}"
                f"{'Name':<20}"
                f"{'Price (AED)':>15}"
                f"{'Qty':>8}"
                f"{'Stock Value':>18}"
                f"{'Status':>20}"
            )

            print("-" * 91)

            for i in range(len(product_codes)):
                stock_value = prices[i] * quantities[i]

                if quantities[i] <= reorder_levels[i]:
                    status = "Reorder Needed"
                else:
                    status = "Available"

                print(
                    f"{product_codes[i]:<10}"
                    f"{product_names[i]:<20}"
                    f"{prices[i]:>15.2f}"
                    f"{quantities[i]:>8}"
                    f"{stock_value:>18.2f}"
                    f"{status:>20}"
                )

    elif choice == "3":
        search_code = input("Enter product code to update: ")

        if search_code in product_codes:
            index = product_codes.index(search_code)

            print("1. Add Stock")
            print("2. Sell Stock")

            update_choice = input("Choose update type: ")
            amount = int(input("Enter quantity: "))

            if amount < 0:
                print("Invalid quantity.")

            elif update_choice == "1":
                quantities[index] += amount
                print("Stock added successfully.")

            elif update_choice == "2":
                if amount <= quantities[index]:
                    quantities[index] -= amount
                    print("Sale completed successfully.")
                else:
                    print("Not enough stock.")

            else:
                print("Invalid update choice.")
        else:
            print("Product not found.")

    elif choice == "4":
        purchase_amount = float(input("Enter purchase amount: "))
        member = input("Is the customer a member? yes/no: ").lower()
        promo = input("Is there a promotion? yes/no: ").lower()

        discount = 0

        if purchase_amount >= 500:
            if member == "yes" and promo == "yes":
                discount = 20
            elif member == "yes":
                discount = 15
            elif promo == "yes":
                discount = 10
            else:
                discount = 5
        else:
            if member == "yes":
                discount = 5
            else:
                discount = 0

        discount_amount = purchase_amount * discount / 100
        final_amount = purchase_amount - discount_amount

        print("Discount Percentage:", discount, "%")
        print(f"Discount Amount: {discount_amount:.2f} AED")
        print(f"Final Amount: {final_amount:.2f} AED")

    elif choice == "5":
        sales = float(input("Enter monthly sales: "))
        customer_rating = float(input("Enter customer rating out of 5: "))
        delivery_accuracy = float(
            input("Enter delivery accuracy percentage: ")
        )

        if sales >= 100000 and customer_rating >= 4.5 and delivery_accuracy >= 95:
            performance = "Excellent"

        elif sales >= 70000 and customer_rating >= 4.0 and delivery_accuracy >= 85:
            performance = "Good"

        elif sales >= 40000 and customer_rating >= 3.0 and delivery_accuracy >= 70:
            performance = "Average"

        else:
            performance = "Needs Improvement"

        print("Branch Performance:", performance)

    elif choice == "6":
        total_sales = 0
        order_count = 0
        highest_sale = 0

        while True:
            sale = float(input("Enter daily sale amount, or 0 to stop: "))

            if sale == 0:
                break

            if sale < 0:
                print("Invalid sale amount.")
                continue

            total_sales += sale
            order_count += 1

            if sale > highest_sale:
                highest_sale = sale

        if order_count > 0:
            average_sale = total_sales / order_count
        else:
            average_sale = 0

        print(f"Total Sales: {total_sales:.2f} AED")
        print("Total Orders:", order_count)
        print(f"Average Sale: {average_sale:.2f} AED")
        print(f"Highest Sale: {highest_sale:.2f} AED")

    elif choice == "7":
        transactions = [20, -5, 15, -30, 10, -8, 25]

        total_added = 0
        total_sold = 0
        unusual_count = 0

        for transaction in transactions:
            if transaction > 0:
                total_added += transaction
            else:
                total_sold += abs(transaction)

            if abs(transaction) >= 25:
                unusual_count += 1
                print("Unusual transaction found:", transaction)

        print("Total Stock Added:", total_added)
        print("Total Stock Sold:", total_sold)
        print("Net Stock Change:", total_added - total_sold)
        print("Unusual Transactions:", unusual_count)

    elif choice == "8":
        display_standard_products()
        inventory_statistics()
        reorder_recommendations()

    elif choice == "9":
        sales_data = [
            [12000, 15000, 14000],
            [10000, 13000, 12500],
            [16000, 17000, 18000]
        ]

        branches = ["Abu Dhabi", "Dubai", "Sharjah"]
        months = ["January", "February", "March"]

        print("\n=== Two-Dimensional Sales Report ===")

        for i in range(len(sales_data)):
            print(
                branches[i],
                "Total Sales:",
                sum(sales_data[i]),
                "AED"
            )

        for j in range(len(months)):
            column_total = 0

            for i in range(len(branches)):
                column_total += sales_data[i][j]

            print(months[j], "Total Sales:", column_total, "AED")

        highest = sales_data[0][0]

        for i in range(len(sales_data)):
            for j in range(len(sales_data[i])):
                if sales_data[i][j] > highest:
                    highest = sales_data[i][j]

        print("Highest Sales Value:", highest, "AED")

    elif choice == "10":
        print("Thank you for using SmartMart UAE system.")
        break

    else:
        print("Invalid choice. Please try again.")
