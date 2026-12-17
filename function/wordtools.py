def count_vowels(text):
    count = 0
    for letter in text.lower():
        if letter in "aeiou":
            count += 1
    return count

def is_palindrome(word):
    word = word.lower()
    return word == word[::-1]

print(count_vowels("I love Nepal")) 

print(is_palindrome("Madam"))       

print(is_palindrome("Nepal"))