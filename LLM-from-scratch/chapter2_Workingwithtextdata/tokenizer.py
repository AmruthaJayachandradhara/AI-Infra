#Converting data into vector format - embeddings
#Example - Verdict by Edith Wharthon

import os
import requests #http requests library

#load the text file 
filepath = os.path.join(os.path.dirname(os.path.abspath(__file__)), "the-verdict.txt")

if not os.path.exists(filepath):
    url = "https://raw.githubusercontent.com/rasbt/LLMs-from-scratch/main/ch02/01_main-chapter-code/the-verdict.txt"
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    with open(filepath, "wb") as f:
        f.write(response.content)

with open(filepath, "r", encoding="utf-8") as f:
    raw_text = f.read()
print("Length of text", len(raw_text))
print(raw_text[:99])

#sample regular expression will split on whitespaces
import re
text = "Hello, how are you doing today? I hope you're having a great day!"
result = re.split(r'(\s)',text)
print (f"split spaces: {result}")

result = re.split(r'([,.]|\s)', text)
print(f"split punctuation and spaces: {result}")

# Strip whitespace from each item and then filter out any empty strings.
result = [item for item in result if item.strip()]
print(f"filter out any empty strings: {result}")

text_with_punctuation = "Hello, world. Is this-- a test?"
result = re.split(r'([,.:;?_!"()\']|--|\s)', text_with_punctuation )
result = [item.strip() for item in result if item.strip()]
print(f"Text with different types of punctuation: {result}")

#process the raw text from the file - Converted to tokens using regex
preprocessed= re.split(r'([,.?;:!"_()\']|--|\s)',raw_text)
preprocessed = [item.strip() for item in preprocessed if item.strip()]
print(f"preprocessed test: {preprocessed[:20]}")
print(f"Length of preprocessed text: {len(preprocessed)}")

#convert tokens into token ids
#remove dupliclates to assign unique id
all_words = sorted(set(preprocessed))
all_word_length = len(all_words)
print (f"Total unique words:{all_word_length}")

#token to integer mapping(key:value)
vocab ={token: integer for integer, token in enumerate(all_words)}
for i, item in enumerate(vocab.items()):
    print(item)
    if i > 20:
        break



#Putting it now all together into a tokenizer class
#encoder to decoder mapping class

class simpletokenizer:
    def __init__(self, vocab):
        self.str_to_itr = vocab
        self.itr_to_str = {i:s for s, i in vocab.items()}

    def encode(self,text):
        tokens = re.split(r'([,.?;:!"_()\']|--|\s)', text)
        tokens =[item.strip() for item in tokens if item.strip()]
        ids =[self.str_to_itr[s] for s in tokens]
        return ids
    def decode(self, ids):
        ref_text = " ".join([self.itr_to_str[i] for i in ids])
        ref_text = re.sub(r'\s+([.,/:;?!_()\'])',r'\1',ref_text)
        return ref_text

tokenizer = simpletokenizer(vocab)
ref_text =""""It's the last he painted, you know," 
           Mrs. Gisburn said with pardonable pride."""
ids=tokenizer.encode(ref_text)
print(f"Encoded text: {ids}")

print(f"Decoded text: {tokenizer.decode(ids)}")
print(f"Re-encoded text: {tokenizer.decode(tokenizer.encode(tokens))}")