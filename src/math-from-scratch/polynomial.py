class Polynomial(list):
    def __init__(self, arg1, arg2=None):
        if arg2 is None:
            arg1 = list(arg1)
            if len(arg1) == 0:
                raise ValueError('A polynomial must have at least one coefficient.')
            while len(arg1) > 1 and arg1[len(arg1) - 1] == 0:
                arg1.pop(len(arg1) - 1)
            super().__init__(arg1)
        else:
            poly = Polynomial([arg1])
            for root in arg2:
                rootPoly = Polynomial([-1*root, 1])
                poly = poly * rootPoly
                    
            while len(poly) > 1 and poly[len(poly) - 1] == 0:
                poly.pop(len(poly) - 1)
            super().__init__(poly)


    def __str__(self):
        if len(self) == 1 or self[0]!=0:
            compsList = [str(self[0])]
        else:
            compsList = []
        
        for i in range(1, len(self)):
            if self[i] != 0:
                suffix = 'x' if i == 1 else 'x^'+str(i)
                if self[i] == 1:
                    compsList.append(suffix)
                elif self[i] == -1:
                    compsList.append('-'+suffix)
                else:
                    compsList.append(str(self[i]) + suffix)

        idx = len(compsList)-1
        result = ''
        while idx >= 0:
            result += compsList[idx]
            idx -= 1
            if idx >= 0:
                if '-' in compsList[idx]:
                    result += ' - '
                    compsList[idx] = compsList[idx][1:]
                else:
                    result += ' + '
        return result
    

    def __add__(self, poly):
        if type(poly) == int or type(poly) == float:
            resultPoly = list(self)
            resultPoly[0] += poly
            return Polynomial(resultPoly)
                        
        addRange = min(len(self), len(poly))
        resultPoly = [self[i] + poly[i] for i in range(addRange)]
                
        if len(self) < len(poly):
            for i in range(addRange, len(poly)):
                resultPoly.append(poly[i])
        else:
            for i in range(addRange, len(self)):
                resultPoly.append(self[i])
                
        return Polynomial(resultPoly)


    def __sub__(self, poly):
        if type(poly) == int or type(poly) == float:
            resultPoly = list(self)
            resultPoly[0] -= poly
            return Polynomial(resultPoly)
                
        subRange = min(len(self), len(poly))
        resultPoly = [self[i] - poly[i] for i in range(subRange)]
                        
        if len(self) < len(poly):
            for i in range(subRange, len(poly)):
                resultPoly.append(-1*poly[i])
        else:
            for i in range(subRange, len(self)):
                resultPoly.append(self[i])
                        
        return Polynomial(resultPoly)


    def __rsub__(self, poly):
        if type(poly) == int or type(poly) == float:
            resultPoly = [-1*i for i in self]
            resultPoly[0] += poly
            return Polynomial(resultPoly)
            
        return poly - self

    
    def __mul__(self, poly):
        if type(poly) == int or type(poly) == float:
            resultPoly = [self[i] * poly for i in range(len(self))]
            
            return Polynomial(resultPoly)
        else:
            maxPow = len(self) +  len(poly) - 1
            resultPoly = [0]*maxPow
            for i in range(len(self)):
                for j in range(len(poly)):
                    resultPoly[i + j] += self[i]*poly[j]
                        
            return Polynomial(resultPoly)


    def __floordiv__(self, poly):
        if type(poly) == int or type(poly) == float:
            poly = Polynomial([poly])

        dividend = list(self)
        divisor = poly
        quotient = []
        dividendLength = len(dividend)
        divisorLength = len(divisor)
        
        while dividendLength >= divisorLength:
            quotient.insert(0, (dividend[dividendLength - 1]/divisor[divisorLength - 1], dividendLength - divisorLength))
            tempDivisor = [0]*dividendLength 
            for i in range(divisorLength):
                tempDivisor[i + quotient[0][1]] = divisor[i]*quotient[0][0]
            dividendIdx = dividendLength - 1
            divisorIdx = len(tempDivisor) - 1
            
            while divisorIdx >= 0:
                dividend[dividendIdx] -= tempDivisor[divisorIdx]
                dividendIdx -= 1
                divisorIdx -= 1

            while dividendLength > 0 and dividend[dividendLength - 1] == 0:
                dividend.pop(dividendLength - 1)
                dividendLength -= 1

        if len(quotient) == 0:
            return Polynomial([0])

        result = [0]*(quotient[len(quotient) - 1][1]+1)
        for i in quotient:
            result[i[1]] = i[0]
        return Polynomial(result)


    def __mod__(self, poly):
        if type(poly) == int or type(poly) == float:
            poly = Polynomial([poly])

        dividend = list(self)
        divisor = poly
        quotient = []
        dividendLength = len(dividend)
        divisorLength = len(divisor)
                
        while dividendLength >= divisorLength:
            quotient.insert(0, (dividend[dividendLength - 1]/divisor[divisorLength - 1], dividendLength - divisorLength))
            tempDivisor = [0]*dividendLength 
            for i in range(divisorLength):
                tempDivisor[i + quotient[0][1]] = divisor[i]*quotient[0][0]
            dividendIdx = dividendLength - 1
            divisorIdx = len(tempDivisor) - 1
                    
            while divisorIdx >= 0:
                dividend[dividendIdx] -= tempDivisor[divisorIdx]
                dividendIdx -= 1
                divisorIdx -= 1
        
            while dividendLength > 0 and dividend[dividendLength - 1] == 0:
                dividend.pop(dividendLength - 1)
                dividendLength -= 1

        return Polynomial(dividend) if len(dividend) > 0 else Polynomial([0])


    def __pow__(self, exp):
        if exp == 0:
            return Polynomial([1])
        resultPoly = Polynomial(self)
        for _ in range(exp-1):
            resultPoly *= self
        return resultPoly


    def __call__(self, arg):
        result = self[len(self) - 1]
        for i in range(len(self) - 2, -1, -1):
            result = arg*result + self[i]
        return result


    def __getitem__(self, p):
        return super().__getitem__(p) if 0 <= p < len(self) else 0


    def __iter__(self):
        return super().__iter__()

        
    __radd__ = __add__
    __rmul__ = __mul__