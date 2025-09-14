# maximum value in a list of numbers
def find_maximum(*numbers):
    if len(numbers)==0:
        return "IS empty please add something..!"  # Return None if the list is empty
    max_value = numbers[0]
    for num in numbers:
        if num > max_value:
            max_value = num
    return max_value

numbers_list = [3, 5, 2, 8, 1]
result = find_maximum(*numbers_list)
print("The maximum value is:", result)

# minimum value in a list of numbers
def find_minimum(*numbers):
    if len(numbers)==0:
        return "IS empty please add something..!"  # Return None if the list is empty
    min_value = numbers[0]
    for num in numbers:
        if num < min_value:
            min_value = num
    return min_value    

numbers_list = [3, 5, 2, 8, 1]
result = find_minimum(*numbers_list)    
print("The minimum value is:", result)


# using max()
def find_max(*num):
    if len(num)==0:
        return "IS empty please add something..!"  # Return None if the list is empty
    return max(num)


result= find_max(*[3, 5, 2, 8, 1])   
print("The max() value is:", result)


# using min()
def find_min(*num):
    if len(num)==0:
        return "IS empty please add something..!"  # Return None if the list is empty
    return min(num)


result = find_min(*[3, 5, 2, 8, 1])   
print("The min() value is :", result)