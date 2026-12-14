
# NLP - TEXT PREPROCESSING

import re

# 1. Sample Text

text = """
I LOVE Artificial Intelligence!
NLP is an interesting field of AI.
I am learning Natural Language Processing in Python.
"""

print("--- Original Text ---")
print(text)

# 2. Convert text to lowercase

lower_text = text.lower()

print("\n--- Lowercase Text ---")
print(lower_text)

# 3. Remove punctuation and special characters

clean_text = re.sub(r'[^a-zA-Z\s]', '', lower_text)

print("\n--- Cleaned Text ---")
print(clean_text)

# 4. Remove extra spaces

clean_text = re.sub(r'\s+', ' ', clean_text).strip()

print("\n--- Final Preprocessed Text ---")
print(clean_text)

# NLP - TEXT PREPROCESSING

import re

# 1. Sample Text

text = """
I LOVE Artificial Intelligence!
NLP is an interesting field of AI.
I am learning Natural Language Processing in Python.
"""

print("--- Original Text ---")
print(text)

# 2. Convert text to lowercase

lower_text = text.lower()

print("\n--- Lowercase Text ---")
print(lower_text)

# 3. Remove punctuation and special characters

clean_text = re.sub(r'[^a-zA-Z\s]', '', lower_text)

print("\n--- Cleaned Text ---")
print(clean_text)

# 4. Remove extra spaces

clean_text = re.sub(r'\s+', ' ', clean_text).strip()

print("\n--- Final Preprocessed Text ---")
print(clean_text)
