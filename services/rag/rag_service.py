# Document Loader
from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_community.vectorstores import FAISS
from langchain_core.document_loaders import BaseLoader
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.output_parsers import StrOutputParser

from config import embedding_generator, llm

# from config import embedding_generator, llm

class DocumentLoader:
    def __init__(
        self, path,
        chunk_size: int | None = 1000,
        chunk_overlap: int | None = 150,
        document_loader: type[TextLoader] | type[PyPDFLoader] = TextLoader
    ):
        self.path = path
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.document_loader = document_loader

    def load_document(self):
        if not self.path:
            raise FileNotFoundError("File Path Not Fount")

        loader = self.document_loader(self.path)
        return loader.load()

    def create_chunks(self, document, chunk_size: int | None = None, chunk_overlap: int | None = None):
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size = chunk_size or self.chunk_size,
            chunk_overlap = chunk_overlap or self.chunk_overlap
        )

        return text_splitter.split_documents(document)

# Vector Store
class Store:
    def __init__(self, name: str = "store1", path: str = "./vector_stores"):
        self.embedding = embedding_generator
        self.name = name
        self.path = Path(path) / name
        self.vector_store = self._load()

    def _load(self):
        if (self.path / "index.faiss").exists():
            return FAISS.load_local(
                str(self.path),
                self.embedding,
                allow_dangerous_deserialization=True
            )
        return None


    def add(self, documents):
        if self.vector_store is None:
            self.vector_store = FAISS.from_documents(
                documents, self.embedding
            )
        else:
            self.vector_store.add_documents(documents)

        self.save()
        return "Added successfully"

    def save(self):
        self.path.mkdir(parents=True, exist_ok=True)

        if self.vector_store is None:
            raise ValueError("vector_store not initialized")

        self.vector_store.save_local(str(self.path))

    def similarity_search(self, query, k = 3):
        if not self.vector_store:
            raise ValueError("vector_store not initialized")

        return self.vector_store.similarity_search(query, k=k)

    def retreiver(self, k=3):
        if not self.vector_store:
            raise ValueError("vector_store not initialized")

        return self.vector_store.as_retriever(search_type="similarity", k=k)

# RagChain
class RagChain:
    def __init__(self, vector_store: Store, retreival_chain = None):
        self.vector_store = vector_store
        self.llm = llm
        self.output_parser = StrOutputParser()
        self.retreival_chain = retreival_chain or self._create_retreival_chain()

    def _create_retreival_chain(self):
        template="""
        Answer the question asked by user strictly based on retreived context.
        Don't guess work, if retreived context is not relevent then don't fabricate random answers

        Context: {context}
        Question: {question}
        """

        prompt = ChatPromptTemplate.from_template(
            template=template
        )

        return prompt | self.llm | self.output_parser

    def get_relevent_docs(self, query, k = 3):
        if not self.vector_store:
            raise ValueError("vector_store not initialized")

        retreiver = self.vector_store.retreiver()
        return retreiver.invoke(query, k=k)

    def query(self, question):
        docs = self.get_relevent_docs(question)

        context = "/n/n".join([doc.page_content for doc in docs])

        return self.retreival_chain.ainvoke(
            {
                "context": context,
                "question": question
            }
        )

# RAG
class RAG:
    def __init__(self, doc_loader = DocumentLoader, vector_store = Store, rag_chain = RagChain):
        self.doc_loader = doc_loader
        self.vector_store = vector_store(name="booksummeries")
        self.rag_chain = rag_chain(self.vector_store)

    def create_book_embedding_store(self, file_path: str):
        # loaded_doc = DocumentLoader(file_path)
        loader = self.doc_loader(file_path, document_loader=PyPDFLoader)
        chunks = loader.create_chunks(loader.load_document())

        # Storing embeddings
        res = self.vector_store.add(chunks)
        print(f"Result: {res}")

    def query(self, question):
        return self.rag_chain.query(question)
