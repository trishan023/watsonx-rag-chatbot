# 🚀 Quick Setup Guide for Watsonx.ai Chatbot

## ⚠️ **Important: Plan Requirements**

**You need a Standard or Enterprise plan** - Lite plan has limited model access and won't work for chatbots as of August 2025.

## 📋 **Prerequisites**

- ✅ Python 3.8+
- ✅ IBM Cloud account
- ✅ Watsonx.ai Standard/Enterprise plan
- ✅ WML instance connected to your project

## 🔧 **Step-by-Step Setup**

### **1. Install Dependencies**
```bash
pip install -r requirements.txt
```

### **2. Set Environment Variables**
Create `.env` file:
```bash
IBM_CLOUD_API_KEY=your_ibm_cloud_api_key_here
ML_SERVICE_URL=your_ml_service_url_here
WATSONX_PROJECT_ID=your_watsonx_project_id_here
```

### **3. Test Your Setup**
```bash
python test_watson.py
```

### **4. Launch Your Chatbot**
```bash
streamlit run app.py
```

## 🔑 **Getting Credentials**

### **IBM Cloud API Key**
1. Go to [IBM Cloud Console](https://cloud.ibm.com/)
2. **Manage** → **Access (IAM)** → **API Keys**
3. Create new API key

### **Service URL & Project ID**
1. Go to [Watsonx.ai](https://watsonx.ai/)
2. Open your project
3. Copy Service URL and Project ID

## 🚨 **Common Issues & Solutions**

### **"Model not supported" Error**
- ✅ **Solution**: Upgrade to Standard/Enterprise plan
- ✅ **Then**: Deploy models in your WML instance

### **"Authentication failed" Error**
- ✅ **Solution**: Get fresh API key from IBM Cloud
- ✅ **Check**: API key has Watsonx.ai permissions

### **"WML instance not connected" Error**
- ✅ **Solution**: Connect WML instance in project settings
- ✅ **Check**: Project is on Watsonx platform

## 📱 **Access Your Chatbot**

- **Local**: `http://localhost:8501`
- **Features**: Chat, PDF upload, RAG, settings
- **Models**: Granite 3B/8B/13B variants

## 🎯 **Quick Test**

After setup, test with:
```bash
python test_watson.py
```

**Expected result**: ✅ API working, model responding

## 📖 **Full Documentation**

See `README.md` for comprehensive details.

---

**Your chatbot should work perfectly after following these steps!** 🎉 