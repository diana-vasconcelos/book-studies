# Binary search algorithm, O(log n), logarithmic time complexity.

def binary_search(list, item):
  low = 0 # Refers to the lowest/first index of the list.
  high = len(list) - 1 # Refers to the highest/last index of the list.

  while low <= high: # While it hasn't narrowed it down to one element...
    mid = (low + high) // 2 # check the middle element of the list.
    guess = list[mid]
    if guess == item: # Item has been found.
      return mid
    if guess > item: # The guess was too high.
      high = mid - 1
    else: # The guess was too low.
      low = mid + 1
  return None # The item doesn't exist.

my_list = [1, 3, 5, 7, 9] # List for testing.

print(binary_search(my_list, 3)) # 1, which is the second slot/index due to lists starting at 0.
print(binary_search(my_list, -1)) # None, which means nil in Python and indicates that the item has not been found.
