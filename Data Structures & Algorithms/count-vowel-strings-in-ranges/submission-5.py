class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        vowels={"a","e","i","o","u"}
        prefix=[0]*(len(words)+1)

        for i,word in enumerate(words):
            is_vowel_str=1 if(word[0] in vowels and word[-1] in vowels) else 0
            prefix[i+1]=prefix[i]+is_vowel_str
        
        return [prefix[r+1]-prefix[l] for l,r in queries]