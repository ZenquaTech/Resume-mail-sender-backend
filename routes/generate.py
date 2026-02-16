from fastapi import APIRouter, UploadFile, File, Form, HTTPException

from services.post_parser import extract_emails_from_post, extract_post_summary
from services.resume_parser import extract_text_from_pdf, save_resume
from services.email_generator import generate_personalized_email

router = APIRouter()


@router.post("/generate")
async def generate_email(
    post_text: str = Form(..., description="The full text of the LinkedIn post (copy-paste from LinkedIn)"),
    resume: UploadFile = File(..., description="Resume PDF file"),
):
    """
    Takes a LinkedIn post text and a resume PDF.
    - Extracts email address(es) from the post
    - Extracts text from the resume
    - Generates a personalized cold email using Gemini AI
    - Returns the email draft along with extracted details
    """

    # 1. Validate that the file is a PDF
    if not resume.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are accepted for the resume.",
        )

    # 2. Extract email from the post
    emails = extract_emails_from_post(post_text)
    if not emails:
        raise HTTPException(
            status_code=400,
            detail="No email address found in the LinkedIn post. Please ensure the post contains an email.",
        )

    # 3. Extract text from the resume
    try:
        resume_text = await extract_text_from_pdf(resume)
        if not resume_text.strip():
            raise HTTPException(
                status_code=400,
                detail="Could not extract text from the resume PDF. The file might be image-based.",
            )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error reading resume PDF: {str(e)}",
        )

    # 4. Save the resume for later attachment
    resume_path = await save_resume(resume)

    # 5. Clean up the post text
    cleaned_post = extract_post_summary(post_text)

    # 6. Generate personalized email with AI
    try:
        email_draft = generate_personalized_email(cleaned_post, resume_text)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error generating email with AI: {str(e)}",
        )

    return {
        "status": "success",
        "to_email": emails[0],
        "all_emails_found": emails,
        "subject": email_draft["subject"],
        "body": email_draft["body"],
        "resume_path": resume_path,
    }
