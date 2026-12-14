
import nltk

nltk.download('punkt_tab')

from nltk.tokenize import word_tokenize, sent_tokenize

text = "I love Natural Language Processing. NLP is a branch of AI."

# Word Tokenization

words = word_tokenize(text)

print("Word Tokens:")
print(words)

# Sentence Tokenization

sentences = sent_tokenize(text)

print("\nSentence Tokens:")
print(sentences)
