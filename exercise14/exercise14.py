MENU = {'Milk': 10, 'Ham_and_cheese': 9, 'egg': 12}

price = 0
def restaurant(menu):
    while True:
        ask = input('What would you like to order? ').strip()
        if ask == "":
            print('You did not order anything.')
            break
        if ask in menu:
            print(f'Your order of {ask} is ${menu[ask]}')
            global price
            price += menu[ask]
            print(f'Your total is ${price}')
        
        

print(f'Your total is ${price}')

restaurant(MENU)

