class Solution:
    def minDistance(self, word1: str, word2: str) -> int:

        if not word1:
            return len(word2)
        m, n = len(word1), len(word2)
        dp = [[0] * (n+1) for _ in range(m+1)]
    
        for c in range(1, n+1):
            dp[0][c] = c
        
        for r in range(1, m+1):
            dp[r][0] = r

        for i in range(1, m+1):
            for j in range(1, n+1):
                if word1[i-1]==word2[j-1]:
                    dp[i][j] = dp[i-1][j-1]
                else:
                    dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
        print(dp)
        return dp[m][n]