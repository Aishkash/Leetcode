class Solution(object):
    def fibb(self, n,a):
        if n==0:
            return 0
        elif n==1:
            return 1
        if a[n]!=-1:
            return a[n]
        a[n]= self.fibb(n-1,a) + self.fibb(n-2,a)
        print(a)
        return a[n]

    def fib(self, n): 
        a=[-1]*(n+1)
        return self.fibb(n,a)       