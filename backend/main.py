from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
import re
import PyPDF2

app = FastAPI()

# Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Backend is running"}

def clean_text(text: str):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z ]", "", text)
    words = text.split()
    return list(set(words))

# Resume matcher
@app.post("/match")
async def match_resume(job_description: str = Form(...), resume: UploadFile = File(...)):
    resume_text = ""
    try:
        if resume.filename.endswith(".pdf"):
            pdf_reader = PyPDF2.PdfReader(resume.file)
            for page in pdf_reader.pages:
                text = page.extract_text()
                if text:
                    resume_text += text
        else:
            resume_bytes = await resume.read()
            resume_text = resume_bytes.decode("utf-8")
    except Exception as e:
        return {"error": f"Failed to read resume: {str(e)}"}

    resume_keywords = clean_text(resume_text)
    jd_keywords = clean_text(job_description)

    matched = list(set(resume_keywords) & set(jd_keywords))
    missing = list(set(jd_keywords) - set(resume_keywords))
    match_score = int(len(matched) / len(jd_keywords) * 100) if jd_keywords else 0

    # Suggestions logic
    suggestions = []
    if missing:
        suggestions.append("Add missing skills: " + ", ".join(missing))
    if match_score < 50:
        suggestions.append("Your match score is low. Customize your resume.")
    elif match_score < 80:
        suggestions.append("Good match! Add relevant project experience.")
    else:
        suggestions.append("Excellent match! Resume aligns very well.")
    suggestions.append("Use action verbs like built, developed, implemented.")

    return {
        "match_score": match_score,
        "matched_skills": matched,
        "missing_skills": missing,
        "suggestions": suggestions
    }

# Chatbot route
@app.post("/chat")
async def chat(message: str = Form(...)):
    msg = message.lower()
    if "skills" in msg:
        reply = "You can improve your resume by adding missing skills from the job description."
    elif "improve" in msg or "customize" in msg:
        reply = "Try adding action verbs like built, developed, implemented, and include relevant project experience."
    elif "match" in msg:
        reply = "I can help calculate your resume match score against a job description."
    else:
        reply = "I can help you with resume analysis and improvement tips. Ask me about skills or match score!"
    return {"reply": reply}
