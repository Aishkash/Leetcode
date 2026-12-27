class Solution(object):
    def fib(self, n):
        if n==0:
            return 0
        a,b=0,1
        for i in range(2,n+1):
            b=a+b
            a=b-a
        return b