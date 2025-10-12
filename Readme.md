# AI-Powered Insurance Policy Information Chatbot

This repository contains a Streamlit-based chatbot application that uses LLMs to answer questions about insurance policies based on a knowledge base of policy documents.

## Features

- **Natural Language Understanding**: Leverages LLMs to understand and respond to customer queries.
- **Knowledge Base Integration**: Processes insurance policy PDFs and retrieves relevant information
- **Conversation Management**: Tracks context and escalates complex queries to human agents
- **Feedback System**: Collects user feedback to improve responses
- **Streamlit UI**: Clean and simple user interface

## Prerequisites

- Python 3.8+
- OpenAI API key (for embeddings and LLM)

## Installation

1. Clone this repository:
   ```
   git clone https://github.com/Lavish-code/insurance-policy-chatbot.git
   cd insurance-policy-chatbot
   ```

2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

3. Set up your OpenAI API key:
   - Create a `.env` file in the project root
   - Add your OpenAI API key: `OPENAI_API_KEY=your-api-key-here`

## Usage

1. Run the Streamlit app:
   ```
   streamlit run app.py
   ```

2. Open your web browser and navigate to `http://localhost:8501`

3. Enter your OpenAI API key in the sidebar

4. Upload insurance policy PDFs or use the sample data

5. Start asking questions about insurance policies!

## Project Structure

- `app.py`: Main Streamlit application
- `knowledge_base.py`: Knowledge base integration module
- `conversation_manager.py`: Conversation handling and context management
- `document_processor.py`: Utility for processing PDF documents
- `sample_document_generator.py`: Generates sample insurance documents for testing

## Sample Questions

Here are some sample questions you can ask the chatbot:

- "What does the basic health insurance plan cover?"
- "How do I file a claim for auto insurance?"
- "What factors affect my home insurance premium?"
- "What's the difference between term life and whole life insurance?"
- "What is the deductible for the standard health plan?"

## Extending the Chatbot

### Adding New Insurance Types

1. Create new sample documents using the `InsuranceDocumentGenerator` class
2. Upload the documents through the UI or add them to the knowledge base

### Improving Response Quality

1. Adjust the prompts in the `ConversationManager` class
2. Modify the temperature parameter to control response creativity
3. Fine-tune the vector search parameters (`k` value) for better context retrieval

## License

This project is licensed under the MIT License - see the LICENSE file for details.
