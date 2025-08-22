import streamlit as st
import os
import tempfile
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.indexes import VectorstoreIndexCreator
from langchain.chains import RetrievalQA
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.llms.base import LLM
from typing import Any, List, Optional
import requests
import json

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Watsonx.ai Chatbot with RAG",
    page_icon="🤖",
    layout="wide"
)

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Watsonx.ai credentials and configuration
WATSONX_CREDENTIALS = {
    "apikey": os.getenv("IBM_CLOUD_API_KEY", "your_ibm_cloud_api_key_here"),
    "url": os.getenv("ML_SERVICE_URL", "your_ml_service_url_here"),
    "project_id": os.getenv("WATSONX_PROJECT_ID", "your_watsonx_project_id_here")
}

# LLM configuration
LLM_CONFIG = {
    "model_id": "ibm/granite-3-8b-instruct",
    "max_new_tokens": 512,
    "min_new_tokens": 1,
    "temperature": 0.7,
    "repetition_penalty": 1.1
}

# Custom Watsonx LLM class
class WatsonxLLM(LLM):
    """Custom LLM class for Watsonx.ai integration"""
    
    credentials: dict
    model_id: str
    max_new_tokens: int
    min_new_tokens: int
    temperature: float
    repetition_penalty: float
    
    @property
    def _llm_type(self) -> str:
        return "watsonx"
    
    def _get_bearer_token(self) -> str:
        """Get Bearer token from IAM using API key"""
        try:
            headers = {
                "Content-Type": "application/x-www-form-urlencoded"
            }
            
            data = {
                "grant_type": "urn:ibm:params:oauth:grant-type:apikey",
                "apikey": self.credentials["apikey"]
            }
            
            response = requests.post(
                "https://iam.cloud.ibm.com/identity/token",
                headers=headers,
                data=data,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get("access_token", "")
            else:
                st.error(f"IAM Token Error: {response.status_code} - {response.text}")
                return ""
                
        except requests.exceptions.Timeout:
            st.error("IAM token request timed out. Please try again.")
            return ""
        except Exception as e:
            st.error(f"Error getting IAM token: {str(e)}")
            return ""
    
    def _call(self, prompt: str, stop: Optional[List[str]] = None) -> str:
        """Call the Watsonx.ai API"""
        try:
            # First, get the Bearer token
            bearer_token = self._get_bearer_token()
            if not bearer_token:
                return "Error: Failed to get authentication token"
            
            headers = {
                "Authorization": f"Bearer {bearer_token}",
                "Content-Type": "application/json"
            }
            
            data = {
                "input": prompt,
                "model_id": self.model_id,
                "parameters": {
                    "max_new_tokens": self.max_new_tokens,
                    "min_new_tokens": self.min_new_tokens,
                    "temperature": self.temperature,
                    "repetition_penalty": self.repetition_penalty
                },
                "project_id": self.credentials["project_id"]
            }
            
            # Use the correct API endpoint format from documentation
            response = requests.post(
                f"{self.credentials['url']}/ml/v1/text/generation?version=2024-05-31",
                headers=headers,
                json=data,
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get("results", [{}])[0].get("generated_text", "")
            else:
                st.error(f"API Error: {response.status_code} - {response.text}")
                return f"Error: API returned status {response.status_code} - {response.text}"
                
        except requests.exceptions.Timeout:
            st.error("Watsonx.ai API request timed out. Please try again.")
            return "Error: Request timed out. Please try again."
        except Exception as e:
            st.error(f"Error calling Watsonx.ai: {str(e)}")
            return f"Error: {str(e)}"
    
    def invoke(self, prompt: str, stop: Optional[List[str]] = None) -> str:
        """New invoke method for compatibility"""
        return self._call(prompt, stop)
    
    @property
    def _identifying_params(self) -> dict[str, Any]:
        """Get the identifying parameters."""
        return {
            "model_id": self.model_id,
            "max_new_tokens": self.max_new_tokens,
            "temperature": self.temperature
        }

@st.cache_resource
def load_pdf_and_create_index(pdf_file):
    """
    Load PDF document and create vector index using LangChain.
    Cached to prevent reloading on each rerun.
    """
    try:
        # Create a temporary file to process the uploaded PDF
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
            tmp_file.write(pdf_file.getvalue())
            tmp_file_path = tmp_file.name
        
        try:
            # Load PDF
            loader = PyPDFLoader(tmp_file_path)
            documents = loader.load()
            
            # Split documents into chunks
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200
            )
            split_docs = text_splitter.split_documents(documents)
            
            # Create embeddings and vector store
            embeddings = SentenceTransformerEmbeddings()
            
            # Create index using VectorstoreIndexCreator
            index_creator = VectorstoreIndexCreator(
                vectorstore_cls=Chroma,
                embedding=embeddings,
                vectorstore_kwargs={"persist_directory": "./chroma_db"}
            )
            
            index = index_creator.from_documents(split_docs)
            
            st.success(f"✅ PDF loaded and indexed successfully! ({len(split_docs)} chunks created)")
            return index
            
        finally:
            # Clean up temporary file
            if os.path.exists(tmp_file_path):
                os.unlink(tmp_file_path)
        
    except Exception as e:
        st.error(f"❌ Error loading PDF: {str(e)}")
        return None

def create_rag_chain(index):
    """
    Create a RetrievalQA chain using the vector index.
    """
    if index is None:
        return None
    
    try:
        # Create RetrievalQA chain
        qa_chain = RetrievalQA.from_chain_type(
            llm=get_llm(),
            chain_type="stuff",
            retriever=index.vectorstore.as_retriever(search_kwargs={"k": 3}),
            return_source_documents=True
        )
        return qa_chain
    except Exception as e:
        st.error(f"❌ Error creating RAG chain: {str(e)}")
        return None

def get_llm():
    """
    Initialize and return Watsonx LLM instance.
    """
    try:
        llm = WatsonxLLM(
            credentials=WATSONX_CREDENTIALS,
            model_id=LLM_CONFIG["model_id"],
            max_new_tokens=LLM_CONFIG["max_new_tokens"],
            min_new_tokens=LLM_CONFIG["min_new_tokens"],
            temperature=LLM_CONFIG["temperature"],
            repetition_penalty=LLM_CONFIG["repetition_penalty"]
        )
        return llm
    except Exception as e:
        st.error(f"❌ Error initializing LLM: {str(e)}")
        return None

def get_response(prompt, use_rag=True, qa_chain=None):
    """
    Get response from either the base LLM or RAG chain.
    """
    if use_rag and qa_chain:
        try:
            # Use RAG chain for context-aware responses
            result = qa_chain({"query": prompt})
            response = result["result"]
            
            # Add source information if available
            if "source_documents" in result and result["source_documents"]:
                sources = [doc.metadata.get("source", "Unknown") for doc in result["source_documents"]]
                response += f"\n\n**Sources:** {', '.join(set(sources))}"
            
            return response
        except Exception as e:
            st.error(f"❌ Error with RAG chain: {str(e)}")
            return "I encountered an error while processing your request with the RAG system."
    else:
        # Use base LLM
        llm = get_llm()
        if llm:
            try:
                return llm(prompt)
            except Exception as e:
                st.error(f"❌ Error with LLM: {str(e)}")
                return "I encountered an error while processing your request."
        else:
            return "LLM is not available. Please check your configuration."

# Main application
def main():
    st.title("🤖 Watsonx.ai Chatbot with Retrieval Augmented Generation (RAG)")
    st.markdown("---")
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # PDF file upload
        uploaded_file = st.file_uploader(
            "Upload PDF Document",
            type=['pdf'],
            help="Upload a PDF document to enable RAG functionality"
        )
        
        # RAG toggle
        use_rag = st.checkbox("Enable RAG", value=True, help="Use RAG for context-aware responses")
        
        # Model configuration
        st.subheader("Model Settings")
        temperature = st.slider("Temperature", 0.0, 1.0, LLM_CONFIG["temperature"], 0.1)
        max_tokens = st.slider("Max New Tokens", 100, 1000, LLM_CONFIG["max_new_tokens"], 50)
        
        # Update config
        LLM_CONFIG["temperature"] = temperature
        LLM_CONFIG["max_new_tokens"] = max_tokens
        
        # Credentials info
        st.subheader("🔑 Credentials")
        st.info("""
        Set these environment variables:
        - `IBM_CLOUD_API_KEY`: Your IBM Cloud API key
        - `ML_SERVICE_URL`: Your ML service URL
        - `WATSONX_PROJECT_ID`: Your Watsonx project ID
        """)
        
        # Check if credentials are set
        if (WATSONX_CREDENTIALS["apikey"] == "your_ibm_cloud_api_key_here" or
            WATSONX_CREDENTIALS["url"] == "your_ml_service_url_here" or
            WATSONX_CREDENTIALS["project_id"] == "your_watsonx_project_id_here"):
            st.warning("⚠️ Please set your Watsonx credentials in environment variables")
        
        # Model info
        st.subheader("🤖 Current Model")
        st.info(f"**Model:** {LLM_CONFIG['model_id']}")
        st.info(f"**Temperature:** {temperature}")
        st.info(f"**Max Tokens:** {max_tokens}")
    
    # Main chat area
    st.header("💬 Chat Interface")
    
    # Load PDF and create index if RAG is enabled
    qa_chain = None
    if use_rag:
        if uploaded_file is not None:
            # Load and index the PDF
            index = load_pdf_and_create_index(uploaded_file)
            if index:
                qa_chain = create_rag_chain(index)
        else:
            st.info("📄 Upload a PDF document to enable RAG functionality")
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask me anything..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Get and display assistant response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = get_response(prompt, use_rag, qa_chain)
                st.markdown(response)
        
        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": response})
    
    # Clear chat button
    if st.button("🗑️ Clear Chat History"):
        st.session_state.messages = []
        st.rerun()

if __name__ == "__main__":
    main() 