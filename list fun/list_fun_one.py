#No. 1
import random
random_numbers = [random.randint(1, 50) for numbers in range(10)]
print(random_numbers)

#No. 2
list = [3, 6, 12, 19, 22, 34, 8, 10]
count = 0
for numbers in list:
    count += 1
print(f'The length of the list is {count}')

#No 3, 4, 5, 6
new_list = [3, 6, 12, 19, 22, 34, 8, 10]
smallest = new_list[0]
largest = new_list[0]
even_sum = 0
odd_sum = 0
multiply_at_third_positions = 1
average = 0
sum_of_list = 0
print(new_list)

for even_positions in range(0, len(new_list), 2):
    even_sum += new_list[even_positions]
print(f'The sum of numbers at even positions in the list is {even_positions}')

for odd_positions in range(1, len(new_list), 2):
    odd_sum += new_list[odd_positions]
print(f'The sum of numbers at odd positions is {odd_positions}')

for multiplication in range(0, len(new_list), 3):
    multiply_at_third_positions *= new_list[multiplication]
print(f'The multiplication at third positions is {multiply_at_third_positions}')

for addition in new_list:
    sum_of_list += addition
    average += addition / len(new_list)
print(f'The average of the list is {average}')

for numbers in new_list:
       if numbers < smallest:
            smallest = numbers
print(f'The smallest is {smallest}')

for numbers in new_list:
     if numbers > largest:
          largest = numbers
print(f'The largest is {largest}')

    

    
    
