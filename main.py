import os
import sys
from math import gcd, isqrt

SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53,
         59, 61, 67, 71, 73, 79, 83, 89, 97)
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)  # exact < 2**64


def is_prime(n):
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if not a:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard(n):
    attempt = 0
    while True:
        attempt += 1
        y = 2 + (n + attempt * 97) % 1009
        c = attempt
        g = r = q = 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(64, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += 64
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g


def fermat(n):
    a = isqrt(n) + 1
    b2 = a * a - n
    for _ in range(1024):
        b = isqrt(b2)
        if b * b == b2:
            return a - b if a - b > 1 else None
        a += 1
        b2 += 2 * a - 1
    return None


def sigma(x):
    counts = {}
    n = x
    for p in SMALL:
        if p * p > n:
            # Any composite remainder would have a prime factor below p,
            # and those have all been stripped: n itself is prime.
            if n > 1:
                counts[n] = counts.get(n, 0) + 1
                n = 1
            break
        while n % p == 0:
            n //= p
            counts[p] = counts.get(p, 0) + 1
        if n == 1:
            break
    stack = [n] if n > 1 else []
    while stack:
        v = stack.pop()
        if v == 1:
            continue
        if is_prime(v):
            counts[v] = counts.get(v, 0) + 1
            continue
        r = isqrt(v)
        if r * r == v:
            stack += [r, r]
            continue
        d = fermat(v) if v > 1 << 40 else None
        if d is None:
            d = pollard(v)
        stack += [d, v // d]
    total = 1
    for p, e in counts.items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        with open(os.path.join("/input", names[0]), "rb") as fh:
            data = fh.read()
    else:
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    if not nums:
        return
    cache = {}
    out = []
    for x in nums[1:1 + nums[0]]:
        if x not in cache:
            cache[x] = sigma(x)
        out.append(str(cache[x]))
    text = "\n".join(out) + "\n"
    if names:
        stem = names[0][:-3] if names[0].endswith(".in") else names[0]
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", stem + ".out"), "w") as fh:
            fh.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
