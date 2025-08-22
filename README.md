# 🤖 Watsonx.ai Chatbot with Retrieval Augmented Generation (RAG)

A powerful Streamlit application that combines IBM Watsonx.ai LLM capabilities with Retrieval Augmented Generation (RAG) for context-aware conversations based on your documents.

## ✨ Features

- **💬 Interactive Chat Interface**: Clean, modern chat UI with message history
- **🧠 Watsonx.ai Integration**: Powered by IBM's Granite models (3B, 8B, 13B variants)
- **📚 RAG Capabilities**: Upload PDF documents and get context-aware responses
- **⚙️ Configurable Settings**: Adjust temperature, token limits, and other parameters
- **🔄 Session Management**: Persistent chat history during your session
- **📊 Real-time Processing**: Live document indexing and vector search
- **🔒 Secure**: No temporary files, proper cleanup, timeout handling

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- IBM Cloud account with Watsonx.ai access
- **Standard or Enterprise plan** (Lite plan has limited model access)
- PDF documents for RAG functionality

### Installation

1. **Clone or download this repository**
   ```bash
   git clone <your-repo-url>
   cd watsonx-chatbot
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   Create a `.env` file in the project directory:
   ```bash
   IBM_CLOUD_API_KEY=your_ibm_cloud_api_key_here
   ML_SERVICE_URL=your_ml_service_url_here
   WATSONX_PROJECT_ID=your_watsonx_project_id_here
   ```
   
   Or set them directly in your shell:
   ```bash
   export IBM_CLOUD_API_KEY="your_api_key"
   export ML_SERVICE_URL="your_service_url"
   export WATSONX_PROJECT_ID="your_project_id"
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Open your browser**
   Navigate to `http://localhost:8501`

## 🔑 Getting Your Watsonx.ai Credentials

### 1. IBM Cloud API Key
1. Go to [IBM Cloud Console](https://cloud.ibm.com/)
2. Navigate to **Manage** → **Access (IAM)** → **API Keys**
3. Click **Create an IBM Cloud API key**
4. Copy the generated API key

### 2. ML Service URL
1. In IBM Cloud, go to **Watsonx.ai** service
2. Copy the **Service URL** from the service credentials

### 3. Project ID
1. In Watsonx.ai, go to **Projects**
2. Select or create a project
3. Copy the **Project ID** from the project details

### 4. Plan Requirements
- **Lite Plan**: Limited model access (not recommended for chatbots)
- **Standard Plan**: Full access to Granite models and other foundation models
- **Enterprise Plan**: Advanced features and higher rate limits

## 📖 Usage Guide

### Basic Chat
1. **Start a conversation**: Type your question in the chat input
2. **View responses**: The assistant will respond using the Watsonx.ai LLM
3. **Chat history**: All conversations are saved in the session

### RAG with PDF Documents
1. **Upload PDF**: Use the file uploader in the sidebar
2. **Enable RAG**: Make sure the RAG checkbox is enabled
3. **Ask questions**: The chatbot will now provide context-aware responses based on your document
4. **View sources**: Responses include source document information

### Configuration Options
- **Temperature**: Control response creativity (0.0 = focused, 1.0 = creative)
- **Max Tokens**: Limit response length
- **RAG Toggle**: Enable/disable document-based responses

## 🏗️ Architecture

```
User Input → Streamlit Interface → RAG Chain (if enabled) → Watsonx.ai LLM → Response
                    ↓
            PDF Document → Vector Index → Chroma DB
```

### Components
- **Streamlit**: Web interface and session management
- **LangChain**: Document processing and RAG implementation
- **Chroma DB**: Vector database for document embeddings
- **Sentence Transformers**: Text embedding generation
- **Custom WatsonxLLM**: LLM backend for Watsonx.ai integration

## 🔧 Configuration

### Model Settings
- **Default Model**: `ibm/granite-3-8b-instruct`
- **Alternative Models**: 
  - `ibm/granite-3-2b-instruct` (faster, smaller)
  - `ibm/granite-13b-instruct-v2` (higher quality, slower)
- **Default Temperature**: 0.7
- **Default Max Tokens**: 512
- **Repetition Penalty**: 1.1

### RAG Settings
- **Chunk Size**: 1000 characters
- **Chunk Overlap**: 200 characters
- **Retrieval Count**: 3 most relevant chunks

## 🐛 Troubleshooting

### Common Issues

1. **"Model not supported" error**
   - Ensure you have **Standard or Enterprise plan**
   - Check that models are deployed in your WML instance
   - Verify the model ID in your configuration

2. **"LLM is not available"**
   - Check your Watsonx.ai credentials
   - Verify environment variables are set correctly
   - Ensure you have access to the specified model

3. **PDF loading errors**
   - Verify the PDF file is not corrupted
   - Check file permissions
   - Ensure the file is a valid PDF

4. **Authentication errors (401/403)**
   - Verify your API key is valid and not expired
   - Check that your project is on the Watsonx platform
   - Ensure WML instance is properly connected

### Performance Tips
- Use `st.cache_resource` for PDF processing (already implemented)
- Keep PDF documents under 50MB for optimal performance
- Use SSD storage for faster vector operations
- Monitor your API usage and rate limits

## 📁 Project Structure

```
watsonx-chatbot/
├── app.py              # Main application file
├── requirements.txt    # Python dependencies
├── README.md          # This file
├── SETUP_GUIDE.md     # Quick setup guide
├── .env               # Environment variables (create this)
├── .gitignore         # Git ignore file
└── chroma_db/         # Vector database (auto-created)
```

## 🔧 Setup Scripts

### Unix/Mac
```bash
chmod +x setup.sh
./setup.sh
```

### Windows
```bash
setup.bat
```

## 🚀 Deployment

### Local Development
```bash
streamlit run app.py
```

### Production Deployment
- Use Streamlit Cloud or similar services
- Set environment variables in your deployment platform
- Monitor API usage and costs
- Consider using a production database instead of Chroma DB

## 🤝 Contributing

Feel free to submit issues, feature requests, or pull requests to improve this application.

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- IBM Watsonx.ai for LLM capabilities
- LangChain for RAG implementation
- Streamlit for the web interface framework
- Chroma DB for vector storage

## 📞 Support

If you encounter issues:
1. Check the troubleshooting section above
2. Verify your Watsonx.ai plan and model access
3. Ensure all environment variables are set correctly
4. Check the IBM Cloud documentation for service status

---

**Happy chatting! 🎉** # watsonx-rag-chatbot
