import sys
name = ''

# false
while not name:
    print('Enter your name:')
    name = input()

print('How many guests will you have?')

try:
    numOfGuests = int(input())
except ValueError:
    print('Please enter an integer.')
    sys.exit(1)

# true
if numOfGuests:
    print('Be sure to have enough room for all your guests.')

print('done')
