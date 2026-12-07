class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        if 'HHH' in f'H{hamsters}H':
            return -1
        count = hamsters.count('H') - hamsters.count('H.H')
        return count