"""Verify the base-13 counterexample with exact arithmetic (Python 3)."""
from pathlib import Path
import json

DIGITS = '0123456789ABC'
BASE = 13


def require(condition, message):
    if not condition:
        raise ValueError(message)


def encode(n, width):
    result = ''
    while n:
        n, digit = divmod(n, BASE)
        result = DIGITS[digit] + result
    return result.zfill(width)


def step(s):
    asc = ''.join(sorted(s))
    desc = asc[::-1]
    return encode(int(desc, BASE) - int(asc, BASE), len(s))


def verify():
    data = json.loads(Path(__file__).with_name('cycle.json').read_text(encoding='utf-8'))
    cycle = data['cycle']
    require(data['base'] == BASE and BASE % 4 == 1, 'Unexpected base')
    require(data['digit_count'] == 29 and len(cycle) == len(set(cycle)) == 3, 'Unexpected cycle size')
    require(all(len(s) == 29 and s[0] != '0' and set(s) == set(DIGITS) for s in cycle), 'Invalid digit strings')
    for i, s in enumerate(cycle):
        expected = cycle[(i + 1) % len(cycle)]
        require(step(s) == expected, f'Incorrect transition {i+1}')
        counts = [s.count(d) for d in DIGITS]
        require(all(c > 0 for c in counts) and counts[-1] > counts[0], 'Not regular')
        require(counts == data['digit_counts'][i], 'Digit counts disagree with data')
        low, high = data['cutoffs']
        require(0 <= low < high < BASE, 'Invalid cutoffs')
        left, right = sum(counts[:low+1]), sum(counts[high:])
        require(left == right == 10, 'No violation at stated cutoffs')
        print(f'N{i+1}: {s} -> {expected}')
        print(f'  regular; counts: {counts}; cutoff totals: {left} = {right}')
    require(any(s.count('4') == 1 and s.count('8') == 1 for s in cycle), 'Expected singleton digits')
    print('PASS: exact period 3, all members regular, all violate inequality (15).')


if __name__ == '__main__':
    verify()
