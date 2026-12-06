import os
import time
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key) if api_key else None


def ask_gemini(df, question, local_answer):

    if client is None:
        return None, "Gemini API key not found in .env file."

    # Prepare dataset information
    dataset_info = f"""
    Dataset columns:
    {list(df.columns)}

    Dataset shape:
    {df.shape}

    Dataset sample:
    {df.head(10).to_string()}

    Local analysis result:
    {local_answer}
    """

    # Prepare AI prompt
    prompt = f"""
    You are an expert AI Data Analyst.

    Analyze the following dataset information.

    {dataset_info}

    User question:
    {question}

    Instructions:
    1. Answer using the available dataset information.
    2. Explain in simple English.
    3. Provide accurate insights.
    4. Do not invent numbers.
    5. If information is insufficient, clearly mention it.
    6. Use bullet points where helpful.
    7. Give a professional answer.
    """

    # Automatic retry system
    max_retries = 3

    for attempt in range(max_retries):

        try:

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            if response.text:
                return response.text, None

            return None, "Gemini returned an empty response."

        except Exception as e:

            error_message = str(e)

            # Check temporary server or rate-limit errors
            temporary_error = (
                "503" in error_message
                or "429" in error_message
                or "UNAVAILABLE" in error_message
                or "RESOURCE_EXHAUSTED" in error_message
                or "high demand" in error_message.lower()
            )

            if temporary_error:

                if attempt < max_retries - 1:

                    wait_time = 2 ** (attempt + 1)

                    print(
                        f"Gemini temporarily unavailable. "
                        f"Retrying in {wait_time} seconds..."
                    )

                    time.sleep(wait_time)

                else:

                    return None, (
                        "Gemini is currently busy. "
                        "Please try again after some time."
                    )

            else:

                return None, error_message

    return None, "Gemini could not process your request."