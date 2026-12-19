class Solution(object):
    def fibb(self, n):
        if n==0:
            return 0
        elif n==1:
            return 1

        return self.fibb(n-1)+self.fibb(n-2)

    def fib(self, n):
        return self.fibb(n)
        

    