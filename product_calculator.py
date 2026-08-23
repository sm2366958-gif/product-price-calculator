import time
products = []

while True:
    try:
        how_many_P = int(input("How many products do you have? "))
        break
    except ValueError:
        print("Please answer with a number.")
for X in range(int(how_many_P)):
    product = input("Enter your name products.. ") 
    price = input(f"Enter the {product} price.. \n Enter your mony in dollors without dolor sign..  ")
    weight = input(f"Enter the {product} weight \n Enter your wight in kilograms without KG.. ")
    Tax_info = input(f"please ENTER your {product} Tax.. \n Enter your Tax without prcent sign.. ")
    yorn = input("do you have discount for your product yes or no ").lower()
    while yorn not in ["yes", "no"]:
        print("Please enter yes or no.")
        yorn = input("Do you have a discount? yes or no: ").lower()
    if yorn == "yes":
            discount = input(f"Enter the discount for your {product} without prcent sign.. ")
            print("this product saved successfuly \n waiting for next product...")
            for i in range(2):
                time.sleep(1)
                x = "..."
                print(x)
                time.sleep(1)
                x += "..."
                print(x)
                print("You are moving to the next stage.\n\n")
            products.append({
                "name": product,
                "price": float(price),
                "weight": float(weight),
                "tax": float(Tax_info),
                "discount": int(discount)
            })
    elif yorn == "no":
            print("ok this product saved without discount successfuly \n waiting for next product...")
            for i in range(2):
                time.sleep(1)
                x = "..."
                print(x)
                time.sleep(2)
                x += "..."
                print(x)
                print("You are moving to the next stage.\n\n")
            products.append({
                "name": product,
                "price": float(price),
                "weight": float(weight),
                "tax": float(Tax_info),
                "discount": 0
            })
for prod in range(int(how_many_P)):           
    name_prod = products[prod]["name"]
    price = products[prod]["price"]
    taxx = products[prod]["tax"]
    weight = products[prod]["weight"]
    discount = products[prod]["discount"]
    price_dis = price * (1 - discount / 100)
    price_tax = price_dis * (taxx / 100)
    plus_T_D = price_dis + price_tax
    op = plus_T_D + (weight * 5)
    orginal_price = f"{op:.2f}"
    print(f"""Product: {name_prod}\nPrice: ${price}\nTax: {taxx}%\nDiscount: {discount}%\nWeight: {weight}Kg\nYou should pay: ${orginal_price}\n\n""")
    
