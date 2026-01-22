var1 = int(input('Enter first number: '))
var2 = int(input('Enter second number: '))
operator = input('Enter operator: ')
if operator == '+':
    print(var1 + var2)
elif operator == '-':
    print(var1 - var2)
elif operator == '*':
    print(var1 * var2)
elif operator == '/':
    print(var1 / var2)
else:
    print('Invalid operator')