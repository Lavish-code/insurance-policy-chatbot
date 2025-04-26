import streamlit as st
import os
import time
from knowledge_base import KnowledgeBase
from conversation_manager import ConversationManager

# Page configuration
st.set_page_config(
    page_title="Insurance Policy Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply custom CSS
def apply_custom_css():
    st.markdown("""
        <style>
        .stApp {
            background-color: #f5f7f9;
        }
        .chat-message {
            padding: 1rem;
            border-radius: 0.5rem;
            margin-bottom: 1rem;
            display: flex;
            flex-direction: column;
        }
        .chat-message.user {
            background-color: #e6f3ff;
            border-left: 5px solid #2b86da;
        }
        .chat-message.assistant {
            background-color: #f0f2f6;
            border-left: 5px solid #9e9e9e;
        }
        .chat-message .message-content {
            display: flex;
            margin-top: 0.5rem;
        }
        .chat-message .avatar {
            width: 40px;
            height: 40px;
            border-radius: 50%;
            object-fit: cover;
            margin-right: 1rem;
        }
        .chat-message .message {
            flex-grow: 1;
        }
        .stButton button {
            background-color: #2b86da;
            color: white;
            border-radius: 0.5rem;
            padding: 0.5rem 1rem;
            border: none;
            font-weight: bold;
        }
        .feedback-buttons {
            display: flex;
            justify-content: flex-end;
            margin-top: 0.5rem;
        }
        .feedback-button {
            background-color: transparent;
            border: none;
            cursor: pointer;
            margin-left: 0.5rem;
        }
        </style>
    """, unsafe_allow_html=True)

# Initialize session state variables
def initialize_session_state():
    if "conversation_manager" not in st.session_state:
        st.session_state.conversation_manager = None
    
    if "knowledge_base" not in st.session_state:
        st.session_state.knowledge_base = None
    
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    
    if "processing_done" not in st.session_state:
        st.session_state.processing_done = False
    
    if "user_feedback" not in st.session_state:
        st.session_state.user_feedback = {}

# Function to get OpenAI API key
def get_openai_api_key():
    api_key = st.sidebar.text_input("Enter your OpenAI API Key:", type="password")
    return api_key

# Function to initialize the knowledge base and conversation manager
def initialize_components(api_key, uploaded_files=None):
    with st.spinner("Initializing the knowledge base..."):
        knowledge_base = KnowledgeBase(api_key)
        
        if uploaded_files:
            chunks = knowledge_base.process_documents(uploaded_files)
            st.sidebar.success(f"Processed {len(chunks)} chunks from your documents!")
        else:
            chunks = knowledge_base.add_sample_documents()
            st.sidebar.info("Using sample insurance documents. Upload your own documents for customized responses.")
        
        st.session_state.knowledge_base = knowledge_base
    
    with st.spinner("Setting up the conversation engine..."):
        conversation_manager = ConversationManager(knowledge_base.vectorstore, api_key)
        st.session_state.conversation_manager = conversation_manager
    
    st.session_state.processing_done = True
    
    # Add initial welcome message
    if not st.session_state.chat_history:
        welcome_message = {
            "role": "assistant",
            "content": "Hello! I'm your Insurance Policy Assistant. How can I help you today? You can ask me questions about our different insurance policies, coverage options, premiums, and claim processes."
        }
        st.session_state.chat_history.append(welcome_message)

# Function to handle conversation
def handle_user_input(user_question):
    # Add user message to chat history
    st.session_state.chat_history.append({
        "role": "user",
        "content": user_question
    })
    
    # Display user message and "thinking" animation
    with st.chat_message("user"):
        st.write(user_question)
    
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        message_placeholder.write("Thinking...")
        
        # Process the user question with the conversation manager
        response = st.session_state.conversation_manager.process_query(user_question)
        
        # Simulate typing with a delay
        full_response = ""
        for chunk in response["answer"].split():
            full_response += chunk + " "
            time.sleep(0.01)  # Adjust the delay as needed
            message_placeholder.write(full_response)
        
        # Add feedback options
        st.session_state.user_feedback[len(st.session_state.chat_history)] = None
    
    # Add assistant response to chat history
    st.session_state.chat_history.append({
        "role": "assistant",
        "content": response["answer"],
        "metadata": {
            "escalate": response.get("escalate", False),
            "low_confidence": response.get("low_confidence", False)
        }
    })

# Function to render the chat messages
def render_chat_messages():
    for i, message in enumerate(st.session_state.chat_history):
        with st.chat_message(message["role"]):
            st.write(message["content"])
            
            # Add feedback buttons to assistant messages
            if message["role"] == "assistant" and i in st.session_state.user_feedback:
                col1, col2, col3 = st.columns([0.9, 0.05, 0.05])
                with col2:
                    thumbs_up = st.button("👍", key=f"thumbs_up_{i}")
                    if thumbs_up:
                        st.session_state.user_feedback[i] = "positive"
                        st.rerun()
                with col3:
                    thumbs_down = st.button("👎", key=f"thumbs_down_{i}")
                    if thumbs_down:
                        st.session_state.user_feedback[i] = "negative"
                        st.rerun()
                
                # Show message after feedback is given
                if st.session_state.user_feedback[i] == "positive":
                    st.success("Thank you for your feedback! We're glad this was helpful.")
                elif st.session_state.user_feedback[i] == "negative":
                    st.error("We're sorry this wasn't helpful. Your feedback helps us improve.")
                    st.button("Contact Human Agent", key=f"contact_agent_{i}")

# Main function
def main():
    apply_custom_css()
    initialize_session_state()
    
    # Header section
    st.title("🤖 Insurance Policy Information Chatbot")
    st.markdown("""
    Welcome to our AI-powered insurance assistant! Ask questions about our policies, coverage options, 
    premiums, or claim processes and get instant answers.
    """)
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("Configuration")
        api_key = get_openai_api_key()
        
        st.header("Knowledge Base")
        uploaded_files = st.file_uploader("Upload Insurance Policy PDFs", accept_multiple_files=True, type=["pdf"])
        
        if api_key:
            if not st.session_state.processing_done:
                if st.button("Initialize with Sample Data"):
                    initialize_components(api_key)
                
                if uploaded_files and st.button("Process Uploaded Documents"):
                    initialize_components(api_key, uploaded_files)
        else:
            st.warning("Please enter an OpenAI API key to continue.")
        
        # Contact human agent button
        st.header("Need More Help?")
        if st.button("Contact Human Agent"):
            st.session_state.chat_history.append({
                "role": "user",
                "content": "I'd like to speak with a human agent."
            })
            st.session_state.chat_history.append({
                "role": "assistant",
                "content": "Connecting you with a human agent. Please call our customer service at 1-800-INS-HELP or wait for a callback within 24 hours.",
                "metadata": {"escalate": True}
            })
            st.rerun()
        
        # Add information about the chatbot
        st.header("About this Chatbot")
        st.markdown("""
        This AI-powered chatbot can answer questions about:
        - Health Insurance
        - Auto Insurance
        - Home Insurance
        - Life Insurance
        - Premium Calculations
        - Claims Processes
        
        For complex questions or personal policy information, 
        please contact a human agent.
        """)
    
    # Main chat interface
    st.header("Chat with your Insurance Assistant")
    
    # Chat container
    chat_container = st.container()
    with chat_container:
        render_chat_messages()
    
    # Chat input
    if st.session_state.processing_done:
        if user_question := st.chat_input("Ask a question about insurance policies..."):
            handle_user_input(user_question)
            st.rerun()
    else:
        st.info("Please initialize the chatbot using the sidebar options.")

if __name__ == "__main__":
    main()