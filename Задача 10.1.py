def power(base, exponent):
    if exponent == 0:
        return 1
    if exponent < 0:
        return 1 / power(base, -exponent)
    half = power(base, exponent // 2)
    if exponent % 2 == 0:
        return half * half
    return half * half * base


assert power(2, 10) == 1024
assert power(3, 0) == 1
assert power(5, 1) == 5
assert power(2, -3) == 0.125
assert power(-2, 3) == -8
assert power(7, 13) == 7 ** 13

base = float(input("Введіть основу: "))
exponent = int(input("Введіть ціле значення степеня: "))

if base == 0 and exponent < 0:
    print("Помилка: ділення на нуль, 0 не можна підносити до від'ємного степеня")
else:
    print(f"{base:g} ^ {exponent} = {power(base, exponent):g}")