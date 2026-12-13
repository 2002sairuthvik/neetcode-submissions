class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        chars=Counter(chars)
        res=0

        for w in words:
            cur_word=defaultdict(int)
            good=True
            for c in w:
                cur_word[c]+=1
                if c not in chars or cur_word[c]>chars[c]:
                    good=False
                    break
            if good:
                res+=len(w)
        return res