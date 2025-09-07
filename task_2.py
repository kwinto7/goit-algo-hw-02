from collections import deque
import string

def is_palindrome_deque(s: str, ignore_punct: bool = False) -> bool:

    s = s.lower()

    if ignore_punct:
        allowed = set(string.ascii_lowercase + string.digits + "абвгґдеєжзийіїйклмнопрстуфхцчшщьюя" + "abcdefghijklmnopqrstuvwxyz0123456789")
        cleaned = "".join(ch for ch in s if (not ch.isspace()) and (ch in allowed))
    else:
        cleaned = "".join(ch for ch in s if not ch.isspace())

    q = deque()
    for ch in cleaned:
        q.append(ch)

    while len(q) > 1:
        left = q.popleft()
        right = q.pop()
        if left != right:
            return False
    return True

examples = [
    "А роза упала на лапу Азора",
    "Never odd or even",
    "nurses run",
    "Step on no pets",
    "( 11 }",                     
    "Was it a car or a cat I saw?"
]

for ex in examples:
    print(f"{ex!r}:",
          "паліндром" if is_palindrome_deque(ex) else "НЕ паліндром")

print("\nТе саме, але ігноруємо пунктуацію:")
for ex in examples:
    print(f"{ex!r}:",
          "паліндром" if is_palindrome_deque(ex, ignore_punct=True) else "НЕ паліндром")