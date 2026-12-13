import math

class Fraction:
    @staticmethod
    def gcd(a, b):
        if a < b:
            a, b = b, a
        while b != 0:
            r = a % b
            a = b
            b = r
        return a

    @staticmethod
    def lcm(a, b):
        return (a*b)//Fraction.gcd(a, b)


    @staticmethod
    def numIntoFraction(num):
        if isinstance(num, Fraction):
            return num

        if type(num) == int:
            return Fraction(num, 1)
        elif type(num) == float:
            counter = 0
            while int(num) != num:
                num *= 10
                counter += 1
            return Fraction(int(num), 10**counter)
        else:
            return None


    def __init__(self, numerator, denominator):
        if type(numerator) != int or type(denominator) != int:
            raise TypeError('Numerator and denominator of a fraction must be integers.')
        if denominator == 0:
            raise ZeroDivisionError('Denominator of a fraction cannot be zero.')
        if numerator/denominator > 0:
            self.num = abs(numerator)
            self.denom = abs(denominator)
        elif numerator/denominator < 0:
            self.num = -1*abs(numerator)
            self.denom = abs(denominator)
        else:
            self.num = 0
            self.denom = 1

        if self.num != 0 and self.denom != 1:
            fracGcd = Fraction.gcd(abs(self.num), abs(self.denom))
            if fracGcd != 1:
                self.num//=fracGcd
                self.denom//=fracGcd


    def __str__(self):
        if self.denom != 1:
            return f'{self.num}/{self.denom}'
        return f'{self.num}'


    def __int__(self):
        return math.floor(self.num/self.denom)


    def __add__(self, fraction):
        fraction = self.numIntoFraction(fraction)

        if fraction is None:
            return NotImplemented

        num1 = self.num
        num2 = fraction.num
            
        fracLcm = Fraction.lcm(self.denom, fraction.denom)
        num1 *= (fracLcm//self.denom)
        num2 *= (fracLcm//fraction.denom)
        num1 += num2

        return Fraction(num1, fracLcm)


    def __sub__(self, fraction):
        fraction = self.numIntoFraction(fraction)

        if fraction is None:
            return NotImplemented
        
        num1 = self.num
        num2 = fraction.num
                
        fracLcm = Fraction.lcm(self.denom, fraction.denom)
        num1 *= (fracLcm//self.denom)
        num2 *= (fracLcm//fraction.denom)
        num1 -= num2

        return Fraction(num1, fracLcm)


    def __rsub__(self, fraction):
        fraction = self.numIntoFraction(fraction)

        if fraction is None:
            return NotImplemented
        
        return fraction - self


    def __mul__(self, fraction):
        fraction = self.numIntoFraction(fraction)

        if fraction is None:
            return NotImplemented
        
        num = self.num * fraction.num
        denom = self.denom * fraction.denom

        return Fraction(num, denom)


    def __truediv__(self, fraction):
        fraction = self.numIntoFraction(fraction)

        if fraction is None:
            return NotImplemented

        if fraction.num == 0:
            raise ZeroDivisionError('Denominator of a fraction cannot be zero.')
            
        reciprocal = Fraction(fraction.denom, fraction.num)
        return self*reciprocal


    def __rtruediv__(self, fraction):
        fraction = self.numIntoFraction(fraction)

        if fraction is None:
            return NotImplemented
        
        return fraction/self


    def __eq__(self, fraction):
        fraction = self.numIntoFraction(fraction)

        if fraction is None:
            return NotImplemented
        
        return self.num == fraction.num and self.denom == fraction.denom


    def __ne__(self, fraction):
        fraction = self.numIntoFraction(fraction) 

        if fraction is None:
            return NotImplemented
        
        return self.num != fraction.num or self.denom != fraction.denom


    def __gt__(self, fraction):
        fraction = self.numIntoFraction(fraction)

        if fraction is None:
            return NotImplemented

        return self.num * fraction.denom > self.denom * fraction.num


    def __ge__(self, fraction):
        fraction = self.numIntoFraction(fraction)

        if fraction is None:
            return NotImplemented
        
        return self.num * fraction.denom >= self.denom * fraction.num


    def __lt__(self, fraction):
        fraction = self.numIntoFraction(fraction)

        if fraction is None:
            return NotImplemented
    
        return self.num * fraction.denom < self.denom * fraction.num


    def __le__(self, fraction):
        fraction = self.numIntoFraction(fraction)

        if fraction is None:
            return NotImplemented
        
        return self.num * fraction.denom <= self.denom * fraction.num

    
    __radd__ = __add__
    __rmul__ = __mul__