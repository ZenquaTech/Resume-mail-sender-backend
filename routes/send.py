from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr

from services.email_sender import send_email
from config import SMTP_EMAIL, SMTP_PASSWORD

router = APIRouter()


class SendEmailRequest(BaseModel):
    to_email: str
    subject: str
    body: str
    resume_path: str


@router.post("/send")
async def send_generated_email(request: SendEmailRequest):
    """
    Send the generated personalized email to the recruiter
    with the resume PDF attached.

    Expects the output from /api/generate as input.
    """

    # Validate SMTP credentials are configured
    if not SMTP_EMAIL or not SMTP_PASSWORD:
        raise HTTPException(
            status_code=500,
            detail="SMTP credentials not configured. Set SMTP_EMAIL and SMTP_PASSWORD in .env",
        )

    # Send the email
    result = send_email(
        to_email=request.to_email,
        subject=request.subject,
        body=request.body,
        attachment_path=request.resume_path,
        from_email=SMTP_EMAIL,
        password=SMTP_PASSWORD,
    )

    if not result["success"]:
        raise HTTPException(status_code=500, detail=result["message"])

    return {
        "status": "success",
        "message": result["message"],
        "sent_to": request.to_email,
    }
