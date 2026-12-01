class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab, ac, bc, abc = lcm(a, b), lcm(a, c), lcm(b, c), lcm(a, b, c)
        def count(x) -> int:  # ugly numbers up to x
            return x // a + x // b + x // c - x // ab - x // bc - x // ac + x // abc
        return bisect_left(range(n * min(a, b, c)), n, key=count)