import os

pd = [
    [1001, 'pen', 100, 10],
    [1002, 'book', 200, 20],
    [1003, 'glass', 50, 25],
    [1004, 'eraser', 200, 10],
]


def show_all():
    print('ProID       ProName  Qty   Price/unit')
    for item in pd:
        print(f'{item[0]:<12}{item[1]:<9}{item[2]:<6}{item[3]}')


def select():
    try:
        prod_id = int(input('Enter product id: '))
    except ValueError:
        print('Please enter a valid number.')
        return

    for item in pd:
        if item[0] == prod_id:
            print('ProID      :', item[0])
            print('ProName    :', item[1])
            print('Qty        :', item[2])
            print('Price/unit :', item[3])
            return item

    print('Product not found')
    return None


def add_product():
    try:
        prod_id = int(input('Enter new product id: '))
        for item in pd:
            if item[0] == prod_id:
                print('Product ID already exists.')
                return
        name = input('Enter product name: ').strip()
        qty = int(input('Enter quantity: '))
        price = float(input('Enter price/unit: '))
        pd.append([prod_id, name, qty, price])
        print('Product added successfully.')
    except ValueError:
        print('Invalid input. Please enter numbers for ID, Qty, and Price.')


def menu():
    print('1) Display all product')
    print('2) Search Product by ID')
    print('3) Add product')
    print('4) Exit')
    return input('Select operation by press 1-4: ').strip()


choice = ''
while choice != '4':
    os.system('cls' if os.name == 'nt' else 'clear')
    choice = menu()

    if choice == '1':
        os.system('cls' if os.name == 'nt' else 'clear')
        show_all()
        input('\nPress Enter to continue...')
    elif choice == '2':
        os.system('cls' if os.name == 'nt' else 'clear')
        select()
        input('\nPress Enter to continue...')
    elif choice == '3':
        os.system('cls' if os.name == 'nt' else 'clear')
        add_product()
        input('\nPress Enter to continue...')
    elif choice == '4':
        print('Exiting program...')
    else:
        input('Invalid choice. Press Enter to try again...')