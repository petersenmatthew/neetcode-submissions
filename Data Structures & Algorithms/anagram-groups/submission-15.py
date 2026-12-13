class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_map = defaultdict(list)

        for word in strs:
            frequency_array = [0] * 26

            for char in word:
                index = ord(char) - ord("a")
                frequency_array[index] += 1
            
            anagram_map[tuple(frequency_array)].append(word)
        return list(anagram_map.values())