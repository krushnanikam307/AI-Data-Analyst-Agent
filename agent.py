import os
import pandas as pd
from groq import Groq

def ask_groq(df: pd.DataFrame, question: str, local_result: str = ""):
    """Use Groq to explain a question using a compact dataset profile.

    Returns None when the API key or SDK is unavailable, allowing the app
    to fall back to its built-in local analysis.
    """
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return None

    try:
        client = Groq(api_key=api_key)
        numeric = df.select_dtypes(include="number")
        profile = {
            "shape": list(df.shape),
            "columns": {col: str(df[col].dtype) for col in df.columns},
            "sample_rows": df.head(8).fillna("").to_dict(orient="records"),
            "numeric_summary": numeric.describe().round(2).to_dict() if not numeric.empty else {},
        }

        prompt = f"""
You are a careful and helpful data analyst.
Answer the user's question using only the dataset profile and local analysis below.
Do not invent numbers. If the information is insufficient, say so.
Explain the result in simple English.

Dataset profile:
{profile}

Local analysis:
{local_result}

User question:
{question}
"""
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are an expert data analyst. Be accurate and explain your reasoning clearly."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.2,
        )
        return response.choices[0].message.content
    except Exception as exc:
        # Keep the app usable even if the API request fails.
        return f"Groq API error: {exc}"
