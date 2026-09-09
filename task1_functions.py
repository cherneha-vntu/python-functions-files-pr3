from collections import Counter

def word_frequency_standard(text):
    words = text.split()
    freq = {}
    for w in words:
        freq[w] = freq.get(w, 0) + 1
    return freq

def word_frequency_counter(text):
    return dict(Counter(text.split()))

def is_palindrome(n):
    s = str(n)
    return s == s[::-1]

def calculate_tax(income):
    if income <= 100000:
        return 0
    elif income <= 200000:
        return (income - 100000) * 0.10
    else:
        return 100000 * 0.10 + (income - 200000) * 0.20

def power(base, exp):
    return base ** exp

def newton_sqrt(n, tolerance=1e-10):
    if n < 0:
        return None
    approx = 0.5 * n
    while True:
        better = 0.5 * (approx + n / approx)
        if abs(approx - better) < tolerance:
            return better
        approx = better

def count_substring(string, sub):
    return string.count(sub)

if __name__ == "__main__":
    test_text = "apple banana apple orange banana apple"
    print(word_frequency_standard(test_text))
    print(word_frequency_counter(test_text))
    print(is_palindrome(12321))
    print(calculate_tax(250000))
    print(power(2, 10))
    print(newton_sqrt(16))
    print(count_substring("abracadabra", "ab"))
