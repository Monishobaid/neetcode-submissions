class Solution:

    def encode(self, strs: List[str]) -> str:
        result = []
        for i in strs:
            result.append(str(len(i)))
            result.append("#")
            result.append(i)
        return "".join(result)

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):

            hash_index = s.find("#",i)

            length = int(s[i:hash_index])

            start = hash_index + 1

            word = s[start: start+length]

            result.append(word)

            i = start+length
        return result

