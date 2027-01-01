def find_average(nums):
  nums_sum=0
  
  nums_count=0
  for x in nums:
    if isinstance(x, (int, float)):
      nums_sum=nums_sum+x
      nums_count+=1

  if nums_count==0:
    return None
  else:
    return  nums_sum/nums_count
print(find_average([10, "x", 20]))   # my guess: 15.0
print(find_average(["a", "b"]))      # my guess: None
print(find_average([]))              # my guess: None
print(find_average([0, "b"]))        # my guess : 0
print(find_average([1, 2]))        # my guess : 1.5
    
