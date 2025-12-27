class Alpha:
    def fun1(self):
        print("i am alpha")
class Beta(Alpha):
    def fun2(self):
        print("i am beta")
class Gamma(Alpha):
    def fun3(self):
        print("i am gamma")
b=Beta()
b.fun1()
b.fun2()