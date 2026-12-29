class Solution:
    def numberOfSteps(self, num: int) -> int:
        count=0
        while(num!=0):
            if num%2==0:
                num//=2
            else:
                num-=1
            count+=1
        return count
sol=Solution()
num=int(input("Enter the value for num: "))
print("Number of steps to reduce num to 0:",sol.numberOfSteps(num))