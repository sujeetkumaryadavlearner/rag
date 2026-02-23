from abc import abstractmethod,ABC
from pypdf import PdfReader

class Extractor(ABC):
    @abstractmethod
    def extract(self):
        pass


class PdfExtractor(Extractor):
    def __init__(self,file):
        self.file=file
    
    def extract(self):
        reader=PdfReader(self.file)
        text=""
        for page in reader.pages:
            extracted=page.extract_text()
            if(extracted):
                text+=extracted
        
        return text

class ExtractorFactory:

    @staticmethod
    def get_extractor(type,file):
        if(type=="pdf"):
            return PdfExtractor(file)

class ExtractorService:
    def __init__(self,file,type):
        self.file=file
        self.type=type
    
    def extract(self):
        extractor=ExtractorFactory.get_extractor(self.type,self.file)
        text=extractor.extract()
        return text


