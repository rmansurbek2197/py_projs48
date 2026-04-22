import inspect
from datetime import datetime

class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def get_info(self):
        return f"Name: {self.name}, Age: {self.age}"

    def get_user_type(self):
        return "User"

class Admin(User):
    def __init__(self, name, age, admin_id):
        super().__init__(name, age)
        self.admin_id = admin_id

    def get_info(self):
        return f"Name: {self.name}, Age: {self.age}, Admin ID: {self.admin_id}"

    def get_user_type(self):
        return "Admin"

def inspect_class(cls):
    methods = inspect.getmembers(cls, inspect.isfunction)
    attributes = inspect.getmembers(cls, lambda a: not inspect.isroutine(a))
    return methods, attributes

def inspect_instance(instance):
    methods = inspect.getmembers(instance, inspect.ismethod)
    attributes = inspect.getmembers(instance, lambda a: not inspect.isroutine(a))
    return methods, attributes

user = User("John Doe", 30)
admin = Admin("Jane Doe", 25, 123)

user_methods, user_attributes = inspect_instance(user)
admin_methods, admin_attributes = inspect_instance(admin)

print("User methods:")
for method in user_methods:
    print(method[0])

print("\nUser attributes:")
for attribute in user_attributes:
    print(attribute[0])

print("\nAdmin methods:")
for method in admin_methods:
    print(method[0])

print("\nAdmin attributes:")
for attribute in admin_attributes:
    print(attribute[0])

user_class_methods, user_class_attributes = inspect_class(User)
admin_class_methods, admin_class_attributes = inspect_class(Admin)

print("\nUser class methods:")
for method in user_class_methods:
    print(method[0])

print("\nUser class attributes:")
for attribute in user_class_attributes:
    print(attribute[0])

print("\nAdmin class methods:")
for method in admin_class_methods:
    print(method[0])

print("\nAdmin class attributes:")
for attribute in admin_class_attributes:
    print(attribute[0])

class Logger:
    def __init__(self):
        self.log_file = "log.txt"

    def log(self, message):
        with open(self.log_file, "a") as f:
            f.write(f"{datetime.now()} - {message}\n")

logger = Logger()
logger.log("Program started")

def main():
    user = User("John Doe", 30)
    admin = Admin("Jane Doe", 25, 123)

    print(user.get_info())
    print(admin.get_info())

    logger.log("User and admin instances created")

if __name__ == "__main__":
    main()