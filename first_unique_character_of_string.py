'''
387. First Unique Character in a String
Solved
Easy
Topics
premium lock icon
Companies
Given a string s, find the first non-repeating character in it and return its index. If it does not exist, return -1.



Example 1:

Input: s = "leetcode"

Output: 0

Explanation:

The character 'l' at index 0 is the first character that does not occur at any other index.

Example 2:

Input: s = "loveleetcode"

Output: 2

Example 3:

Input: s = "aabb"

Output: -1
'''


def firstUniqChar( s: str) -> int:
    i = ''
    for ch in s:
        if s.count(ch) > 1:
            continue
        else:
            i += ch
            break
    if s.count(i) == 1:
        return (s.index(i))
    else:
        return -1


print(firstUniqChar(s='leetcode'))
print(firstUniqChar(s='loveleetcode'))
print(firstUniqChar(s='aabb'))