# 2026-11-13 - Ход занятия 13.11 (13:41, перед отъездом): по желанию, час


def most_common_word_max(path):
    frequency = word_frequency(path)
    if frequency is None:
        return None
    leader = max(frequency, key=frequency.get)
    return leader, frequency[leader]


result = most_common_word_max("names.txt")

if result is None:
    print("Empty")
else:
    print(result[0], result[1])
