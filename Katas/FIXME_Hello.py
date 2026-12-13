
class Dinglemouse(object):

    def __init__(self):
        self.attributes = {}

    def setAge(self, age):
        self.attributes["age"] = age
        return self

    def setSex(self, sex):
        self.attributes["sex"] = sex
        return self

    def setName(self, name):
        self.attributes["name"] = name
        return self

    def hello(self):
        result = "Hello."

        for key, value in self.attributes.items():
            if key == "name":
                result += " My name is {}.".format(value)
            elif key == "age":
                result += " I am {}.".format(value)
            elif key == "sex":
                result += " I am {}.".format(
                    "male" if value == "M" else "female"
                )

        return result