import nltk
from nltk.stem import PorterStemmer, WordNetLemmatizer

# download (run once)
# nltk.download('wordnet')

words = ["running", "better", "studies"]

# Stemming
ps = PorterStemmer()
print("Stemming:")
for w in words:
    print(ps.stem(w))

# Lemmatization
lm = WordNetLemmatizer()
print("\nLemmatization:")
for w in words:
    print(lm.lemmatize(w))