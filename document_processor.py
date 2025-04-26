import os
import streamlit as st
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
import tempfile

class DocumentProcessor:
    """Utility class for processing insurance policy documents"""
    
    def __init__(self):
        """Initialize the document processor"""
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len
        )
    
    def process_file(self, file_path):
        """Process a single PDF file and return chunks"""
        loader = PyPDFLoader(file_path)
        documents = loader.load()
        chunks = self.text_splitter.split_documents(documents)
        return chunks
    
    @staticmethod
    def save_uploaded_file(uploaded_file):
        """Save an uploaded file to a temporary location and return the path"""
        try:
            with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
                tmp_file.write(uploaded_file.getvalue())
                return tmp_file.name
        except Exception as e:
            st.error(f"Error saving uploaded file: {e}")
            return None
    
    def process_uploaded_files(self, uploaded_files):
        """Process multiple uploaded files and return all chunks"""
        all_chunks = []
        
        for uploaded_file in uploaded_files:
            temp_path = self.save_uploaded_file(uploaded_file)
            if temp_path:
                try:
                    chunks = self.process_file(temp_path)
                    all_chunks.extend(chunks)
                    os.unlink(temp_path)  # Delete the temporary file
                except Exception as e:
                    st.error(f"Error processing file {uploaded_file.name}: {e}")
        
        return all_chunks