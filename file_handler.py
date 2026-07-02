
import textwrap


def save_resume(resume, filename="resume.txt"):
    lines = []

    lines.append(resume.get("name", "").upper())
    lines.append(resume.get("title", ""))

    contact = resume.get("contact", {})
    contact_info = []

    if contact.get("email"):
        contact_info.append(contact["email"])

    if contact.get("phone"):
        contact_info.append(contact["phone"])

    if contact.get("location"):
        contact_info.append(contact["location"])

    if contact.get("linkedin"):
        contact_info.append(contact["linkedin"])

    if contact.get("website"):
        contact_info.append(contact["website"])

    if contact_info:
        lines.append(" | ".join(contact_info))

    lines.append("")
    lines.append("=" * 50)

    if resume.get("summary"):
        lines.append("PROFESSIONAL SUMMARY")
        lines.append("-" * 50)
        lines.extend(textwrap.wrap(resume["summary"], width=80))
        lines.append("")
    experience = resume.get("experience", [])

    if experience:
        lines.append("EXPERIENCE")
        lines.append("-" * 50)

        for exp in experience:
            lines.append(f"{exp['title']} - {exp['company']}")
            lines.append(exp["duration"])

            for bullet in exp.get("bullets", []):
                wrapped = textwrap.wrap(bullet, width=76)

                if wrapped:
                    lines.append(f"• {wrapped[0]}")

                    for line in wrapped[1:]:
                        lines.append(f"  {line}")

            lines.append("")

    education = resume.get("education", [])

    if education:
        lines.append("EDUCATION")
        lines.append("-" * 50)

        for edu in education:
            lines.append(f"{edu['degree']}")
            lines.append(f"{edu['school']} ({edu['year']})")
            lines.append("")

    skills = resume.get("skills", [])

    if skills:
        lines.append("SKILLS")
        lines.append("-" * 50)
        lines.append(", ".join(skills))
        lines.append("")

    if resume.get("certifications"):
        lines.append("CERTIFICATIONS")
        lines.append("-" * 50)
        lines.append(resume["certifications"])
        lines.append("")

    if resume.get("languages"):
        lines.append("LANGUAGES")
        lines.append("-" * 50)
        lines.append(resume["languages"])
        lines.append("")

    with open(filename, "w", encoding="utf-8") as file:
        file.write("\n".join(lines))

    return filename

