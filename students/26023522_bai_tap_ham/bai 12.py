def uses_only(word, available):
    word = word.lower()
    available = available.lower()
    for letter in word:
        if letter not in available:
            return False
    return True


def uses_all(word, required):
    word = word.lower()
    required = required.lower()
    for letter in required:
        if letter not in word:
            return False
    return True


def check_word(word, available, required):
    if len(word) < 4:
        return False
    elif not uses_all(word, required):
        return False
    elif not uses_only(word, available):
        return False
    return True


def word_score(word, available):
    if len(word) == 4:
        score = 1
    else:
        score = len(word)

    if uses_all(word, available):
        score += 7
    return score


available = input().strip()
required = input().strip()
n = int(input().strip())

total = 0
for _ in range(n):
    word = input().strip()
    if check_word(word, available, required):
        score = word_score(word, available)
    else:
        score = 0
    print(f"{word} {score}")
    total += score

print(f"Total: {total}")