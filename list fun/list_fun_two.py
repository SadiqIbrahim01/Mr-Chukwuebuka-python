words = ["hello", "world", "deed", "code", "level", "a", "radar"]

count = 0
matching_strings = []

for string in strings:
    if len(string) >= 2 and string[0] == string[-1]:  
        count += 1
        matching_strings.append(string)

print("Count of strings with length >= 2 and same first/last character:", count)
print("Matching strings:", matching_strings)