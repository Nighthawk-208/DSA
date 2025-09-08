# Inventory list to store product records 
# Each product is represented as a dictionary with keys: 'sku', 'name', and 'quantity'
inventory = [] 

#insert many products
def insert_many_products():
    while True:
        sku = input("Enter SKU (or type 'done' to finish): ")
        if sku.lower() == 'done':
            break
        
        # Check for duplicate SKU
        for item in inventory:
            if item['sku'] == sku:
                print("Product with this SKU already exists!")
                return
        name = input("Enter Product Name: ")
        try:
            quantity = int(input("Enter Quantity: "))
        except ValueError:
            print("Invalid input. Quantity must be a number.")
            return

        product = {'sku': sku, 'name': name, 'quantity': quantity}
        inventory.append(product)
        print("Product inserted successfully.")

#find a product by Sku or Name
def search_product(name):
    for item in inventory:
        if item['sku'] == name or item['name'] == name:
            print(f"Product found: SKU: {item['sku']}, Name: {item['name']}, Quantity: {item['quantity']}")
        else:
            print("Product not found.")

#delete a product by SKU
def delete_product(sku):
    for item in inventory:
        if item['sku']==sku:
            inventory.remove(item)
            print(f"Product {item['name']} removed successfully.")
            return
    print("Product not found.")

#normal sale,insufficient stock and zero stock
def normal_sale(sku, qty):
    for item in inventory:
        if item['sku']==sku:
            if item['quantity'] >= qty:
                item['quantity'] -= qty
                print(f"Sale successful. Remaining stock of {item['name']}: {item['quantity']}")
            elif 0 < item['quantity'] < qty:
                print(f"Insufficient stock. Available quantity of {item['name']}: {item['quantity']}")
            else:
                print(f"Stock of {item['name']} is zero.")
            return
        else:
            print("Product not found.")

#check zero stock
def check_zero_stock():
    zero_stock_items = [item for item in inventory if item['quantity'] == 0]
    if zero_stock_items:
        print("Products with zero stock:")
        for item in zero_stock_items:
            print(f"SKU: {item['sku']}, Name: {item['name']}")
    else:
        print("No products with zero stock.")
     

#display inven 
def display_inventory(): 
    if not inventory: 
        print("Inventory is empty.") 
        return 
 
    print("\nCurrent Inventory:") 
    print(f"{'SKU':<15}{'Product Name':<25}{'Quantity':<10}") 
    print("-" * 50) 
    for item in inventory: 
        print(f"{item['sku']:<15}{item['name']:<25}{item['quantity']:<10}") 
    print() 
 
def main(): 
    while True: 
        print("\nInventory Stock Manager") 
        print("1. Insert New Product") 
        print("2. Display Inventory") 
        print("3. Search Product by Name")
        print("4. Delete Product by SKU")
        print("5. Normal Sale")
        print("6. Check Zero Stock")
        print("7. Exit")
 
        choice = input("Enter your choice (1-7): ") 
 
        if choice == '1': 
            insert_many_products()
        elif choice == '2': 
            display_inventory() 
        elif choice == '3': 
            name = input("Enter Product Name or SKU to search: ")
            search_product(name)
            print("Search for product with SKU or Name.")
        elif choice == '4':
            sku = input("Enter SKU to delete: ")
            delete_product(sku)
        elif choice == '5':
            sku = input("Enter SKU for sale: ")
            try:
                qty = int(input("Enter quantity to sell: "))
                normal_sale(sku, qty)
            except ValueError:
                print("Invalid input. Quantity must be a number.")
        elif choice == '6':
            check_zero_stock()
        elif choice == '7':
            print("Exiting the program.")
            break
        else: 
            print("Invalid choice. Please select from 1 to 7.") 
 

main()