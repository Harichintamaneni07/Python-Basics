def find_max(nums):
    max_number = float('-inf')

    for x in nums:
      if isinstance(x, (int, float)):
        if x > max_number:
            max_number = x
    if max_number==float('-inf'):
      return None
    else:
      return max_number

print(find_max([3, "hello", 5]))     
print(find_max(["a", "b"]))          
print(find_max([]))                  
print(find_max([-4, "x", -9])) 
