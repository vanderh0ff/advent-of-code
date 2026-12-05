import re


def parse(file_location):
    with open(file_location) as f:
        buttons= f.read()
        functions = buttons_to_functions(buttons)
        value = calculate_numbers(functions, depth = 3)
        other_value = calculate_numbers_compiling(functions)
        print(value)
        print(other_value)

def calculate_numbers(functions, depth = 3):
    # have a graph, walk graph over possible numbers by branching for each button press
    all_nums = set("0")
    prev_nums = set("0")
    # add all results to a set
    for i in range(depth):
        curr_nums = set()
        for value in prev_nums:
            for button in functions:
                curr_nums.add(button(value))
        print(curr_nums)
        all_nums = all_nums | curr_nums
        prev_nums = curr_nums
    total = 0
    for n in all_nums:
        total += int(n)
    return total


def calculate_numbers_compiling(functions, length = 4):
    # have a graph, walk graph over possible numbers by branching for each button press
    all_nums = set("0")
    prev_nums = set("0")
    has_diff = True
    # add all results to a set
    while has_diff:
        curr_nums = set()
        for value in prev_nums:
            for button in functions:
                new_num = button(value)
                if len(new_num) <= 4:
                    curr_nums.add(new_num)
        print(f'all nums {len(all_nums)} curr_nums{len(curr_nums)} diff {curr_nums - all_nums}')
        has_diff = len(curr_nums - all_nums) > 0
        all_nums = all_nums | curr_nums
        prev_nums = curr_nums
    total = 0
    for n in all_nums:
        total += int(n)
    return total

def buttons_to_functions(buttons):
    button_match = re.compile("\[(.+?)\]")
    functions = []
    for button in button_match.findall(buttons):
        print(button)
        # if len 1 then raw char
        if len(button) == 1:
            functions.append(lambda x, b=button: x + b if x != "0" else b)
        # if len 2 then math / or *
        if len(button) == 2:
            if button[0] == '*':
                functions.append(lambda x, b=button: str(int(x) * int(b[1])))
            else:
                functions.append(lambda x, b=button: str(int(x) // int(b[1])))
        # if len 3 then oct
        if len(button) == 3:
            functions.append(lambda x: format(int(x), 'o'))
        # if len 4 then bksp or conversion
        if len(button) == 4:
            if button == 'bksp':
                functions.append(lambda x: x[:-1] if len(x) > 1 else "0")
            else:
                a = button[0]
                b = button[3]
                functions.append(lambda x, a=a, b=b: x.replace(a,b))
    return functions

    
def test_parse():
    with open('test') as f:
        buttons, answer, _ = f.read().split('\n')
        functions = buttons_to_functions(buttons)
        value = calculate_numbers_compiling(functions)
        print(answer, value)


#test_parse()
print(parse('input'))
