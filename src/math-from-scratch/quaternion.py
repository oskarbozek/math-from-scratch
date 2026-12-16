class Quaternion:
    NEGATIVE_MUL = ((1,1), (1,3), (2,1), (2,2), (3,2), (3,3))

    @staticmethod
    def prepareQuat(quat):
        numericalTypes = (int, float, complex, Quaternion)
            
        if not isinstance(quat, numericalTypes) or isinstance(quat, bool):
            return None
            
        if not isinstance(quat, Quaternion):
            quat = Quaternion(quat)

        return quat


    def __init__(self, *args):
        if len(args) == 0:
            raise ValueError('Quaternion initialization requires at least one numeric argument.') 

        if len(args) == 1:
            if not isinstance(args[0], (int, float, complex)):
                raise ValueError('Argument must be a real or complex number.')
            else:
                if isinstance(args[0], (int, float)):
                    self.__values = (float(args[0]), 0.0, 0.0, 0.0)
                else:
                    self.__values = (float(args[0].real), float(args[0].imag), 0.0, 0.0)
        
        elif len(args) == 4:
            if len(list(filter(lambda x: not isinstance(x, (int, float)), args))) == 0:
                self.__values = (float(args[0]), float(args[1]), float(args[2]), float(args[3]))
            else:
                raise ValueError('All four arguments must be real numbers.')
        
        else:
            raise ValueError('Quaternion requires either 1 or 4 arguments.')            


    def __str__(self):
        suffixes = ('', 'i', 'j', 'k')
        result = ''
        i = 0
        val = self.__values[i]
        while i < len(self.__values):
            result += str(val)+suffixes[i]
            i += 1
            if i < len(self.__values):
                if self.__values[i] < 0:
                    result += ' - '
                    val = abs(self.__values[i])
                else:
                    result += ' + '
                    val = self.__values[i]
        return result


    def __add__(self, quat):
        quat = self.prepareQuat(quat)
        if quat is None:
            return NotImplemented
        return Quaternion(*(self.__values[i] + quat.__values[i] for i in range(4)))


    def __sub__(self, quat):
        quat = self.prepareQuat(quat)
        if quat is None:
            return NotImplemented
        return Quaternion(*(self.__values[i] - quat.__values[i] for i in range(4)))


    def __rsub__(self, quat):
        quat = self.prepareQuat(quat)
        if quat is None:
            return NotImplemented
        return quat - self


    def __mul__(self, quat):
        quat = self.prepareQuat(quat)
        if quat is None:
            return NotImplemented
       
        resultQuat = [0.0, 0.0, 0.0, 0.0]
        for i in range(4):
            for j in range(4):
                comp = self.__values[i] * quat.__values[j]
                comp = -1*comp if (i,j) in self.NEGATIVE_MUL else comp
                resultQuat[i^j] += comp

        return Quaternion(*resultQuat)


    def __rmul__(self, quat):
        quat = self.prepareQuat(quat)
        if quat is None:
            return NotImplemented
        return quat * self


    def __truediv__(self, quat):
        quat = self.prepareQuat(quat)
        if quat is None:
            return NotImplemented
        
        absSquare = sum([i**2 for i in quat.__values])
        if absSquare == 0:
            raise ZeroDivisionError('Cannot divide by a zero quaternion.')
        
        invQuat = Quaternion(quat.__values[0], -1*quat.__values[1], -1*quat.__values[2], -1*quat.__values[3])
        resultQuat = self * invQuat
        resultQuat = [i/absSquare for i in resultQuat.__values]
        return Quaternion(*resultQuat)
         

    def __rtruediv__(self, quat):
        quat = self.prepareQuat(quat)
        if quat is None:
            return NotImplemented
        return quat / self


    __radd__ = __add__
    __repr__ = __str__