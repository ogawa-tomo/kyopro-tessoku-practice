def gcd(*args: int):
    def gcd_(a: int, b: int):
        if b == 0:
            return a
        return gcd_(b, a % b)

    g = 0
    for a in args:
        g = gcd_(g, a)

    return g


def lcm(a: int, b: int):
    return a * int(b / gcd(a, b))


A, B = map(int, input().split())


print(lcm(A, B))
