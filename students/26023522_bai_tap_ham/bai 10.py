def uses_all(word: str, letters: str) -> bool:
    for i in letters.lower():
      if i not in word.lower():
        return (False)
    return(True)

def uses_only(word: str, letters: str) -> bool:
    for i in word.lower():
      if i not in letters.lower():
        return(False)
    return(True)

word = input()
letters = input()
print(uses_only(word, letters))
print(uses_all(word, letters))