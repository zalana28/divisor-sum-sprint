import os
from math import gcd, isqrt

SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
         53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
PRIMORIAL = 1
for _p in SMALL:
    PRIMORIAL *= _p
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 2:
        return False
    for p in SMALL:
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    y = 2
    c = 1
    while True:
        m = 128
        g = 1
        r = 1
        q = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = m if m < r - k else r - k
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1
        y = 2 + c


def factor(n, out):
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    r = isqrt(n)
    if r * r == n:
        factor(r, out)
        factor(r, out)
        return
    d = rho(n)
    factor(d, out)
    factor(n // d, out)


def sigma(x):
    n = x
    result = 1
    g = gcd(n, PRIMORIAL)
    if g > 1:
        for p in SMALL:
            if n % p == 0:
                term = 1
                power = 1
                while n % p == 0:
                    n //= p
                    power *= p
                    term += power
                result *= term
                if n == 1:
                    return result
    if n == 1:
        return result
    if is_prime(n):
        return result * (n + 1)
    facs = []
    factor(n, facs)
    facs.sort()
    i = 0
    while i < len(facs):
        p = facs[i]
        term = 1
        power = 1
        while i < len(facs) and facs[i] == p:
            power *= p
            term += power
            i += 1
        result *= term
    return result


def main():
    names = []
    try:
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as fh:
            data = fh.read()
    else:
        import sys
        data = sys.stdin.buffer.read()
        name = None
    nums = list(map(int, data.split()))
    values = nums[1:1 + nums[0]] if nums else []
    cache = {}
    lines = []
    for v in values:
        ans = cache.get(v)
        if ans is None:
            ans = sigma(v)
            cache[v] = ans
        lines.append(str(ans))
    out = ("\n".join(lines) + "\n").encode() if lines else b""
    if name:
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + name[:-3] + ".out", "wb") as fh:
            fh.write(out)
    else:
        import sys
        sys.stdout.buffer.write(out)


if __name__ == "__main__":
    main()
