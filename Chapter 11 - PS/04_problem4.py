class Complex:
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag

    def __add__(self, other):
        return Complex(self.real + other.real, self.imag + other.imag)

    def __sub__(self, other):
        return Complex(self.real - other.real, self.imag - other.imag)

    def __mul__(self, other):
        real_part = self.real * other.real - self.imag * other.imag
        imag_part = self.real * other.imag + self.imag * other.real
        return Complex(real_part, imag_part)

    def __truediv__(self, other):
        denominator = other.real ** 2 + other.imag ** 2
        real_part = (self.real * other.real + self.imag * other.imag) / denominator
        imag_part = (self.imag * other.real - self.real * other.imag) / denominator
        return Complex(real_part, imag_part)

    def __str__(self):
        return f"{self.real} + {self.imag}i"

# Example usage:
c1 = Complex(2, 3)
c2 = Complex(4, 5)
print("c1:", c1)  # Output: c1: 2 + 3i
print("c2:", c2)  # Output: c2: 4 + 5i
c3 = c1 + c2
print("c1 + c2:", c3)  # Output: c1 + c2: 6 + 8i
c4 = c1 - c2
print("c1 - c2:", c4)  # Output: c1 - c2: -2 + -2i
c5 = c1 * c2
print("c1 * c2:", c5)  # Output: c1 * c2: -7 + 22i
c6 = c1 / c2
print("c1 / c2:", c6)  # Output: c1 / c2: 0.5609756097560976 + 0.04878048780487805i