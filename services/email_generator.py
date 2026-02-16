import json
import google.generativeai as genai

from config import GEMINI_API_KEY


def generate_personalized_email(post_text: str, resume_text: str) -> dict:
    """
    Use Gemini AI to generate a personalized cold email based on
    the LinkedIn post content and the candidate's resume.

    Returns: {"subject": "...", "body": "..."}
    """
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = f"""You are an expert career coach and email copywriter. 
Your task is to write a professional, personalized cold email to a recruiter/hiring manager 
based on their LinkedIn post and the candidate's resume.

**LinkedIn Post:**
{post_text}

**Candidate's Resume:**
{resume_text}

**Instructions:**
1. Analyze the LinkedIn post to understand what role/opportunity is being discussed.
2. Match the candidate's skills and experience from the resume to the requirements in the post.
3. Write a compelling, concise cold email that:
   - References the specific LinkedIn post naturally
   - Highlights 2-3 most relevant skills/experiences from the resume
   - Shows genuine interest and enthusiasm
   - Mentions that the resume is attached
   - Is professional but warm in tone
   - Is NOT generic — it should feel personalized to both the post and the candidate
4. Keep the email body under 200 words.

**IMPORTANT:** Return your response as a valid JSON object with exactly two keys:
- "subject": The email subject line
- "body": The email body (use \\n for line breaks)

Return ONLY the JSON object, no other text, no markdown formatting, no code blocks.
"""

    response = model.generate_content(prompt)
    response_text = response.text.strip()

    # Clean up response — remove markdown code blocks if present
    if response_text.startswith("```"):
        lines = response_text.split("\n")
        # Remove first and last lines (``` markers)
        lines = [line for line in lines if not line.strip().startswith("```")]
        response_text = "\n".join(lines).strip()

    result = json.loads(response_text)
    return {
        "subject": result.get("subject", "Regarding Your LinkedIn Post"),
        "body": result.get("body", ""),
    }
