class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        magazine_dict={}
        for ch in magazine:
            magazine_dict[ch]=magazine_dict.get(ch,0)+1
        
        for ch in ransomNote:
            if magazine_dict[ch]==0:
                return False
            magazine_dict[ch]-=1
        return True