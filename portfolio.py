import pandas as pd
import chromadb
import uuid

class portfolio:
    def __init__(self, file_path = "C://Users//faisal//Desktop//pythonprojectforcv//Cold_Email_tool//my_portfolio.csv"):
        self.file_path = file_path
        self.data = pd.read_csv(file_path)
        self.chroma_client = chromadb.PersistentClient('vector_store')
        self.collection = self.chroma_client.get_or_create_collection(name="portfolio")

    def load_portfolio(self):
        if not self.collection.count():
            for _, row in self.data.iterrows():
                self.collection.add(documents=row["Techstack"],
                                    metadatas={"links": row['Links']},
                                    ids=[str(uuid.uuid4())])

    def query_links(self, skils):
        return self.collection.query(query_texts=skils, n_results=2).get('metadatas', [])