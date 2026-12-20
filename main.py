import nltk
from nltk import ne_chunk, pos_tag

from nltk.tokenize import word_tokenize
text = "Barack Obama was the 44th President of the United States and he lives in Washington."
words = word_tokenize(text)
pos_tags = pos_tag(words)
named_entities = ne_chunk(pos_tags)
print(named_entities)