class Solution:
    #Time: O(d)  Space:O(d)  d-> log₁₀n
    def isPalindrome1(self, x: int) -> bool:
        y=str(x)
        l=len(y)
        for i in range(l//2):
            if y[i]!=y[l-i-1]:
                return False
        return True

    #Time: O(d)  Space:O(1)  
    def isPalindrome2(self, x: int) -> bool:
        if x<0 or (x%10==0 and x!=0):
            return False
        rev=0
        while x>rev:
            rev=rev*10+(x%10)
            x//=10
        return x==rev or x==rev//10

sol=Solution()
x=int(input("Enter an integer: "))
if(sol.isPalindrome2(x)):
    print("This is a palindrome number")
else:
    print("This is not a palindrome number")