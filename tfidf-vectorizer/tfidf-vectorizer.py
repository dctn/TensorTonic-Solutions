import math
from collections import Counter
import numpy as np

def tfidf_vectorizer(documents: list[str]) -> dict:
    """
    Returns a dictionary with tfidf_matrix and vocabulary.
    """
    # Write code here
    def term_fequency(doc,word):
        counter = Counter(doc.split(" "))
        if word in counter:
            count = counter[word]
        else:
            return 0
        return count / len(doc.split(" "))

    def inverse_doc_frequency(docs,word):
        docs_has_word = 0
        for doc in docs:
            if word in doc.split(" "):
                docs_has_word += 1
        return np.log(len(docs) / docs_has_word)

    tf_idf_result = {
        "tfidf_matrix":[],
        "vocabulary": []
    }
    tfidf_matrix = []
    tokens = [word for doc in documents for word in doc.split()]
    tokens = sorted(list(set(tokens)))
    for doc in documents:
        doc_tf_idf = []
        for word in tokens:
            tf = term_fequency(doc,word)
            idf = inverse_doc_frequency(documents,word)
            tf_idf = tf * idf

            doc_tf_idf.append(tf_idf)

        tf_idf_result['tfidf_matrix'].append(doc_tf_idf)
    tf_idf_result['vocabulary'] = tokens
    return tf_idf_result
    # print(tf(documents[0],"quick"))