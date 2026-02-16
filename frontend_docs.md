# LinkedIn Post Bot — Frontend Documentation

## Overview

Build a frontend for the LinkedIn Post Bot API. The app has a **2-step flow**: paste a LinkedIn post + upload resume → review AI-generated email → send it.

---

## API Reference

**Base URL:** `http://localhost:8000`

---

### `GET /`
Health check.

**Response:**
```json
{ "status": "running", "message": "LinkedIn Post Bot API is live!" }
```

---

### `POST /api/generate`
Generate a personalized email from a LinkedIn post + resume.

**Content-Type:** `multipart/form-data`

| Field | Type | Required | Description |
|---|---|---|---|
| `post_text` | `string` | ✅ | Full text of the LinkedIn post (copy-paste) |
| `resume` | `file` (PDF) | ✅ | Resume PDF file |

**Example Request (JavaScript):**
```javascript
const formData = new FormData();
formData.append("post_text", "We're hiring a Python developer! Send resume to hr@acme.com");
formData.append("resume", fileInput.files[0]);

const res = await fetch("http://localhost:8000/api/generate", {
  method: "POST",
  body: formData,
});
const data = await res.json();
```

**Success Response (200):**
```json
{
  "status": "success",
  "to_email": "hr@acme.com",
  "all_emails_found": ["hr@acme.com"],
  "subject": "Experienced Python Developer — Inspired by Your LinkedIn Post",
  "body": "Dear Hiring Manager,\n\nI came across your recent LinkedIn post...",
  "resume_path": "/absolute/path/to/uploads/resume_abc123.pdf"
}
```

**Error Responses:**
| Code | When |
|---|---|
| `400` | No email found in post, invalid PDF, or unreadable resume |
| `500` | AI generation error or server error |

---

### `POST /api/send`
Send the generated email with resume attached.

**Content-Type:** `application/json`

**Request Body:**
```json
{
  "to_email": "hr@acme.com",
  "subject": "Experienced Python Developer — Inspired by Your LinkedIn Post",
  "body": "Dear Hiring Manager,\n\nI came across your recent LinkedIn post...",
  "resume_path": "/absolute/path/to/uploads/resume_abc123.pdf"
}
```

> [!TIP]
> The request body is exactly the output from `/api/generate` — just forward `to_email`, `subject`, `body`, and `resume_path`.

**Success Response (200):**
```json
{
  "status": "success",
  "message": "Email sent successfully to hr@acme.com",
  "sent_to": "hr@acme.com"
}
```

**Error Responses:**
| Code | When |
|---|---|
| `500` | SMTP not configured, auth failure, or missing resume file |

---

## UI Design Specification

### User Flow

```mermaid
flowchart LR
    A["Step 1\nPaste Post + Upload Resume"] -->|POST /api/generate| B["Step 2\nReview & Edit Email"]
    B -->|POST /api/send| C["Step 3\nSuccess"]
```

---

### Pages / Screens

#### **Screen 1 — Input Form**
The main landing screen where users provide the LinkedIn post and resume.

| Element | Type | Details |
|---|---|---|
| Page title | `h1` | "LinkedIn Post Bot" with gradient text |
| Subtitle | `p` | "AI-powered cold emails from LinkedIn posts" |
| Post text field | `<textarea>` | Large area, placeholder: "Paste the LinkedIn post text here..." min 5 rows |
| Resume upload | `<input type="file">` | Accept `.pdf` only. Show filename after selection |
| Generate button | `<button>` | "✨ Generate Email" — disabled until both fields have content |
| Loading state | Spinner | Show "Generating your personalized email..." while waiting |

#### **Screen 2 — Email Preview**
Shows the AI-generated email for review before sending.

| Element | Type | Details |
|---|---|---|
| Recipient | Read-only `<input>` | Shows `to_email`, with edit option |
| Subject | Editable `<input>` | Pre-filled from API response, can be edited |
| Body | Editable `<textarea>` | Pre-filled from API response, can be edited. 10+ rows |
| "All emails found" | Chip/badge list | Shows all extracted emails, clicking one updates the recipient |
| Send button | `<button>` | "📧 Send Email" — prominent CTA |
| Back button | `<button>` | "← Regenerate" — go back to Step 1 |

#### **Screen 3 — Success**
Confirmation that the email was sent.

| Element | Type | Details |
|---|---|---|
| Success icon | ✅ icon | Large animated checkmark |
| Message | `p` | "Email sent successfully to hr@acme.com" |
| Action | `<button>` | "Generate Another" — resets to Step 1 |

---

### Design Tokens

| Token | Value |
|---|---|
| Primary color | `#0A66C2` (LinkedIn blue) |
| Accent gradient | `linear-gradient(135deg, #0A66C2, #004182)` |
| Background | `#0F172A` (dark navy) |
| Card bg | `#1E293B` with `backdrop-filter: blur(12px)` |
| Text primary | `#F1F5F9` |
| Text muted | `#94A3B8` |
| Success | `#22C55E` |
| Error | `#EF4444` |
| Border radius | `12px` |
| Font | `Inter` from Google Fonts |

---

### Key UX Details

1. **Form validation** — Disable "Generate" button until post text has `>20` chars and a PDF is uploaded
2. **Loading spinner** — API takes ~5s for AI generation; show a skeleton or pulsing animation
3. **Error toasts** — Show API errors as toast notifications (top-right)
4. **Editable email** — User can edit subject/body before sending
5. **Email chips** — If multiple emails found in post, show clickable chips to switch recipient
6. **Responsive** — Single-column layout on mobile, wider card on desktop (`max-width: 720px`)
7. **Animations** — Fade-in transitions between steps, button hover effects

---

### Component Tree

```
App
├── Header (title + subtitle)
├── StepIndicator (1 → 2 → 3 progress dots)
│
├── Step 1: InputForm
│   ├── PostTextArea
│   ├── ResumeUploader
│   └── GenerateButton
│
├── Step 2: EmailPreview
│   ├── RecipientField + EmailChips
│   ├── SubjectInput
│   ├── BodyTextArea
│   ├── SendButton
│   └── BackButton
│
├── Step 3: SuccessScreen
│   ├── SuccessAnimation
│   └── ResetButton
│
└── ToastContainer (error notifications)
```

---

### Tech Stack Recommendation

| Choice | Why |
|---|---|
| **Vanilla HTML/CSS/JS** | Simplest, no build step needed |
| **OR React + Vite** | If you want component reuse and state management |
| **Google Fonts (Inter)** | Clean, modern typography |
| **No CSS framework** | Custom design with the LinkedIn-inspired dark theme |

---

### Quick Start Example

Minimal `fetch` call to connect to the API:

```javascript
// Step 1: Generate email
async function generateEmail(postText, resumeFile) {
  const form = new FormData();
  form.append("post_text", postText);
  form.append("resume", resumeFile);

  const res = await fetch("http://localhost:8000/api/generate", {
    method: "POST",
    body: form,
  });

  if (!res.ok) {
    const err = await res.json();
    throw new Error(err.detail);
  }
  return await res.json();
}

// Step 2: Send email
async function sendEmail(emailData) {
  const res = await fetch("http://localhost:8000/api/send", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      to_email: emailData.to_email,
      subject: emailData.subject,
      body: emailData.body,
      resume_path: emailData.resume_path,
    }),
  });

  if (!res.ok) {
    const err = await res.json();
    throw new Error(err.detail);
  }
  return await res.json();
}
```
