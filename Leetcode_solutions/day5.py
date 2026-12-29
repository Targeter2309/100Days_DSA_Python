class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        prod=1
        sum_digits=0
        while(n!=0):
            rem=n%10
            prod*=rem
            sum_digits+=rem
            n//=10
        return prod-sum_digits
sol=Solution()
n=int(input("Enter a number: "))
print("The diff b/w product and sum of its digits:",sol.subtractProductAndSum(n))