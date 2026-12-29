class Solution(object):
    def findJudge(self, n, trust):
        if n==1:
            return 1
        judge=set()

        for a,b in trust:
            judge.add(a)
        ans=0
        for a,b in trust:
            if b not in judge:
                ans= b
        if ans==0:
            return -1
        count=0
        for a,b in trust:
            if b==ans:
                count+=1
        
        if count==(n-1):
            return ans
        return -1
        