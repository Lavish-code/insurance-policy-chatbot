from langchain.chat_models import ChatOpenAI
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from langchain.prompts import PromptTemplate
import re

class ConversationManager:
    def __init__(self, vectorstore, api_key):
        self.api_key = api_key
        self.vectorstore = vectorstore
        self.llm = None
        self.memory = None
        self.chain = None
        self.confidence_threshold = 0.7
        
        # Initialize components
        self._initialize_components()
    
    def _initialize_components(self):
        """Initialize the LLM, memory, and conversation chain"""
        # Initialize LLM
        self.llm = ChatOpenAI(
            openai_api_key=self.api_key,
            model_name="gpt-3.5-turbo",
            temperature=0.2
        )
        
        # Initialize memory
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )
        
        # Create custom prompt template for better insurance domain responses
        qa_template = """
        You are an AI assistant for an insurance company. Your role is to provide accurate and helpful information about insurance policies, coverage options, premiums, and claims processes.
        
        Use the following context from the insurance company's knowledge base to answer the question. If you don't know the answer or if the information is not in the context, politely say so and suggest contacting a human agent for more specific information.
        
        Context: {context}
        
        Chat History: {chat_history}
        
        Question: {question}
        
        When discussing coverage options, be specific about what is covered and any limitations or exclusions.
        When explaining the claims process, provide a step-by-step guide to help the customer understand what to do.
        When discussing premiums, explain the factors that affect the cost of insurance.
        
        Your response should be:
        1. Accurate and based on the provided context
        2. Clear and easy to understand
        3. Helpful and actionable
        4. Professional but friendly
        
        Answer:
        """
        
        qa_prompt = PromptTemplate(
            input_variables=["context", "question", "chat_history"],
            template=qa_template
        )
        
        # Initialize conversation chain
        self.chain = ConversationalRetrievalChain.from_llm(
            llm=self.llm,
            retriever=self.vectorstore.as_retriever(search_kwargs={"k": 3}),
            memory=self.memory,
            combine_docs_chain_kwargs={"prompt": qa_prompt}
        )
    
    def process_query(self, query):
        """Process user query and determine if it should be handled by the chatbot or escalated"""
        # Check if the query is about speaking with a human agent
        if self._is_human_agent_request(query):
            return {
                "answer": "I understand you'd like to speak with a human agent. Please call our customer service at 1-800-INS-HELP or click the 'Contact Human Agent' button below.",
                "escalate": True
            }
        
        # Check if the query is complex or outside the knowledge domain
        if self._is_complex_query(query):
            return {
                "answer": "This seems like a complex inquiry that might require personalized assistance. Would you like me to connect you with a human agent who can better address your specific situation?",
                "escalate": True
            }
        
        # Process the query with the conversation chain
        response = self.chain({"question": query})
        
        # Check if the response indicates low confidence
        if self._is_low_confidence_response(response["answer"]):
            response["answer"] += "\n\nWould you like me to connect you with a human agent for more detailed information?"
            return {
                "answer": response["answer"],
                "escalate": False,
                "low_confidence": True
            }
        
        return {
            "answer": response["answer"],
            "escalate": False,
            "low_confidence": False
        }
    
    def _is_human_agent_request(self, query):
        """Check if the user is requesting to speak with a human agent"""
        human_agent_keywords = [
            "human agent", "speak to a person", "talk to someone", "real person",
            "customer service", "representative", "speak with someone", "human assistance"
        ]
        
        return any(keyword in query.lower() for keyword in human_agent_keywords)
    
    def _is_complex_query(self, query):
        """Check if the query is complex and should be escalated"""
        # Complex queries often involve specific policy numbers, personal details,
        # claims status checks, or policy changes
        complex_patterns = [
            r"policy\s+number\s+[A-Z0-9\-]+",
            r"my\s+specific\s+policy",
            r"change\s+(my|the)\s+policy",
            r"cancel\s+(my|the)\s+policy",
            r"file\s+a\s+claim",
            r"claim\s+status",
            r"payment\s+(issue|problem|question)",
            r"billing\s+(issue|problem|question)"
        ]
        
        return any(re.search(pattern, query.lower()) for pattern in complex_patterns)
    
    def _is_low_confidence_response(self, response):
        """Check if the response indicates low confidence"""
        low_confidence_indicators = [
            "I don't have enough information",
            "I don't know the specific",
            "I don't have access to",
            "would need more details",
            "cannot provide specific",
            "don't have visibility into",
            "would require more information",
            "don't have the exact",
            "would need to consult"
        ]
        
        return any(indicator.lower() in response.lower() for indicator in low_confidence_indicators)