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

def count_rotated(forrest):
    bound = len(forrest) 
    count = 0
    trees = set()
    for row in range(bound):
        for col in range(bound):
            if forrest[row][col] == "#":
                trees.add((row,col))
    for r1,c1 in trees:
        for r2,c2 in trees:
            dr = r2 - r1
            dc = c2 - c1
            if dr >= 0 and dc > 0:
                D = (r1 + dc, c1 - dr)
                C = (r2 + dc, c2 - dr)
                if D in trees and C in trees:
                    count += 1
    return count





            
                



with open('input') as test_file:
    test_case = []
    for line in test_file.readlines():
        test_case.append(line.strip())
    print(count_squares(test_case))
    print(count_rotated(test_case))
    


