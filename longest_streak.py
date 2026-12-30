def longest_streak(nums):
  current_count=0
  longest_count=0
  for x in nums:
    if x==1:
      current_count+=1
      
    else:
      current_count=0
    if current_count > longest_count:
      longest_count = current_count
  return longest_count
print(longest_streak([1, 0, 1, 1]))
print(longest_streak([0, 0]))
print(longest_streak([]))
print(longest_streak([1, 1, 1, 0, 1]))
print(longest_streak([1, 1, 1]))
  

