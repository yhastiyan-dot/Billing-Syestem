
invoice = input('Enter invoice number: ')
name = input('Enter Name: ')
phone = input('Enter Phone number: ')
date = input('Enter date: ')

sno = 0
grandtotal = 0
rows = ''
order = ''

while True:
    order = input('Your Order is Complete? Type Done: ')

    if order.lower() == 'done':
        break

    price = int(input('Enter Price: '))
    quantity = int(input('Enter Quantity: '))
    total = price * quantity

    sno = sno + 1
    rows = rows + f'{sno} | {order} | {quantity} | {total}\n'

    grandtotal = grandtotal + total

print('Invoice Number:', invoice)
print('Name:', name)
print('Phone Number:', phone)
print('Date:', date)

print('SNO | ORDER NAME | QUANTITY | TOTAL')
print(rows)

print('Grand Total:', grandtotal)
