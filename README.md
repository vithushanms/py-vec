# py-vec: Simple Vector Store

A pet project to explore what's under the hood of a simple vector store implementation.

## Overview

This project implements a basic vector store from scratch to understand the fundamental concepts behind vector databases and similarity search. It's designed as a learning tool to demystify how vector stores work at their core.

## What's Inside

### Core Components

- **`VectorStore`** - A simple in-memory vector database that stores vectors and provides similarity search
- **Bag-of-Words Vectorization** - Manual implementation of text-to-vector conversion for educational purposes
- **Cosine Similarity Search** - Brute force similarity calculation using dot product and vector norms

### Key Features

- ✨ **Simple API** - Easy to understand methods for adding and searching vectors
- 🔍 **Similarity Search** - Find the most similar vectors using cosine similarity
- 📚 **Educational Focus** - Clear, readable code with comments explaining each step
- 🚀 **No External ML Libraries** - Built with just NumPy to show the core concepts

## How It Works

### 1. Text Vectorization
The project uses a simple bag-of-words approach:
- Build a vocabulary from all sentences
- Create vectors where each dimension represents a word
- Count word occurrences to populate the vector

```python
# Example: "Dogs are great" → [0, 1, 1, 1, 0, ...] 
#          vocabulary:      [cat, dogs, are, great, python, ...]
```

### 2. Vector Storage
Vectors are stored in a simple dictionary structure with:
- **Data store**: Maps IDs to vectors
- **Index**: Pre-computed similarity relationships (though currently unused in search)

### 3. Similarity Search
Uses cosine similarity to find related vectors:
```
similarity = (A · B) / (||A|| × ||B||)
```

## Installation

### Option 1: Using Poetry (Recommended)
```bash
# Clone the repository
git clone <repository-url>
cd py-vec

# Install dependencies
poetry install

# Activate the environment
poetry shell
```

### Option 2: Using Conda
```bash
# Create environment from file
conda env create -f environment.yml

# Activate environment
conda activate py-vec

# Install poetry and dependencies
poetry install
```

### Option 3: Using pip
```bash
# Install dependencies directly
pip install numpy>=2.3.3
```

## Usage

Run the example:
```bash
python test.py
```

### Example Output
```
Vector for 'The cat sits on the mat.': [1. 1. 1. 1. 1. 1. 0. 0. ...]
Vector for 'Dogs are great pets.': [0. 0. 0. 0. 0. 0. 1. 1. ...]
...
Query Vector: [0. 0. 0. 0. 0. 0. 1. 1. 1. 1. 0. 0. 0. 0.]
Similar Sentence: Dogs are great pets., Similarity Score:  1.0000
Similar Sentence: I love programming in Python., Similarity Score:  0.0000
Similar Sentence: The cat sits on the mat., Similarity Score:  0.0000
```

### Basic API Usage

```python
from vector_store import VectorStore
import numpy as np

# Create a vector store
store = VectorStore()

# Add some vectors
store.add_vector("doc1", np.array([1, 2, 3]))
store.add_vector("doc2", np.array([4, 5, 6]))

# Search for similar vectors
query = np.array([1, 2, 2])
results = store.find_similar_vectors(query, num_results=2)

# Results: [('doc1', similarity_score), ('doc2', similarity_score)]
```

## Project Structure

```
py-vec/
├── vector_store.py      # Main VectorStore implementation
├── test.py             # Example usage and demo
├── pyproject.toml      # Poetry dependencies
├── environment.yml     # Conda environment
├── poetry.lock         # Locked dependencies
├── LICENSE            # MIT License
└── README.md          # This file
```

## Educational Goals

This project demonstrates:

1. **Vector Representation** - How text can be converted to numerical vectors
2. **Similarity Metrics** - How cosine similarity works in practice
3. **Vector Storage** - Simple approaches to storing and indexing vectors
4. **Search Algorithms** - Brute force similarity search implementation
5. **Trade-offs** - Understanding performance vs. simplicity

## Limitations (By Design)

- **Brute Force Search** - O(n) complexity, not suitable for large datasets
- **In-Memory Storage** - No persistence, data lost when program ends
- **Simple Vectorization** - Basic bag-of-words, no semantic understanding
- **No Optimization** - No approximate nearest neighbor algorithms

## Next Steps

To extend this project, consider implementing:

- [ ] Approximate Nearest Neighbor (ANN) algorithms
- [ ] Persistent storage (SQLite, files)
- [ ] Better vectorization (TF-IDF, embeddings)
- [ ] Vector indexing structures (LSH, trees)
- [ ] Batch operations and performance optimizations

## Dependencies

- **Python**: 3.11+
- **NumPy**: 2.3.3+ (for vector operations)

## License

MIT License - see LICENSE file for details.

## Contributing

This is a learning project! Feel free to:
- Experiment with the code
- Add new features
- Improve documentation
- Share your own implementations

---

*Built with ❤️ for learning and understanding vector stores* 