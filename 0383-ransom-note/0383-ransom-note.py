class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        h1 = {}
        h2 = {}

        # Count characters in ransomNote
        for i in ransomNote:
            if i in h1:
                h1[i] += 1
            else:
                h1[i] = 1

        # Count characters in magazine
        for i in magazine:
            if i in h2:
                h2[i] += 1
            else:
                h2[i] = 1

        # Compare frequencies
        for i in h1:
            if i not in h2 or h1[i] > h2[i]:
                return False

        return True

        