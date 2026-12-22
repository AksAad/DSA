class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        temp = list(s)
        t = set(temp)
        if len(t) == k:
            return 0
        else:
            count = Counter(s)
            x = len(t) - k
            ans = 0
            while x > 0:
                min_char = min(count, key=count.get)
                ans += count.pop(min_char)
                x-=1
            return ans