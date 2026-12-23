import operator

COUNTRIES = [('Canada', 9984670, 38250000),
('Italy', 301340, 59110000),
('United Kingdom', 242495, 67220000),
('France', 551695, 67390000),
('Germany', 357022, 83200000),
('Japan', 377975, 125700000),
('United States', 9833517, 331900000)
]

def format_sort_records(lists_of_tuples):
    output = []
    template = '{0:15} {1:10,} {2:15,}'
    for country in sorted(lists_of_tuples, key=operator.itemgetter(0)):
        output.append(template.format(*country))
    return output

print('\n'.join(format_sort_records(COUNTRIES)))
    