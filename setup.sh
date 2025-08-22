#!/bin/bash

echo "🚀 Setting up Watsonx.ai Chatbot with RAG"
echo "=========================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip3."
    exit 1
fi

echo "✅ pip3 found: $(pip3 --version)"

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "📚 Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "🎉 Setup complete!"
echo ""
echo "Next steps:"
echo "1. Set your Watsonx.ai credentials:"
echo "   export IBM_CLOUD_API_KEY='your_api_key'"
echo "   export ML_SERVICE_URL='your_service_url'"
echo "   export WATSONX_PROJECT_ID='your_project_id'"
echo ""
echo "2. Test your setup:"
echo "   python test_watson.py"
echo ""
echo "3. Run the application:"
echo "   streamlit run app.py"
echo ""
echo "4. Open your browser to: http://localhost:8501"
echo ""
echo "📖 For more information, see README.md" 