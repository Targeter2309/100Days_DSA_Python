class Solution:
    def numberOfMatches(self, n: int) -> int:
        #Every match eliminates exactly 1 team
        #To get 1 winner from n teams,we must eliminate n-1 teams
        return n-1
sol=Solution()
n=int(input("Enter no. of teams: "))
print("No. of matches in a tournament:",sol.numberOfMatches(n))