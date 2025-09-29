import numpy as np

class VectorStore:
    def __init__(self):
        self.data = {} # vector data
        self.index = {} # vector index

    def add_vector(self, vector_id, vector):
        """
        Add a vector to the store.
        
        Args:
            vector_id (str): Unique identifier for the vector.
            vector (numpy.ndarray): The vector to be stored.
        """ 
        self.data[vector_id] = vector
        self.update_index(vector_id, vector)

    def get_vector(self, vector_id):
        """
        Retrieve a vector by its ID.
        
        Args:
            vector_id (str): Unique identifier for the vector.
        
        Returns:
            numpy.ndarray: The requested vector.
        """
        return self.data.get(vector_id)
    
    def update_index(self, vector_id, vector):
        """
        Update the indexing stucture of the vector store

        Args:
            vector_id (str or int): A unique id for the vector
            vector (numpy.ndarray): The vector data to be stored
        """

        for existing_id, existing_vector in self.data.items():
            similarity = np.dot(vector, existing_vector) / (np.linalg.norm(vector) * np.linalg.norm(existing_vector))
            if existing_id not in self.index:
                self.index[existing_id] = {}
            self.index[existing_id][vector_id] = similarity

    # Bruite force search for simplicity
    def find_similar_vectors(self, query_vector, num_results=5):
        """
        Find the most similar vectors to a given query vector.
        
        Args:
            query_vector (numpy.ndarray): The vector to compare against.
            num_results (int): Number of similar vectors to return.
        
        Returns:
            list: List of tuples containing vector IDs and their similarity scores.
        """
        similarities = {}
        for vector_id, vector in self.data.items():
            similarity = np.dot(query_vector, vector) / (np.linalg.norm(query_vector) * np.linalg.norm(vector))
            similarities[vector_id] = similarity
        
        sorted_similarities = sorted(similarities.items(), key=lambda item: item[1], reverse=True)
        return sorted_similarities[:num_results]
    
