class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        chars=Counter(chars)
        res=0
        for word in words:
            cha=chars.copy()
            for ch in word:
                if ch in cha:
                    if cha[ch]>=1:
                        cha[ch]-=1
                    else:
                        break
                else:
                    break
            else:
                res+=len(word)
        return res
