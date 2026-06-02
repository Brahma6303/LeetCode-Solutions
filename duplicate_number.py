'''
217. Contains Duplicate
Attempted
Easy
Topics
premium lock icon
Companies
Given an integer array nums, return true if any value appears at least twice in the array, and return false if every element is distinct.



Example 1:

Input: nums = [1,2,3,1]

Output: true

Explanation:

The element 1 occurs at the indices 0 and 3.

Example 2:

Input: nums = [1,2,3,4]

Output: false

Explanation:

All elements are distinct.

Example 3:

Input: nums = [1,1,1,3,3,4,3,2,4,2]

Output: true
'''




from typing import List

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        k = set()

        for li in nums:
            if li in k:
                return True

            k.add(li)

        return False

obj = Solution()

print(obj.containsDuplicate([1, 2, 3, 1]))
print(obj.containsDuplicate([1, 2, 3, 4]))