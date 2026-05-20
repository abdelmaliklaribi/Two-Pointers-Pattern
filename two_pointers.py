"""
Two Pointers Pattern - Classic Problems
========================================
The two-pointer technique uses two indices that move through
a data structure to solve problems in O(n) instead of O(n²).
 
When to use it:
  - Sorted array problems
  - Finding pairs that meet a condition
  - Reversing or rearranging in-place
"""
 
 
# ─────────────────────────────────────────
# Problem 1: Two Sum (Sorted Array)
# Given a sorted array, find two numbers that add up to target.
# Time: O(n) | Space: O(1)
# ─────────────────────────────────────────
def two_sum_sorted(nums: list[int], target: int) -> list[int]:
    left, right = 0, len(nums) - 1
 
    while left < right:
        current_sum = nums[left] + nums[right]
 
        if current_sum == target:
            return [left, right]
        elif current_sum < target:
            left += 1   # need bigger sum → move left pointer right
        else:
            right -= 1  # need smaller sum → move right pointer left
 
    return []  # no pair found
 
 
# ─────────────────────────────────────────
# Problem 2: Valid Palindrome
# Check if a string reads the same forwards and backwards.
# Time: O(n) | Space: O(1)
# ─────────────────────────────────────────
def is_palindrome(s: str) -> bool:
    # Keep only alphanumeric characters, lowercase
    cleaned = [c.lower() for c in s if c.isalnum()]
    left, right = 0, len(cleaned) - 1
 
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
 
    return True
 
 
# ─────────────────────────────────────────
# Problem 3: Remove Duplicates from Sorted Array
# Modify array in-place, return count of unique elements.
# Time: O(n) | Space: O(1)
# ─────────────────────────────────────────
def remove_duplicates(nums: list[int]) -> int:
    if not nums:
        return 0
 
    slow = 0  # points to last unique element
 
    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]  # write unique value forward
 
    return slow + 1  # length of unique section
 
 
# ─────────────────────────────────────────
# Problem 4: Container With Most Water
# Find two lines that together with x-axis forms most water.
# Time: O(n) | Space: O(1)
# ─────────────────────────────────────────
def max_water(heights: list[int]) -> int:
    left, right = 0, len(heights) - 1
    max_area = 0
 
    while left < right:
        width = right - left
        height = min(heights[left], heights[right])
        area = width * height
        max_area = max(max_area, area)
 
        # Move the shorter wall inward — only way to possibly increase area
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
 
    return max_area
 
 
# ─────────────────────────────────────────
# Demo
# ─────────────────────────────────────────
if __name__ == "__main__":
    print("=== Two Pointers Demo ===\n")
 
    print("1. Two Sum (Sorted):")
    print(f"   [1,2,3,4,6], target=6 → {two_sum_sorted([1,2,3,4,6], 6)}")
    print(f"   [2,7,11,15], target=9 → {two_sum_sorted([2,7,11,15], 9)}\n")
 
    print("2. Valid Palindrome:")
    print(f"   'racecar' → {is_palindrome('racecar')}")
    print(f"   'A man a plan a canal Panama' → {is_palindrome('A man a plan a canal Panama')}")
    print(f"   'hello' → {is_palindrome('hello')}\n")
 
    print("3. Remove Duplicates:")
    arr = [1, 1, 2, 3, 3, 4]
    count = remove_duplicates(arr)
    print(f"   [1,1,2,3,3,4] → {count} unique elements: {arr[:count]}\n")
 
    print("4. Container With Most Water:")
    print(f"   [1,8,6,2,5,4,8,3,7] → {max_water([1,8,6,2,5,4,8,3,7])}")