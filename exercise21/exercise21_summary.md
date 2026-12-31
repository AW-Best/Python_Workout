Well:
- I successfully used a dictionary comprehension to store filenames and their longest words.
- I used os.path.join() to construct the correct file paths.
- I used os.path.isfile() to exclude directories.
- I separated the program into two functions, making my code more reusable and organised

Less well:
- I struggled with handling exceptions when reading files, which caused the program to crash if a file was not found or could not be opened. I need to implement proper error
 handling to ensure the program
  continues running smoothly even when encountering issues with specific files.
  I used inconsistent function names (find_longest_words and find_longest_word), which would cause a NameError.

Suggestions:
- I could use .split() to separate each line into individual words.
- I could use with open(filename) as f: to ensure files are automatically closed.