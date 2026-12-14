# Loan Approval Prediction - Streamlit App

This is the deployable version of the Loan Approval Prediction system for your Class XII AI project.

## Files

- `app.py` → Main Streamlit application
- `requirements.txt` → Required packages

## How to Deploy (Recommended: Streamlit Cloud)

### Method 1: Streamlit Community Cloud (Easiest & Free)

1. Create a free account on GitHub (if you don’t have one)
2. Create a new repository (example name: `loan-approval-prediction`)
3. Upload these 2 files into the repository:
   - `app.py`
   - `requirements.txt`
4. Go to → https://share.streamlit.io
5. Login with your GitHub account
6. Click **New app**
7. Select your repository, branch (main), and file `app.py`
8. Click **Deploy**
9. After 1–2 minutes you will get a public link like:
   `https://your-app-name.streamlit.app`

This link will work on **phone, computer, anywhere** without needing your computer to be on.

### Method 2: Deploy on Render

1. Create account on https://render.com
2. Create a new **Web Service**
3. Connect your GitHub repository
4. Settings:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`
5. Deploy

## How to Run Locally (for testing)

```bash
pip install streamlit
streamlit run app.py
```

Then open the local link shown in the terminal.

## Features

- Clean mobile-friendly interface
- Inputs: Income, Credit History, Employment, Loan Amount
- Instant Yes / No prediction
- Confidence level
- Suitable for project viva & demonstration

## Project Note

This Streamlit app acts as the **user access interface** of the project.  
The actual model was built and tested in **Orange Data Mining** using Logistic Regression.
