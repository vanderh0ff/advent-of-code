import re


BUTTON_RE = re.compile(r"\[(.+?)\]")


def buttons_to_functions(buttons_text):
    functions = []
    for button in BUTTON_RE.findall(buttons_text):
        if button.isdigit():
            d = int(button)
            functions.append(lambda x, d=d: x * 10 + d)
        elif button.startswith('*'):
            k = int(button[1:])
            functions.append(lambda x, k=k: x * k)
        elif button.startswith('/'):
            k = int(button[1:])
            functions.append(lambda x, k=k: x // k)
        elif button == 'oct':
            functions.append(lambda x: int(format(x, 'o')))
        elif button == 'bksp':
            functions.append(lambda x: x // 10)
        elif '->' in button:
            a, b = button.split('->')
            functions.append(lambda x, a=a, b=b: int(str(x).replace(a, b)))
        else:
            raise ValueError(f"Unknown button: {button}")
    return functions


def sum_reachable(functions, *, max_depth=None, max_digits=None):
    limit = 10 ** max_digits if max_digits is not None else None
    visited = {0}
    frontier = {0}
    depth = 0

    while frontier and (max_depth is None or depth < max_depth):
        next_frontier = set()
        for value in frontier:
            for fn in functions:
                nxt = fn(value)
                if (limit is None or nxt < limit) and nxt not in visited:
                    visited.add(nxt)
                    next_frontier.add(nxt)
        frontier = next_frontier
        depth += 1

    return sum(visited)


def test_parse():
    with open('test') as f:
        buttons, expected, *_ = f.read().splitlines()
    functions = buttons_to_functions(buttons)
    result = sum_reachable(functions, max_depth=3)
    assert result == int(expected), f"expected {expected}, got {result}"
    print(f"test -> {result} (ok)")


def main():
    test_parse()
    with open('input') as f:
        functions = buttons_to_functions(f.read())
    part1 = sum_reachable(functions, max_depth=3)
    part2 = sum_reachable(functions, max_digits=4)
    print(f"part 1: {part1}")
    print(f"part 2: {part2}")


if __name__ == '__main__':
    main()
