✨ Gemini Flash AI Assistant
This project is a powerful, multi-purpose chatbot that leverages the Gemini Flash model to perform a variety of tasks, including extracting information from documents and engaging in natural, context-aware conversations. It combines the structured data processing of an invoice extractor with the flexibility of a modern AI assistant.

✨ Features
Document Intelligence: Automatically reads and processes PDF documents to extract key information.

Intelligent Chat: Answers questions about document details (e.g., total amount, vendor, date) using a conversational interface.

Multi-Modal Interaction: Seamlessly processes and responds to both text and image inputs.

Context-Aware Responses: Utilizes a Retrieval Augmented Generation (RAG) system to ensure answers are grounded in the content of the provided documents.

Simple UI: A user-friendly interface built with Streamlit for easy uploading and interaction.

💻 Technologies Used
Python: The core programming language for the backend logic.

Streamlit: For creating the interactive web application interface.

Google Gemini API: The powerful LLM that drives the conversational and multi-modal AI.

LangChain: Framework for building the RAG and conversational pipelines.

PyPDF2: For extracting text from PDF documents.

FAISS: For efficient similarity search and vector storage.

python-dotenv: To securely manage API keys and environment variables.

🚀 Installation & Setup
Clone the repository:

git clone [https://github.com/Pranshu51/Invoice-extractor-Chatbot.git](https://github.com/Pranshu51/Invoice-extractor-Chatbot.git)
cd Invoice-extractor-Chatbot

Create a virtual environment:

python -m venv venv

Activate the virtual environment:

Windows:

.\venv\Scripts\activate

macOS/Linux:

source venv/bin/activate

Install the required packages:

pip install -r requirements.txt

(Note: You will need to create a requirements.txt file from your project's dependencies, e.g., pip freeze > requirements.txt).

Set up your Google API Key:

Create a .env file in the root directory of your project.

Add your Google API key to the file in the following format:

GOOGLE_API_KEY="your_api_key_here"

▶️ Usage
Run the Streamlit app:

streamlit run app.py

Your browser will open automatically, displaying the application.

Upload your PDF documents and click "Process."

Type your questions into the chat box to get started!
