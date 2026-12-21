def pl_sentence():
    english_sentence = input("Enter an English sentence: ")
    words = english_sentence.split()
    pig_latin = []
    for word in words:
        if word[0] in "aeiou":
            pig_latin.append(word, "way")
        else:
            pig_latin.append(word[1:] + word[0] + 'ay')
    return ' '.join(pig_latin)
print(pl_sentence())