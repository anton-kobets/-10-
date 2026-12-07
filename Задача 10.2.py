def generate(current, opened, closed, pairs, result):
    if len(current) == 2 * pairs:
        result.append(current)
        return
    if opened < pairs:
        generate(current + "(", opened + 1, closed, pairs, result)
    if closed < opened:
        generate(current + ")", opened, closed + 1, pairs, result)


def balanced_parentheses(pairs):
    result = []
    generate("", 0, 0, pairs, result)
    return result


assert balanced_parentheses(0) == [""]
assert balanced_parentheses(1) == ["()"]
assert balanced_parentheses(2) == ["(())", "()()"]
assert len(balanced_parentheses(4)) == 14

pairs = int(input("Введіть кількість пар дужок: "))

if pairs < 0:
    print("Помилка: кількість пар не може бути від'ємною")
else:
    sequences = balanced_parentheses(pairs)
    print(f"Кількість правильних послідовностей: {len(sequences)}")
    for sequence in sequences:
        print(sequence)