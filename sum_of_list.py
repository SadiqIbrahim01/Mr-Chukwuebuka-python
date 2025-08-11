# No. 1:
numbers = [2, 4, 6, 8, 15] 
total = 0
for num in numbers:
    total += num
print(f'The numbers are {numbers}')
print(f"The sum is {total}")

#No. 2:
words = ['name', 'sex', 'number', 'age', 'address']
new_words_list = [0, 0, 0, 0, 0]
for i in range(5):
    new_words_list[i] = len(words[i])
print("Words :", words)
print("length of words in lists:", new_words_list)

#No. 3:
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for num in range(1, len(numbers), 2):
    print(numbers[num])
    
 