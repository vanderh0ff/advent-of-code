from collections import Counter
# field is "roygbv" repeating
# always start on r
# calc each offset from each start do nested lookup have o(n) complition 

roygbv = "roygbv"
lookups = { 'r':0,
            'o':1,
            'y':2,
            'g':3,
            'b':4,
            'v':5,
           }
            
offsets = [
        [6,1,2,3,4,5],
        [5,6,1,2,3,4],
        [4,5,6,1,2,3],
        [3,4,5,6,1,2],
        [2,3,4,5,6,1],
        [1,2,3,4,5,6]
]
curr_char = 'r'
dist = 0

max_dist = 0

with open('input') as i:
    robot_program = i.read().strip()

    for c in robot_program:
        dist += offsets[lookups[curr_char]][lookups[c]]
        curr_char = c
    print(dist)

    counts = Counter(robot_program)
    curr_char = 'r'
    while counts:
        for i in range(6,0,-1):
            far_letter = offsets[lookups[curr_char]].index(i)
            if roygbv[far_letter] in counts:
                max_dist += i + ((counts[roygbv[far_letter]] - 1) * 6)
                curr_char = roygbv[far_letter] 
                del counts[roygbv[far_letter]]
                break
    print(max_dist)

