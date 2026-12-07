class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # contain a count of how many of the dominant charcter we have
        # hash map for the count to keep track of

        window = {}

        l, r = 0, 0 

        best = 0
        while r < len(s):
            length = r - l + 1

            if s[r] not in window:
                window[s[r]] = 0
            window[s[r]] += 1
            
            max_freq = max(window.values())
            while max_freq + k < length:
                window[s[l]] -=1
                l +=1
                length = r - l + 1
                max_freq = max(window.values())

            best = max(best, length)
            r+=1
        return best
            # window = {A: 3, B: 2}
            # length: 5 
            # max_freq: 3
            # k: 1 