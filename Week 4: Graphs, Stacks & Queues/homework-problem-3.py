class Solution:
    def peopleAwareOfSecret(self, n: int, delay: int, forget: int) -> int:
        MOD = 10**9 + 7
        
        dp = [0] * (n + 1)
        
        dp[1] = 1
        
        sharing_sum = 0
        
        for i in range(1, n + 1):
            
            forgetting_today = dp[i - forget] if i - forget >= 1 else 0
            sharing_sum = (sharing_sum - forgetting_today) % MOD
            
            new_sharers = dp[i - delay] if i - delay >= 1 else 0
            sharing_sum = (sharing_sum + new_sharers) % MOD
            
            if i > 1:
                dp[i] = sharing_sum

        total_aware = 0
        for i in range(max(1, n - forget + 1), n + 1):
            total_aware = (total_aware + dp[i]) % MOD
            
        return total_aware if total_aware >= 0 else total_aware + MOD