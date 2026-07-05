class dad:

    def __init__(self, eyes, smart):
        self.eyes = eyes
        self.smart = smart
    def display(self):
        print("Your Eye Color is", self.eyes)
        print("Your Smartness is", self.smart)

class Technoblade(dad):

    def __init__(self, eyes, smart, height):
        super().__init__(eyes, smart)
        self.height = height
    def display(self):
        super().display()
        print("Your Height is", self.height)

obj = Technoblade("Brown", "Very Smart", "6'2")
obj.display()