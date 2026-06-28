class Solution:
    def makeEqual(self, words: List[str]) -> bool:
        arr_len = len(words)
        freq = {}
        for word in words:
            for l in word:
                freq[l] = freq.get(l,0) + 1
        
        print(freq)
        for key, val in freq.items():
            if val % arr_len !=0:
                return False
        return True
        