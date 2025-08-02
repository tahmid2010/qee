class Reverse:
    def __init__(self, s=""):
        self.s = s

    def get_reversed_string(self):
        return self.s[::-1]


user_input = input("Enter a string to reverse: ")

reverser = Reverse(user_input)


reversed_string = reverser.get_reversed_string()
print("The reversed string is:", reversed_string)