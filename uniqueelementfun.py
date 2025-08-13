def unique_elements(lst):
    unique = []
    for item in lst:
        if item not in unique:
            unique.append(item)
    return unique

print(unique_elements([1, 2, 2, 3, 4, 1, 5]))


# 2. List Rotation
def rotate_list(lst, k):
    k = k % len(lst)  # In case k > length
    return lst[-k:] + lst[:-k]

print(rotate_list([1, 2, 3, 4, 5], 2))



# 3. Find Longest Word
def longest_word(sentence):
    words = sentence.split()
    longest = words[0]
    for word in words:
        if len(word) > len(longest):
            longest = word
    return longest

print(longest_word("Python is an amazing programming language"))



# 4. Sum of Digits Function
def sum_of_digits(num):
    total = 0
    for digit in str(num):
        total += int(digit)
    return total

print(sum_of_digits(12345))



# 5. Character Frequency Counter
def char_frequency(s):
    freq = {}
    for char in s:
        freq[char] = freq.get(char, 0) + 1
    return freq

print(char_frequency("hello"))


# 1. Numbers Divisible by 3 or 5 but not both
for i in range(1, 101):
    if (i % 3 == 0) ^ (i % 5 == 0):  # XOR
        print(i, end=" ")
print("\n")


# 2. Reverse Words in a Sentence (without split and reverse in one line)
sentence = "Python is fun"
word = ""
words_list = []
for char in sentence:
    if char != " ":
        word += char
    else:
        words_list.append(word)
        word = ""
words_list.append(word)  # last word

# reverse using loop
reversed_sentence = ""
for i in range(len(words_list)-1, -1, -1):
    reversed_sentence += words_list[i]
    if i != 0:
        reversed_sentence += " "

print(reversed_sentence)



# 3. Star Diamond Pattern (n = 5)
n = 5
# Upper part
for i in range(1, n+1):
    print(" "*(n-i) + "*"*(2*i-1))
# Lower part
for i in range(n-1, 0, -1):
    print(" "*(n-i) + "*"*(2*i-1))


# 4. Count Consonants in a String
text = "hello world"
count = 0
vowels = "aeiouAEIOU"
for ch in text:
    if ch.isalpha() and ch not in vowels:
        count += 1
print("Consonants:", count)



# 5. Number Guessing Game
secret_number = 8
while True:
    guess = int(input("Guess the number: "))
    if guess == secret_number:
        print("Correct! You guessed it.")
        break
    else:
        print("Wrong, try again.")