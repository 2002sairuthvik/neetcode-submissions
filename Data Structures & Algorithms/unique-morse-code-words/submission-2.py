class Solution:
    def uniqueMorseRepresentations(self, words: List[str]) -> int:
        morse = [
            ".-","-...","-.-.","-..",".","..-.","--.","....","..",
            ".---","-.-",".-..","--","-.","---",".--.","--.-",".-.",
            "...","-","..-","...-",".--","-..-","-.--","--..",
        ]
        seen = set()

        for w in words:
            encoded = "".join(morse[ord(c) - ord("a")] for c in w)
            seen.add(encoded)

        return len(seen)