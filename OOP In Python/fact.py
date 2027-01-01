class Factorial:
    def calculate(self, n):
        if n == 0 or n == 1:
            return 1
        return n * self.calculate(n - 1)


obj = Factorial()
print(obj.calculate(5))
