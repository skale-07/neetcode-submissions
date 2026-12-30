class Solution:
    #encode --> use string length and hashtag as seperator 
    #decode --> extract strings by using string after 

    def encode(self, strs: List[str]) -> str:
        stringLengths = []
        for s in strs:
            combined = str(len(s)) + "#" + s
            stringLengths.append(combined)
        output = "".join(stringLengths)
        return output
    # 1#32#3#
    #idea: use while loop
    def decode(self, s: str) -> List[str]:
        l = 0
        output = []
        
        while l < len(s):
            r = l

            while s[r] != "#":
                r += 1
            length = int(s[l:r])
            start = r + 1
            end = r + 1 + length
            
            word = s[start:end]
            output.append(word)

            l = end
        return output



