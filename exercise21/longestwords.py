import os

def find_longest_words(filename):
    longest_words = ""
    for one_line in open(filename):
        one_line = one_line.split()
        if len(one_line) > len(longest_words):
            longest_words = one_line
    return longest_words

def find_all_longest_words(dirname):
    return {filename:
            find_longest_words(os.path.join(dirname,
                                    filename))
            for filename in os.listdir(dirname)
            if os.path.isfile(os.path.join(dirname,
                filename))}

print(find_all_longest_words(os.path.dirname(os.path.abspath(__file__))))