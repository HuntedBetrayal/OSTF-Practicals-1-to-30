my_list = [10, 20, 30, 40, 50]
element = 30
if element in my_list:
 print(f"{element} found at index {my_list.index(element)}")
else:
 print(f"{element} not found")