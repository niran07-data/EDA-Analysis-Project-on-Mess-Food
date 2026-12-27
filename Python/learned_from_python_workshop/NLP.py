import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('wordnet')

text = "Natural Language Processing (NLP) is a field of artificial intelligence that enables computers to understand and process human language."
text = text.lower()
print("Original Text:", text)
tokens = word_tokenize(text)
print("Tokens:", tokens)
stop_words = set(stopwords.words('english'))
filtered_tokens = [word for word in tokens if word not in stop_words]
print("Filtered Tokens:", filtered_tokens)
stemming = nltk.PorterStemmer()
stemmed_tokens = [stemming.stem(word) for word in filtered_tokens]
print("Stemmed Tokens:", stemmed_tokens)
lemmatizer = nltk.WordNetLemmatizer()
lemmatized_tokens = [lemmatizer.lemmatize(word) for word in filtered_tokens]
print("Lemmatized Tokens:", lemmatized_tokens)
remove_punctuation = [word for word in filtered_tokens if word.isalnum()]
print("Tokens without Punctuation:", remove_punctuation)
