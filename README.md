# AI-Powered Data Analyst Agent

A beginner-friendly Python project that lets you upload CSV/Excel datasets, inspect data quality, calculate basic statistics, create charts, and ask questions using Google Gemini AI.

## Features

- Upload CSV, XLSX, and XLS files.
- Dataset overview: rows, columns, missing cells, duplicate rows.
- Column-level summary and numeric statistics.
- Bar, line, scatter, and histogram charts.
- Basic natural-language question matching with local Python analysis.
- Gemini AI-powered natural-language explanations.
- Automatic local analysis when Gemini AI is unavailable.

## 1. Requirements

- Python 3.10 or newer.
- VS Code (recommended).
- Google Gemini API key.

## 2. Open the project

Extract the ZIP file, open the `AI_Data_Analyst_Agent` folder in VS Code, then open Terminal.

## 3. Create and activate a virtual environment

Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m streamlit run app.py
```

## 4. Install libraries

```bash
python -m pip install -r requirements.txt
```

## 5. Configure Gemini AI

1. Visit Google AI Studio: https://aistudio.google.com/apikey
2. Sign in with your Google account.
3. Create a Gemini API key.
4. Copy `.env.example` to a new file named `.env`.
5. Open `.env` and add your API key.

Example:

```env
GEMINI_API_KEY=your_actual_gemini_api_key
```

Keep `.env` private. Never upload it to GitHub or share your API key.

## 6. Run the application

```bash
streamlit run app.py
```

The application opens in your browser.

A sample sales dataset loads automatically if no uploaded dataset is available.

You can use local analysis without an API key. Gemini AI provides additional natural-language explanations when configured correctly.

## 7. Example questions

Try asking:

- What is the average sales?
- Which product has the highest revenue?
- What is the total revenue?
- Summarize this dataset.
- What are the important business insights?
- Give recommendations to increase sales.

## Project Structure

```text
AI_Data_Analyst_Agent/
│
├── app.py
├── gemini_helper.py
├── data_analyzer.py
├── visualization.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
│
├── sample_data/
│   └── sales_data.csv
│
└── uploads/
```

## Notes

- The local question-answering feature supports common requests such as average, total, highest, lowest, missing values, duplicates, and dataset summary.
- Gemini receives a compact dataset profile and a small sample of rows along with the local analysis result.
- Gemini model availability, API quotas, and pricing can change. Check Google AI Studio for current access.
- Review AI-generated explanations before using them for business decisions.
- Never expose your API key in public repositories.
 
## Technologies Used

- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- Matplotlib
- Google Gemini AI
- Google Gen AI SDK
