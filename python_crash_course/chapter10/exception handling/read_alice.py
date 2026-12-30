
def count_words(filename):
    try:
        with open(filename, encoding='utf-8') as f:
            contents = f.read()

    except FileNotFoundError:
        # print(f"Sorry, {filename} is not available.")
        pass

    else:
        # Count the approximate number of words in the file.  
        words = contents.split()

        print(f"The {filename} has about {len(words)} words.")

def find_count(filename, word):
    try:
        with open(filename, encoding='utf-8') as f:
            contents = f.read()

    except FileNotFoundError:
        # print(f"Sorry, {filename} is not available.")
        pass

    else:
        # Count the approximate number of words in the file.  
        count = contents.lower().count(word)

        print(f"The {filename} has about {count} of '{word}' word appearing in it.")

prefix = 'python_crash_course/text/'
filenames = ['alice.txt', 'siddhartha.txt', 'moby_dick.txt', 'little_women.txt'] 
for filename in filenames:
    count_words(prefix+filename)

find_count(prefix+'alice.txt', 'the')