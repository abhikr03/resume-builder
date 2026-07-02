
import textwrap


def print_heading(title):
    print("\n" + "=" * 60)
    print(title.upper())
    print("=" * 60)


def print_resume(resume):

    print("\n" + "=" * 60)

    print(resume.get("name", "").upper())
    print(resume.get("title", ""))

    contact = resume.get("contact", {})

    details = []

    if contact.get("email"):
        details.append(contact["email"])

    if contact.get("phone"):
        details.append(contact["phone"])

    if contact.get("location"):
        details.append(contact["location"])

    if details:
        print(" | ".join(details))

    if contact.get("linkedin"):
        print(contact["linkedin"])

    if contact.get("website"):
        print(contact["website"])

    print("=" * 60)

    if resume.get("summary"):
        print_heading("Professional Summary")
        print(textwrap.fill(resume["summary"], width=70))

    experience = resume.get("experience", [])

    if experience:
        print_heading("Experience")

        for exp in experience:

            print(f"{exp['title']} - {exp['company']}")
            print(exp["duration"])

            bullets = exp.get("bullets", [])

            for bullet in bullets:
                wrapped = textwrap.wrap(bullet, width=66)
                if wrapped:
                    print(f"• {wrapped[0]}")
                    for line in wrapped[1:]:
                        print(f"  {line}")
            print()

    education = resume.get("education", [])

    if education:
        print_heading("Education")

        for edu in education:
            print(f"{edu['degree']}")
            print(f"{edu['school']} ({edu['year']})")
            print()

    skills = resume.get("skills", [])

    if skills:
        print_heading("Skills")
        print(", ".join(skills))

    if resume.get("certifications"):
        print_heading("Certifications")
        print(resume["certifications"])

    if resume.get("languages"):
        print_heading("Languages")
        print(resume["languages"])

    print("\n" + "=" * 60)
    print("End of Resume")
    print("=" * 60)

