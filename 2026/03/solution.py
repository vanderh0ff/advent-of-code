# simple algo, check if currnet square is tree, walk diff from current pos to end, stopping at frist end, check if all corners are tree, add to count, skip as soon as possible


def count_squares(forrest):
    bound = len(forrest) 
    square_count = 0
    for row in range(bound - 1):
        for col in range(bound - 1):
            if row > bound or col > bound or forrest[row][col] == '.':
                continue
            max_size = bound - max(row,col)
            for i in range(1,max_size):
                if forrest[row][col] == '#' and \
                   forrest[row+i][col]  == '#' and \
                   forrest[row][col+i] == '#'  and \
                   forrest[row+i][col+i] == '#' :
                       square_count += 1
    return square_count

            
                



with open('input') as test_file:
    test_case = []
    for line in test_file.readlines():
        test_case.append(line.strip())
    print(count_squares(test_case))
    


