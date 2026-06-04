'''
242. Valid Anagram
Solved
Easy
Topics
premium lock icon
Companies
Given two strings s and t, return true if t is an anagram of s, and false otherwise.

 

Example 1:

Input: s = "anagram", t = "nagaram"

Output: true

Example 2:

Input: s = "rat", t = "car"

Output: false

 

Constraints:

1 <= s.length, t.length <= 5 * 104
s and t consist of lowercase English letters.
'''
def isAnagram(s: str, t: str) -> bool:
        res1=''
        res2=''
        s1=list(s)
        s2=list(t)
        s1.sort()
        s2.sort()
        for ch in s1:
            res1+=ch
        for ch in s2:
            res2+=ch
        if res1==res2:
            return True
        else:
            return False

print(isAnagram(s='anagram', t='nagaram'))
print(isAnagram(s='rat', t='car'))  
print(isAnagram(s='a', t='ab'))
print(isAnagram(s='ab', t='a'))
print(isAnagram(s='accc', t='acac'))