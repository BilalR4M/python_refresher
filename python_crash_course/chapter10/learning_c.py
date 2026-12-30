file_path = 'python_crash_course/text/learning_python.txt'

with open(file_path) as file_object:
    content = file_object.read()
    print(content.replace('Python','C'))