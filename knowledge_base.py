import os
import tempfile
from langchain.document_loaders import PyPDFLoader, DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import FAISS
from langchain.schema import Document

class KnowledgeBase:
    def __init__(self, api_key):
        self.api_key = api_key
        self.embeddings = OpenAIEmbeddings(openai_api_key=api_key)
        self.vectorstore = None
    
    def process_documents(self, uploaded_files):
        """Process uploaded PDF files and create a vector store"""
        # Create a temporary directory to save the uploaded files
        with tempfile.TemporaryDirectory() as temp_dir:
            # Save uploaded files to the temporary directory
            for uploaded_file in uploaded_files:
                file_path = os.path.join(temp_dir, uploaded_file.name)
                with open(file_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())
            
            # Load documents from the directory
            loader = DirectoryLoader(temp_dir, glob="**/*.pdf", loader_cls=PyPDFLoader)
            documents = loader.load()
            
            # Split documents into chunks
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200,
                length_function=len
            )
            chunks = text_splitter.split_documents(documents)
            
            # Create vectorstore
            self.vectorstore = FAISS.from_documents(chunks, self.embeddings)
            
            return chunks
    
    def add_sample_documents(self):
        """Add sample insurance policy information if no documents are uploaded"""
        # Sample insurance policy information
        sample_docs = [
            Document(
                page_content="""
                # Health Insurance Policy
                
                Our health insurance policy provides coverage for medical expenses, including hospitalization, 
                doctor visits, medications, and preventive care. We offer different plans with varying deductibles,
                co-pays, and out-of-pocket maximums.
                
                ## Coverage Options:
                - Basic Plan: Covers essential medical services with higher deductibles
                - Standard Plan: Comprehensive coverage with moderate deductibles
                - Premium Plan: Extensive coverage with lower deductibles and additional benefits
                
                ## Claim Process:
                1. Visit a healthcare provider within our network
                2. Present your insurance card
                3. Pay any applicable co-pay
                4. Submit any required documentation through our online portal
                5. Receive reimbursement for covered expenses
                """,
                metadata={"source": "sample_health_insurance.pdf"}
            ),
            Document(
                page_content="""
                # Auto Insurance Policy
                
                Our auto insurance policy provides protection against financial loss in the event of an accident
                or theft of your vehicle. Coverage includes liability, collision, comprehensive, and uninsured/underinsured
                motorist protection.
                
                ## Coverage Options:
                - Liability Only: Covers damage you cause to others
                - Collision: Covers damage to your vehicle from an accident
                - Comprehensive: Covers non-accident damage (theft, vandalism, natural disasters)
                - Full Coverage: Combines all coverage types for maximum protection
                
                ## Claim Process:
                1. Report the accident to the police if necessary
                2. Contact our claims department within 24 hours
                3. Provide all requested documentation, including photos of damage
                4. Schedule an inspection with an adjuster
                5. Receive claim settlement after approval
                """,
                metadata={"source": "sample_auto_insurance.pdf"}
            ),
            Document(
                page_content="""
                # Home Insurance Policy
                
                Our home insurance policy protects your home and belongings against damage or loss due to covered
                perils such as fire, theft, vandalism, and certain natural disasters. We also provide liability
                coverage for accidents that occur on your property.
                
                ## Coverage Options:
                - Standard Coverage: Protects the structure of your home and personal belongings
                - Extended Coverage: Includes additional protection for high-value items
                - Premium Coverage: Comprehensive protection with higher limits and fewer exclusions
                
                ## Claim Process:
                1. Document the damage with photos and videos
                2. Contact our claims department immediately
                3. Complete the claim form on our website or mobile app
                4. Meet with an adjuster for damage assessment
                5. Receive claim settlement after approval
                """,
                metadata={"source": "sample_home_insurance.pdf"}
            ),
            Document(
                page_content="""
                # Life Insurance Policy
                
                Our life insurance policy provides financial protection to your beneficiaries in the event of your
                death. We offer term life and whole life policies to meet different needs and financial situations.
                
                ## Coverage Options:
                - Term Life: Provides coverage for a specific period (10, 20, or 30 years)
                - Whole Life: Provides lifetime coverage with a cash value component
                - Universal Life: Flexible premiums and death benefits with a savings component
                
                ## Claim Process:
                1. Beneficiary must notify us of the policyholder's death
                2. Submit a certified death certificate and completed claim form
                3. Provide any additional requested documentation
                4. Choose payment method for the death benefit
                5. Receive payment after claim approval
                """,
                metadata={"source": "sample_life_insurance.pdf"}
            ),
            Document(
                page_content="""
                # Premium Calculation Factors
                
                Insurance premiums are calculated based on various risk factors specific to each type of insurance.
                
                ## Health Insurance Premium Factors:
                - Age
                - Medical history
                - Coverage level
                - Deductible amount
                - Geographic location
                
                ## Auto Insurance Premium Factors:
                - Driving record
                - Age and driving experience
                - Vehicle make, model, and year
                - Annual mileage
                - Credit score
                - Location
                
                ## Home Insurance Premium Factors:
                - Home value and rebuilding cost
                - Location and local crime rates
                - Construction type and age
                - Claims history
                - Proximity to fire station
                - Additional structures and features
                
                ## Life Insurance Premium Factors:
                - Age
                - Gender
                - Health status and medical history
                - Family medical history
                - Lifestyle (smoking, alcohol consumption)
                - Occupation and hobbies
                """,
                metadata={"source": "premium_calculation.pdf"}
            )
        ]
        
        # Create a vector store from the sample documents
        self.vectorstore = FAISS.from_documents(sample_docs, self.embeddings)
        
        return sample_docs