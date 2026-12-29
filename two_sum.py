def two_sum(nums,target):
  n=len(nums)
  for i in range(n):
    for j in range(i+1,n):
      if nums[i]+nums[j]==target:
        return [i,j]
  return None
print(two_sum([4, 9, 2, 7], 11))
print(two_sum([1, 5, 3, 3], 6))
print(two_sum([3, 5], 6))
print(two_sum([2, 8, 1, 6], 7))
