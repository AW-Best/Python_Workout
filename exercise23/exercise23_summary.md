Well:
- Good use of glob to process multiple JSON files.
- Correct use of with open() to manage files automatically.
- Effective use of nested dictionaries to organize scores.
- Good use of setdefault() to avoid KeyError.
- Clear separation between collecting data and calculating statistics
Less Well:
- Multiple nested loops make the code harder to follow.
- No error handling for invalid JSON or non-numeric scores.
- Storing all classes in memory can be inefficient for large datasets.
- The average calculation could be simplified.

Suggestions:
- Use defaultdict(list) to simplify score collection.
- Use statistics.mean() to calculate averages.
- Separate reading and summarizing into functions.
- Use pathlib for clearer file handling.
- Add error handling for malformed input.