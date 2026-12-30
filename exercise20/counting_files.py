def wordcount(filename):
    count = {'characters': 0, 
               'word': 0,
               'lines' : 0}
    unique_numbers = set()
    for one_line in filename:
        count['lines'] += 1
        count['characters'] += len(one_line)
        count['word'] += len(one_line.split())

        unique_numbers.update(one_line.split())

    count['unique_numbers'] = len(unique_numbers)
    for key, value in count.items():
        print(f'{key}: {value}')

print(wordcount('/etc/passwd'))
 
