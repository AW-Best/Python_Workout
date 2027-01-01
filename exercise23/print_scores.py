import glob
import json

def print_scores(dirname):
    scores = {}
    for filename in glob.glob(f'{dirname}/*.json'):
        scores[filename] = {}
        with open(filename) as infile:
            for result in json.load(infile):
                for subject, scores in result.items():
                    scores[filename].setdefault(subject, [])
                    scores[filename][subject].append(scores)

    for one_class in scores:
        print(f'Class: {one_class}')
        for subject, scores in scores[one_class].items():
            min_score = min(scores)
            max_score = max(scores)
            avg_score = sum(scores) / len(scores)
            print(f'  Subject: {subject}, Average Score: {avg_score:.2f}')

print()