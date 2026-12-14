class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        if len(ransomNote)>len(magazine):
            return False
        magazine_dict=Counter(magazine)
        
        for ch in ransomNote:
            if magazine_dict[ch]==0:
                return False
            magazine_dict[ch]-=1
        return True