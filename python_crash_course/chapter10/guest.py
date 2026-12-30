FILE_PATH = 'python_crash_course/text/guest.txt'



def add_guest(name):
    with open(FILE_PATH, 'a') as file_object:
        file_object.write(f"{name}\n")

while True:

    name = input("Enter your name:")

    if name == 'q':
        break

    add_guest(name)

