from collections import Counter
    
WORDS = [
    'this', 'is', 'an', 'elementary', 'test', 'example'
    ]

def most_repeating_lcount(word):
    return Counter(word).most_common(1)[0](1)

def most_repeating_word(words):
    return max(words,
                    key=most_repeating_lcount(1) [0](1))


print(most_repeating_word(WORDS))
