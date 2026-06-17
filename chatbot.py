import google.generativeai as genai

# Paste your Gemini API key below
API_KEY = "AQ.Ab8RN6LsrIaEHmzNM2BbK7u5NJyG981b4piC0mu1kHxCsjq28w"

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.0-flash")

def get_response(query):

    prompt = f"""
    You are MAYA Technologies Customer Support Assistant.

    MAYA Technologies provides:
    - Website Development
    - Mobile App Development
    - QR Menu Solutions
    - Inventory Management Software
    - Digital Marketing Services

    Answer professionally, clearly, and briefly.

    Customer Query:
    {query}
    """

    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"