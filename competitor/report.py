import google.generativeai as genai
from config import GEMINI_API_KEY

# Initialize the Gemini API client
genai.configure(api_key=GEMINI_API_KEY)


def generate_report(company_name, competitors):
    """
    Generates a detailed competitor analysis report using Gemini API.

    Args:
        company_name (str): The name of your company.
        competitors (list): List of competitor names.

    Returns:
        str: AI-generated competitor analysis report.
    """

    if not company_name or not competitors:
        return "Company name or competitors list is empty."

    # Construct the prompt for Gemini
    prompt = (
        f"Create a detailed competitor analysis report for {company_name} "
        f"considering these competitors: {', '.join(competitors)}. "
        "Include strengths, weaknesses, opportunities, threats, and market position."
    )

    try:
        # Initialize the Gemini client
        client = genai.Client()

        # Generate content using the Gemini API
        response = client.models.generate_content(
            model="gemini-2.5-flash",  # Use "gemini-2.5-chat" if you want chat-like responses
            contents=prompt
        )

        # Return the generated text
        return response.text

    except Exception as e:
        return f"Error generating report: {str(e)}"
