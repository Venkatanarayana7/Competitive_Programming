#Structure of a Complex Number
class Complex:
    def __init__(self, real=0, img=0):
        self.real = real
        self.img = img

class Solution:
    def add(self, c1, c2):
        number_real = c1.real + c2.real
        number_imaginary = c1.img + c2.img
        return Complex(number_real, number_imaginary)
        