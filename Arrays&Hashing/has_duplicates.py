#brute force approach: to check if there are duplicates in the array, we can use a nested loop to compare each element with every other element in the array. If we find any two elements that are the same, we return True. If we finish checking all pairs and find no duplicates, we return False.
def containsDuplicate(nums):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] == nums[j]:
                return True
    return False

#sorting approach: we can sort the array first, and then check for duplicates by comparing adjacent elements. If any two adjacent elements are the same, we return True. If we finish checking all adjacent pairs and find no duplicates, we return False.
def containsDuplicate(nums):
    nums.sort()
    for i in range(1, len(nums)):
        if nums[i] == nums[i - 1]:
            return True
    return False

#hashing approach: we can use a set to keep track of the elements we have seen so far. As we iterate through the array, if we encounter an element that is already in the set, we return True. If we finish checking all elements and find no duplicates, we return False.
def containsDuplicate(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False

#hash set length approach: we can use a set to keep track of the elements we have seen so far. As we iterate through the array, if we encounter an element that is already in the set, we return True. If we finish checking all elements and find no duplicates, we return False. This approach has a time complexity of O(n) and a space complexity of O(n).
def containsDuplicate(nums):
    return len(nums) != len(set(nums))