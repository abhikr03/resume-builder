
import json
from google import genai


def generate_resume(api_key, data):

    client = genai.Client(api_key=api_key)

    personal = data["perdet"]
    experience = data["experience"]
    education = data["education"]
    extras = data["extras"]

    exp_text = ""

    if experience:
        for exp in experience:
            exp_text += (
                f"Job Title: {exp['title']}\n"
                f"Company: {exp['company']}\n"
                f"Duration: {exp['duration']}\n"
                f"Description: {exp['description']}\n\n"
            )
    else:
        exp_text = "No work experience."

    edu_text = ""

    if education:
        for edu in education:
            edu_text += (
                f"Degree: {edu['degree']}\n"
                f"Institute: {edu['school']}\n"
                f"Year: {edu['year']}\n\n"
            )
    else:
        edu_text = "No education details."

    skills = ", ".join(extras["skills"])

    prompt = f"""


{{
    "name":"",
    "title":"",
    "contact":{{
        "email":"",
        "phone":"",
        "location":"",
        "linkedin":"",
        "website":""
    }},
    "summary":"",
    "experience":[
        {{
            "title":"",
            "company":"",
            "duration":"",
            "bullets":[
                "",
                "",
                ""
            ]
        }}
    ],
    "education":[
        {{
            "degree":"",
            "school":"",
            "year":""
        }}
    ],
    "skills":[
        ""
    ],
    "certifications":"",
    "languages":""
}}

Candidate Details

Name: {personal["name"]}
Target Role: {personal["job_title"]}
Email: {personal["email"]}
Phone: {personal["phone"]}
Location: {personal["location"]}
LinkedIn: {personal["linkedin"]}
Website: {personal["website"]}

Professional Summary:
{personal["summary"]}

Experience:
{exp_text}

Education:
{edu_text}

Skills:
{skills}

Certifications:
{extras["certifications"]}

Languages:
{extras["languages"]}

Guidelines:

- Write a concise professional summary.
- Rewrite work experience into achievement-based bullet points.
- Use strong action verbs.
- Quantify achievements where reasonable.
- Keep the resume ATS friendly.
- Return ONLY JSON.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    text = response.text.strip()

    if text.startswith("```"):
        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

    try:
        return json.loads(text)

    except json.JSONDecodeError:
        raise Exception("Gemini returned an invalid JSON response.")

