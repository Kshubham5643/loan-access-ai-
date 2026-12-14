# Loan Approval Prediction - Professional Version (Render Ready)

## Files needed
- app.py
- requirements.txt

## Deploy on Render (Recommended)

1. Create free account on https://render.com
2. Click **New +** → **Web Service**
3. Connect your GitHub repository (upload app.py + requirements.txt first)
4. Fill these settings:

   - **Name**: loan-approval-ai (or any name)
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0 --server.headless true`

5. Click **Create Web Service**
6. Wait 2–3 minutes. You will get a live link like:
   `https://loan-approval-ai.onrender.com`

This link works on phone and computer permanently (as long as the free service is running).

## Notes
- This version hides most Streamlit branding
- Clean professional design
- Same 4 inputs used in your Orange project
