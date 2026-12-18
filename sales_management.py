sales = []

while True:
    print('1. Add sales')
    print('2. Sales Report')
    print('3. search sales')
    print('4. High Value Sales')
    print('5. Exit')

    choice = input('Enter your choice:')

    if choice == '1':

        print('Add sales')

        while True:
            name = input('Name: ')

            if name == "":
                print("Enter name agine")
                continue

            if name == 'stop':
                break

            while True:

                price = float(input("Price: "))

                if price > 0:
                    break
                else:
                    print("invalid price!")

            while True:
                item_sales = int(input('item sales: '))

                if item_sales > 0:
                    break
                else:
                    print("Invalid number!")

            total = price * item_sales

            sales_list = [name, price, item_sales, total]
            sales.append(sales_list)

    elif choice == '2':

        print('Sales Report: ')

        for i in sales:
            print(i)

        total_sales_records = len(sales)
        print(f'total sales : {total_sales_records}')

        total_item_sales = 0

        for i in sales:
            a = i[2]
            total_item_sales += a
        print(f'Total item sales : {total_item_sales}')

        total_income = 0
        for i in sales:
            a = i[2] * i[1]
            total_income += a
        print(f'Total income is {total_income}')

        if len(sales) > 0:

            highest_revenue_sale = sales[0]

            for i in sales:

                if i[3] > highest_revenue_sale[3]:
                    highest_revenue_sale = i

            print(f'highest_revenue_sale : {highest_revenue_sale}')

        else:
            print('No sales registered!')

    elif choice == '3':

        print('search sales: ')

        while True:
            find = input('Enter item name: ')

            if find == "":
                print("Enter item name agine")
                continue

            if find == 'stop':
                break

            find_count = 0

            for i in sales:
                if find == i[0]:
                    print(i)
                    find_count += 1

            if find_count == 0:
                print("Item not found!")

    elif choice == '4':
        print('High Value Sales')

        if len(sales) == 0:
            print("No sales registered!")

        else:

            high_value_sales = 0

            limit = float(input('Enter minimum sale amount: '))

            for i in sales:

                if i[3] >= limit:
                    print(i)
                    high_value_sales += 1

            if high_value_sales == 0:
                print("High value not existent")

    elif choice == '5':

        break

    else:
        print('invalid choice!')
