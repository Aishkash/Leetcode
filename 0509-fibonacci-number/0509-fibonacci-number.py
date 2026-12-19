class Solution(object):
    def fibb(self, n, arr):
        if n==0:
            return 0
        elif n==1:
            return 1

        if arr[n]!=-1:
            return arr[n]
        arr[n]= self.fibb(n-1,arr)+self.fibb(n-2,arr)
        return arr[n]

    def fib(self, n):
        arr=[-1]*(n+1)
        return self.fibb(n,arr)
        

    