# practice project from page 77
import sys

def collatz(number):
    num = (number % 2 == 0)
    if num:
        print(number // 2)
        newNumber = (number // 2)
        if newNumber == 1:
            sys.exit()
    else:
        print(3 * number + 1)
        newNumber = (3 * number + 1)

    return collatz(newNumber)


print('Enter a number: ', sep='')

try:
    number = int(input())
except ValueError:
    print('Please enter an integer.')
    sys.exit(1)

collatz(number)