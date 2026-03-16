# Character picture grid practice project page 103

grid = [['.', '.', '.', '.', '.', '.'],
        ['.', '0', '0', '.', '.', '.'],
        ['0', '0', '0', '0', '.', '.'],
        ['0', '0', '0', '0', '0', '.'],
        ['.', '0', '0', '0', '0', '0'],
        ['0', '0', '0', '0', '0', '.'],
        ['0', '0', '0', '0', '.', '.'],
        ['.', '0', '0', '.', '.', '.'],
        ['.', '.', '.', '.', '.', '.']]

x = 0 # across
y = 0 # down

# grid size x = 0,5 (6)
# grid size y = 0,8 (9)


# print(grid[x][y]) # prints the contents of grid at 0,0
# print(y)          # prints the value of variable y
#
# print(grid[0:4])  # prints the contents of the first 4 rows
# # print(grid[0][5]) # prints the contents of grid at 0,5
# print()
# print(len(grid))  # number of items in outer list
# print(len(grid[0][:])) # number of items in row 0

print()

for y in range(len(grid[0][:])):
    for x in range(len(grid)):
        # print('grid[{0}][{1}]'.format(x, y), end='')
        print(grid[x][y], end='')
    print()
