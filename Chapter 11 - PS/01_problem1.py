class twoDvector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def show(self):
        print(f"The area of the 2D Vector: {self.x * self.y}")

class threeDvector(twoDvector):
    def __init__(self, x, y, z):
        super().__init__(x, y)
        self.z = z

    def show(self):
        print(f"The volume of the 3D Vector: {self.x * self.y * self.z}")

aku = twoDvector(int(input("Enter x ft: ")), int(input("Enter y ft: ")))
aku.show()
baku = threeDvector(int(input("Enter x ft: ")), int(input("Enter y ft: ")), int(input("Enter z ft: ")))
baku.show()