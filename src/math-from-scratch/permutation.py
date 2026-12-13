class Permutation(list):
    def __init__(self, perm):
        if len(perm) == 0:
            raise ValueError('Invalid permutation: input cannot be empty.')

        for i in perm:
            if type(i) != int:
                raise ValueError('Invalid permutation: all elements must be integers.')
                    
        if len(set(perm)) != len(perm) or max(perm) >= len(perm) or min(perm) < 0:
            raise ValueError('Invalid permutation: elements must form a bijection on range(n).')
        
        super().__init__(perm)


    def __mul__(self, perm):
        if len(self) != len(perm):
            raise ValueError('Permutations must have the same length for composition.')

        return Permutation([perm[i] for i in self])


    def __rmul__(self, perm):
        if len(self) != len(perm):
            raise ValueError('Permutations must have the same length for composition.')

        return Permutation([self[i] for i in perm])


    def __pow__(self, exp):
        if exp == 0:
            return Permutation([i for i in range(len(self))])

        perm = Permutation(list(self))
        if exp < 0:
            perm = -perm
        base = perm
        for _ in range(abs(exp)-1):
            perm *= base
        return perm


    def __neg__(self):
        perm = [0]*len(self)
        for i in range(len(self)):
            perm[self[i]] = i
        return Permutation(perm)


    def __call__(self, s):
        if not isinstance(s, (list, tuple, str)):
            raise ValueError('Only sequential data can be permuted.')
        if len(s) != len(self):
            raise ValueError('Permutation and target sequence must have the same length.')
        return [s[i] for i in self]