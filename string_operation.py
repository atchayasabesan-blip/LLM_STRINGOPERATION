# String Operations Project

# Get input from user
str1 = input("Enter the first string: ")
str2 = input("Enter the second string: ")

# 1. Check substring presence
if str2 in str1:
    print("\nSubstring is present.")
else:
    print("\nSubstring is not present.")

# 2. Compare strings
if str1 == str2:
    print("Both strings are equal.")
else:
    print("Both strings are different.")

# 3. Reverse the first string
reverse = str1[::-1]
print("Reversed String:", reverse)

# 4. Palindrome check
if reverse == str1:
    print("The first string is a Palindrome.")
else:
    print("The first string is not a Palindrome.")

# 5. Character frequency count
print("\nCharacter Frequency:")

count = {}

for letter in str1:
    count[letter] = count.get(letter, 0) + 1

for letter in count:
    print(letter, ":", count[letter])