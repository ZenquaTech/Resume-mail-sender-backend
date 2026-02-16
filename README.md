# 🚀 LinkedIn Post Bot

AI-powered cold email generator that reads LinkedIn hiring posts and crafts personalized emails using your resume — then sends them with your resume attached.

Built with **FastAPI** + **Google Gemini AI**.

---

## ⚡ How It Works

```
LinkedIn Post + Resume PDF
        ↓
  Extract email from post (regex)
  Extract text from resume (PyPDF2)
        ↓
  Gemini AI generates personalized email
        ↓
  Send email via Gmail SMTP with resume attached
```

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Health check |
| `POST` | `/api/generate` | Paste post text + upload resume → get AI email draft |
| `POST` | `/api/send` | Send the generated email with resume attached |
| `GET` | `/docs` | Interactive Swagger UI |

---

## 🛠️ Setup

### 1. Clone & Install

```bash
git clone https://github.com/Krishnapratapsinghthakur/linkdin_bot.git
cd linkdin_bot
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
cp .env.example .env
```

Edit `.env` with your credentials:

```env
GEMINI_API_KEY=your_gemini_api_key
SMTP_EMAIL=your_email@gmail.com
SMTP_PASSWORD=your_gmail_app_password
```

| Variable | Where to get it |
|----------|----------------|
| `GEMINI_API_KEY` | [Google AI Studio](https://aistudio.google.com/app/apikey) |
| `SMTP_EMAIL` | Your Gmail address |
| `SMTP_PASSWORD` | [Gmail App Password](https://myaccount.google.com/apppasswords) (requires 2FA) |

> ⚠️ **Important:** `SMTP_PASSWORD` must be a **Gmail App Password** (16-char code), NOT your regular password.

### 3. Run

```bash
source venv/bin/activate
uvicorn main:app --reload --port 8000
```

Open **http://localhost:8000/docs** to test.

---

## 📖 Usage

### Step 1: Generate Email

```bash
curl -X POST http://localhost:8000/api/generate \
  -F 'post_text=We are hiring Python developers! Send resume to hr@company.com' \
  -F 'resume=@your_resume.pdf'
```

**Response:**
```json
{
  "status": "success",
  "to_email": "hr@company.com",
  "subject": "Experienced Python Developer — Inspired by Your LinkedIn Post",
  "body": "Dear Hiring Manager...",
  "resume_path": "/path/to/saved/resume.pdf"
}
```

### Step 2: Send Email

```bash
curl -X POST http://localhost:8000/api/send \
  -H "Content-Type: application/json" \
  -d '{
    "to_email": "hr@company.com",
    "subject": "...",
    "body": "...",
    "resume_path": "/path/to/saved/resume.pdf"
  }'
```

---

## 📁 Project Structure

```
├── main.py                  # FastAPI app entry point
├── config.py                # Environment variable loading
├── requirements.txt         # Dependencies
├── .env.example             # Env template
├── services/
│   ├── post_parser.py       # Email extraction from post text
│   ├── resume_parser.py     # PDF text extraction
│   ├── email_generator.py   # Gemini AI email generation
│   └── email_sender.py      # Gmail SMTP sender
└── routes/
    ├── generate.py          # POST /api/generate
    └── send.py              # POST /api/send
```

## 🧰 Tech Stack

- **FastAPI** — API framework
- **Google Gemini 2.0 Flash** — AI email generation
- **PyPDF2** — Resume PDF text extraction
- **smtplib** — Email sending via Gmail SMTP

---

## 📄 License

MIT
