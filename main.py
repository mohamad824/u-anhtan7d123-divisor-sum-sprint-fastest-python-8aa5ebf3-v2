"""Divisor-sum sprint: cached sigma via Pollard rho factorisation."""
import os
import random
from math import gcd

BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def prime(n):
    if n < 2:
        return False
    for p in BASES:
        if n % p == 0:
            return n == p
    d = n - 1
    shifts = 0
    while not d & 1:
        d >>= 1
        shifts += 1
    for a in BASES:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(shifts - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def split(n):
    if not n & 1:
        return 2
    rng = random.Random(0xC0FFEE ^ n)
    while True:
        tortoise = rng.randrange(2, n)
        hare = tortoise
        step = rng.randrange(1, n)
        d = 1
        while d == 1:
            tortoise = (tortoise * tortoise + step) % n
            hare = (hare * hare + step) % n
            hare = (hare * hare + step) % n
            d = gcd(abs(tortoise - hare), n)
        if d < n:
            return d


def collect(n, counts):
    if n == 1:
        return
    if prime(n):
        counts[n] = counts.get(n, 0) + 1
        return
    d = split(n)
    collect(d, counts)
    collect(n // d, counts)


def sigma(x):
    counts = {}
    rest = x
    for p in BASES:
        while rest % p == 0:
            counts[p] = counts.get(p, 0) + 1
            rest //= p
    if rest > 1:
        collect(rest, counts)
    result = 1
    for p, e in counts.items():
        series, power = 1, 1
        for _ in range(e):
            power *= p
            series += power
        result *= series
    return result


def main():
    name = os.listdir("/input")[0]
    values = list(map(int, open(os.path.join("/input", name), "rb").read().split()))
    memo = {}
    answer = []
    for x in values[1:values[0] + 1]:
        if x not in memo:
            memo[x] = sigma(x)
        answer.append(str(memo[x]))
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", name.rsplit(".", 1)[0] + ".out")
    with open(target, "w") as fh:
        fh.write("\n".join(answer) + "\n")


if __name__ == "__main__":
    main()
