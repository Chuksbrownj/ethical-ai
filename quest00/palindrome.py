    # function declaration
def is_palindrome(raw_text):
    # Convert the text to lowercase
    text = raw_text.lower()

    # Remove spaces and special characters, leave letters and numbers
    cleaned_text = ""
    for char in text:
        if char.isalnum():
            cleaned_text += char

    # Reverse the cleaned text
    reversed_text = cleaned_text[::-1]

    # Compare the cleaned text with the reversed text
    if cleaned_text == reversed_text:
        return "Yes, it's a palindrome"
    else:
        return "No, it's not"


    # Testing
print(is_palindrome("racecar"))
print(is_palindrome("hello"))
print(is_palindrome("A man a plan a canal Panama"))
