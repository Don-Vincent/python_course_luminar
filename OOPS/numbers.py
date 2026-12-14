# create a class Numbers with methods
# method 1: to return the largest number among three integers
# method 2: to return avg of three numbers given
# method 3: to return the factor of three numbers in list

class Numbers:
    def largest(self, n1, n2, n3):
        return max(n1, n2, n3)
    def avg(self, n1, n2, n3):
        return (n1 + n2 + n3) / 3
    def factors(self, n1, n2, n3):
        return [[i for i in range(1, x + 1) if x % i == 0] for x in [n1, n2, n3]]

obj1 = Numbers()
print(obj1.largest(6, 8, 10))
print(obj1.avg(6, 8, 10))
print(obj1.factors(6, 8, 10))
