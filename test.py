from vector_store import VectorStore
import numpy as np

vector_store = VectorStore()


### Indexing pipeline --------
sentences = [
    "The cat sits on the mat.",
    "Dogs are great pets.",
    "I love programming in Python.",
    "The sun is shining today.",
    "Artificial Intelligence is the future."
]

sentence_vectors = {}
# manual bag-of-words tokenization for simplicity of example
vocabulary = set()
for sentence in sentences:
    tokens = sentence.lower().split()
    vocabulary.update(tokens)
word_to_idx = {word: i for i, word in enumerate(vocabulary)}    
# vectorization
for sentence in sentences:
    vector = np.zeros(len(vocabulary))
    tokens = sentence.lower().split()
    for token in tokens:
        vector[word_to_idx[token]] += 1
    
    sentence_vectors[sentence] = vector

for sentence, vector in sentence_vectors.items():
    vector_store.add_vector(sentence, vector)


### Search similarity --------
query_sentence = "Dogs are great pets."
for sentence, vector in sentence_vectors.items():
    print(f"Vector for '{sentence}': {vector}")

query_tokens = query_sentence.lower().split()
query_vector = np.zeros(len(vocabulary))
for token in query_tokens:
    query_vector[word_to_idx[token]] += 1

similar_sentences = vector_store.find_similar_vectors(query_vector, num_results=3)

print(f"Query Vector: {query_vector}")
for similar_sentence in similar_sentences:
    print(f"Similar Sentence: {similar_sentence[0]}, Similarity Score: {similar_sentence[1]: .4f}")