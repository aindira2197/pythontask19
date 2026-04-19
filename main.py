class SearchRanking:
    def __init__(self, documents):
        self.documents = documents

    def calculate_rank(self, query):
        ranks = []
        for document in self.documents:
            rank = 0
            for word in query:
                if word in document:
                    rank += 1
            ranks.append(rank)
        return ranks

    def sort_documents(self, ranks):
        sorted_documents = []
        for i in range(len(ranks)):
            sorted_documents.append((ranks[i], self.documents[i]))
        sorted_documents.sort(key=lambda x: x[0], reverse=True)
        return sorted_documents

class Document:
    def __init__(self, id, text):
        self.id = id
        self.text = text

documents = [
    Document(1, "This is a sample document"),
    Document(2, "Another document with different text"),
    Document(3, "Document with similar text to the first one")
]

search_ranking = SearchRanking([document.text for document in documents])

query = ["sample", "document"]
ranks = search_ranking.calculate_rank(query)
sorted_documents = search_ranking.sort_documents(ranks)

for document in sorted_documents:
    for doc in documents:
        if doc.text == sorted_documents[sorted_documents.index(document)][1]:
            print(f"Document {doc.id}: {document[1]} - Rank: {document[0]}")

class AdvancedSearchRanking(SearchRanking):
    def calculate_rank(self, query):
        ranks = []
        for document in self.documents:
            rank = 0
            for word in query:
                if word in document:
                    rank += 1
                else:
                    for doc_word in document.split():
                        if doc_word.startswith(word):
                            rank += 0.5
            ranks.append(rank)
        return ranks

advanced_search_ranking = AdvancedSearchRanking([document.text for document in documents])
ranks = advanced_search_ranking.calculate_rank(query)
sorted_documents = advanced_search_ranking.sort_documents(ranks)

for document in sorted_documents:
    for doc in documents:
        if doc.text == sorted_documents[sorted_documents.index(document)][1]:
            print(f"Advanced Document {doc.id}: {document[1]} - Rank: {document[0]}")