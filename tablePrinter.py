#! python3

tableData = [['apples', 'oranges', 'cherries', 'banana', 'peach'],
             ['Alice', 'Bob', 'Carol', 'David', 'Nigel'],
             ['dogs', 'cats', 'moose', 'goose', 'rabbit']]


# print(len(tableData))
# print(len(tableData[0][:]))

def longestString(grid):
    gridx = (len(grid))
    str_length = []
    for x in range(gridx):
        str_length.append(max(tableData[x][:], key=len))
        # print(str_length)
    longest = max(str_length, key=len)
    # print(longest)
    return longest


def printTable(grid):
    longest = len(longestString(grid))
    # print(longest)
    row = 0
    col = 0
    grid_size = (len(grid) * len(grid[0][:]))
    # print(f'grid_size = {grid_size}')
    for x in range(grid_size):
        print(grid[row][col].rjust(longest, ' '), end='')
        # print(f' ({row}, {col}) ', end='')
        row += 1
        if row == len(grid):
            print('\n')
            row = 0
            col += 1


printTable(tableData)
