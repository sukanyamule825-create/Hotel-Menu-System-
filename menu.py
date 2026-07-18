print('--------menu--------')
print('1.poha')
print('2.upma')
print('3.paratha')
print('4.jalebi')

z = 'y'
products = []
total = []

while True:

    if z == 'n':
        break

    order = int(input('enter the serial no.:'))

    if order == 1:
        products.append('poha')
        total.append(30)

    elif order == 2:
        products.append('upma')
        total.append(25)

    elif order == 3:
        products.append('paratha')
        total.append(50)

    elif order == 4:
        products.append('jalebi')
        total.append(80)

    else:
        print("order does not exist")

    z = input('do you want to continue order [y/n]:')

print('order items:', products)
print('total price:', sum(total))