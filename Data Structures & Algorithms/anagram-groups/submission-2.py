class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        wordmap = {}

        for str in strs:
            key = sorted(str)
            res = ''.join(key)
            
            if res in wordmap:
                wordmap[res].append(str)
            else:
                wordmap[res] = [str]

        return list(wordmap.values())