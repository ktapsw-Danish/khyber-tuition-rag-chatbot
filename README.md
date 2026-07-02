# Capstone-04 — RAG Chatbot (Free, using Gemini instead of OpenAI)

Follow these steps in order. Don't skip the checks — each one confirms the
previous step actually worked before you move on.

## Step 1 — Check your Python version

Open a terminal (Command Prompt or PowerShell on Windows) and run:

```
python --version
```

If that fails, try:

```
py --version
```

You need **Python 3.9 or higher**. If you don't have Python, download it from
https://www.python.org/downloads/ — during install, tick "Add Python to PATH".

## Step 2 — Get your free Gemini API key

1. Go to https://aistudio.google.com/
2. Sign in with the Google account you already have
3. Click "Get API key" (usually top-left or in the sidebar)
4. Click "Create API key", pick "Create API key in new project" if asked
5. Copy the key somewhere safe — you'll paste it in Step 5

This is free — no credit card needed for the free tier.

## Step 3 — Open the project folder

Extract/place this whole `rag-chatbot` folder somewhere easy to find, e.g.
`Desktop/rag-chatbot`. Then open a terminal **inside that folder**:

```
cd path/to/rag-chatbot
```

## Step 4 — Create a virtual environment (keeps this project's packages separate)

```
python -m venv venv
```

Activate it:

- Windows (PowerShell): `venv\Scripts\Activate.ps1`
- Windows (cmd): `venv\Scripts\activate.bat`
- Mac/Linux: `source venv/bin/activate`

You'll know it worked because your terminal prompt will show `(venv)` at the start.

## Step 5 — Install the required packages (all free/open-source)

```
pip install -r requirements.txt
```

This installs Streamlit, LangChain, the Gemini integration, FAISS, and the
Excel/text loaders. This may take a few minutes the first time.

## Step 6 — Add your API key

Rename `.env.example` to `.env` (or create a new file called `.env`), then
open it and paste your key:

```
GOOGLE_API_KEY=your_actual_key_here
```

Save the file. Never share this file or commit it to GitHub — it's your
private key.

## Step 7 — Run the app

```
streamlit run app.py
```

Your browser should open automatically to `http://localhost:8501`. If not,
copy the URL shown in the terminal into your browser.

The first load will take a little longer — it's reading `company_info.txt`
and `products.xlsx`, chunking them, and building the FAISS index.

## Step 8 — Test it

Try questions like:
- "What courses does the academy offer?"
- "What is the refund policy?"
- "How much does the home tuition package cost?"
- "What is the capital of France?" → should say "I don't know" (this proves
  it's only using your data, which is a required feature)

## Step 9 — Swap in your real data

Replace `data/company_info.txt` and `data/products.xlsx` with your actual
company's files (keep the same filenames, or update the paths in `rag.py`).
Restart the app (`Ctrl+C` in the terminal, then `streamlit run app.py` again)
so it re-reads the new data.

## Step 10 — Submission

Per the assignment: take a screenshot of your working chatbot, post it on
LinkedIn with a short caption about what you built, and submit the LinkedIn
post link on the Datacrumbs LMS.

## Troubleshooting

- **"ModuleNotFoundError"** → your venv isn't activated, or Step 5 didn't
  finish. Re-activate and re-run `pip install -r requirements.txt`.
- **"API key not valid"** → double check you copied the whole key into `.env`
  with no extra spaces, and that the file is named exactly `.env`.
- **UnstructuredExcelLoader errors on Windows** → run
  `pip install "unstructured[xlsx]"` to pull in the Excel-specific extras.
- **Answers seem to ignore your data** → make sure you restarted the app
  after changing files in `data/`, since data loads once at startup.
