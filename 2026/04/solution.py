# valid barcode chars
# 'roygbv?'

tests = ["o??v???y","??bg?v??"]
answers = [5,4]

def get_min_instructions(barcode):
    n = len(barcode)
    # Build one bitmask per color present in the barcode
    masks = {}
    known = 0
    for ch in 'roygbv':
        if ch in barcode:
            m = int(''.join('1' if c == ch else '0' for c in barcode), 2)
            masks[ch] = m
            known |= m

    # Pair each color's mask with the mask of all *other* known colors
    pairs = [(m, known ^ m) for m in masks.values()]
    if len(pairs) <= 1:
        return 1

    # Cache whether distance d occurs between two different known colors
    forbidden = [None] * n

    def has_conflict(d):
        res = forbidden[d]
        if res is None:
            res = any((m >> d) & other for m, other in pairs)
            forbidden[d] = res
        return res

    for k in range(1, n + 1):
        if not any(has_conflict(d) for d in range(k, n, k)):
            return k
    return n


for barcode, expected in zip(tests, answers):
    result = get_min_instructions(barcode)
    assert result == expected, f"{barcode}: expected {expected}, got {result}"
    print(f"{barcode} -> {result} (ok)")

answer = 0

with open('input') as barcodes:
    barcode = "".join(map(str.strip, barcodes.readlines()))
    print(get_min_instructions(barcode))

