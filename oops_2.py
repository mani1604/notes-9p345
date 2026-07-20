class Contacts:

    contact_list = []

    def __init__(self, name, mobile):
        self.name = name
        self.mobile = mobile
        Contacts.contact_list.append(self)


    def get_number(self, name):
        for obj in Contacts.contact_list:
            if obj.name == name:
                return obj.mobile
        
        return "Not Found!"


c1 = Contacts("John", 1234567890)
c2 = Contacts("Jill", 9999999999)
c3 = Contacts("Mark", 1111111111)


print(c1.get_number("Jill"))
print(c1.get_number("Alice"))
# print(Contacts.get_number("Mark")) # TypeError: Contacts.get_number() missing 1 required positional argument: 'name'
print(Contacts.get_number(c1, "Mark"))
