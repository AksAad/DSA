class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        freq = Counter(bulbs)
        return [i for i in range(1, 101) if freq[i] % 2 == 1]