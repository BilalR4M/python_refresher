class Privileges:
    def __init__(self):
        self.privileges = ["can add post", "can delete post", "can ban user"]
    
    def show_privileges(self):
        print(f"Privileges: " + ", ".join(self.privileges))
            

    

class User:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name
        self.greet_count = 0 # A default value

    def describe_user(self):
        print(f"First name: {self.first_name}, \nLast name:{self.last_name}")

    def greet_user(self):
        self.greet_count += 1
        print(f"Hello {self.first_name.title()} {self.last_name.title()}")

    def show_greet_count(self):
        print(self.greet_count)

class Admin(User):

    def __init__(self, first_name, last_name):
        super().__init__(first_name, last_name)
        self.privilages = Privileges()

user = User('Bilal', 'Awshid')
user.describe_user()
user.greet_user()
user.show_greet_count()

admin = Admin('Terry', 'Anderson')

admin.privilages.show_privileges()