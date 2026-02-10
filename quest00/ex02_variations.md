# Exercise 2: Strengthening Through Variations
# Objective: Extend your solution and practice independent problem-solving.
# 1. Modify your palindrome function to:
## Ignore spaces and punctuation.

## Be case-insensitive.

## Return the position where the string stops being a palindrome (if not one).

    # function declaration
    def is_palindrome(raw_text):

	# Convert the text to lowercase'A' and 'a' 
	    text = raw_text.lower()

    # Remove spaces and special characters, leave letters and numbers
    	cleaned_text = ""

    	for char in text:
    		
    # checks if character is a letter or number
        if char.isalnum():

    # check if characters are letters or numbers
        cleaned_text += char

	# Reverse the cleaned text
	    reversed_text = cleaned_text[::-1]

	# Compare the cleaned text with the reversed text
	    if cleaned_text == reversed_text:

            return "Yes, it's a palindrome"
    	else:
            return "No, it's not"

    print(is_palindrome("racecar"))
    print(is_palindrome("hello"))
    print(is_palindrome("A man a plan a canal Panama"))


## 2. After your first attempt, ask AI:

Nice improvement 👍 — you’re clearly thinking about **real-world inputs** now.
Let’s go through this carefully and cleanly.

---

## Did you miss anything?

### 1. **Indentation & structure issues (important)**

Your **logic is correct**, but the posted code has **indentation errors** that would break execution in Python:

* `def is_palindrome` should not be indented
* `if char.isalnum()` must be inside the `for` loop
* `cleaned_text += char` must be inside the `if`
* `print(...)` calls must be **outside** the function

These are formatting issues, not logic issues — but Python cares a lot about this.

---

### 2. **Logical coverage (what you handled well)**

You correctly handle:

✅ Uppercase vs lowercase
✅ Spaces
✅ Punctuation
✅ Numbers
✅ Mixed input (`"A man a plan a canal Panama"`)

So from a **functionality standpoint**, you didn’t miss any major cases.

---

## Can it be more efficient?

### Current time complexity

Let **n** be the length of `raw_text`.

1. `.lower()` → **O(n)**
2. Loop + `+=` string concatenation → **O(n²)** (important!)
3. Reverse string → **O(n)**
4. Comparison → **O(n)**

### Final time complexity

**O(n²)** due to repeated string concatenation.

---

## How to make it more efficient (minimal change)

### 1. Use a list instead of string concatenation

This alone improves time complexity to **O(n)**.

**Why?**
Strings are immutable in Python. Every `+=` creates a new string.

Better approach:

* Append characters to a list
* Join once at the end

---

### 2. Even better: avoid reversing entirely

Use a **two-pointer approach**:

* One pointer from the start
* One from the end
* Skip non-alphanumeric characters
* Compare as you go

**Time:** O(n)
**Space:** O(1)

This is the most optimal solution.

---

## Minor improvements you could consider

1. **Return `True / False` instead of strings**

   * More reusable in real programs

2. **Handle empty cleaned input explicitly**

   ```python
   "!!!" → palindrome?
   ```

   Usually acceptable, but worth defining.

3. **Use `casefold()` instead of `lower()`**

   * Better Unicode handling

---

## Verdict

### You did NOT miss anything important logically ✅

### Main issue: **performance due to string concatenation** ⚠️

### Easy fix → list + join

### Best solution → two pointers

You’re progressing exactly how a good programmer should:
**correct → clearer → more efficient**


## 3. Reflect on what AI added that you didn't consider initially.

The AI did'nt add anything to my code but said i could use simpler strings.