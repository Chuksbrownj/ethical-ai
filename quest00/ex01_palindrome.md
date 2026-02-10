# Exercise 1: The Palindrome Challenge

# Objective: Experience the difference between using AI as a shortcut and using it as a learning tool.

# Step 1 - Do it yourself

## Write pseudocode for a function that checks if a string is a palindrome.

    1. call the function
        - func is_palindrome(text)
    
    3.  Reverse the text:
        - create a new version of the string that is backward
    
    4.  Reverse:
        - if the text is exactly as the reversed text
        - return "Yes, it's a palindrome"
        - Else
        - return "No, it's not"


## Implement your solution in Python.

def is_palindrome(text):
    
    # Reverse the original text
    reversed_text = text[::-1]

    # Compare the original text with the reversed text
    if text == reversed_text:

        # If both are the same, it is a palindrome
        return "Yes, it's a palindrome"
    else:
        # If they are different, it is not a palindrome
        return "No, it's not"

    # for testing
print(is_palindrome("racecar"))
print(is_palindrome("hello"))
print(is_palindrome("A man a plan a canal Panama"))


## Test with examples like "racecar", "hello", and "A man a plan a canal Panama".
Yes, it's a palindrome
No, it's not
No, it's not


# Step 2 - Use AI to learn
## Now that your function works, use AI to go deeper:

You’ve got a clean, readable solution 👍
Let’s walk through it carefully and keep everything beginner-friendly.

---

## Time complexity

Let **n** be the length of the input string `text`.

* `text[::-1]` creates a reversed copy of the string → **O(n)**
* `text == reversed_text` compares characters one by one → **O(n)**

### Total time complexity

**O(n)**

This is already optimal for checking a palindrome.

---

## Space complexity

* `reversed_text` stores a new string of length **n**

### Space complexity

**O(n)**

---

## Edge cases you might miss

Since your function **does not ignore uppercase letters, spaces, or punctuation**, these cases matter:

1. **Uppercase letters**

   ```python
   "Racecar"  # Not a palindrome in your code
   ```

2. **Spaces**

   ```python
   "nurses run"  # Not a palindrome
   ```

3. **Punctuation**

   ```python
   "madam,"  # Not a palindrome
   ```

4. **Empty string**

   ```python
   ""  # Returns palindrome (usually acceptable)
   ```

5. **Single character**

   ```python
   "a"  # Palindrome
   ```

6. **Whitespace-only strings**

   ```python
   "   "  # Palindrome
   ```

7. **Unicode characters**

   ```python
   "あいいあ"  # Works fine
   ```

---

## Are there better approaches?

### 1. Two-pointer approach (more memory-efficient)

* One pointer starts at the beginning
* One pointer starts at the end
* Compare characters and move inward

**Time:** O(n)
**Space:** O(1)

This avoids creating a reversed string and can stop early if characters don’t match.

---

### 2. Early exit advantage

Your current approach always reverses the full string.
A two-pointer solution can exit as soon as a mismatch is found, which can be faster in practice.

---

### 3. Readability vs optimization

Your current solution is:

✅ Easy to read
✅ Easy to understand
✅ Correct
⚠️ Uses extra memory
⚠️ Strict about input format

For learning and many real-world cases, this is **perfectly fine**.

---

## Final verdict

* **Time complexity:** O(n) ✅
* **Space complexity:** O(n)
* **Code quality:** Clear and beginner-friendly
* **Best alternative:** Two-pointer method if you want better space usage


## Step 3 - Reflection
### What did you learn from solving it before asking AI?
I learned that i have to try solving every problems first without AI.

### How is your understanding different now?
I understand better now.

### Could you now write similar functions (e.g., reverse a string) without help?
Yes to an extent