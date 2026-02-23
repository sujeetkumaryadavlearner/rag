from abc import ABC, abstractmethod
from langchain_text_splitters import RecursiveCharacterTextSplitter


class Chunker(ABC):
    @abstractmethod
    def chunk(self):
        pass


class TextChunker(Chunker):
    def __init__(self, text, chunk_size=500, chunk_overlap=50):
        self.text = text
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def chunk(self):
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap
        )
        chunks = splitter.split_text(self.text)
        return chunks


class ChunkerFactory:

    @staticmethod
    def get_chunker(type, text):
        if type == "recursive":
            return TextChunker(text)

        raise ValueError("Unsupported chunker type")


class ChunkerService:
    def __init__(self, text, type="recursive"):
        self.text = text
        self.type = type

    def chunk(self):
        chunker = ChunkerFactory.get_chunker(self.type, self.text)
        chunks = chunker.chunk()
        return chunks