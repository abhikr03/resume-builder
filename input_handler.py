
def getin(message, required=False):
    while True:
        value = input(message).strip()
        if value or not required:
            return value
        print("This field is required.")


def getmulin(message):
    print(message)
    print("(Press Enter on an empty line to finish)\n")
    lines = []
    while True:
        line = input()
        if line == "":
            break

        lines.append(line)

    return " ".join(lines)


def getskills():
    skills = input("Skills (comma separated): ").strip()

    if not skills:
        return []

    return [skill.strip() for skill in skills.split(",") if skill.strip()]


def get1():
    print("\n* Personal Details*")

    personal = {
        "name": getin("Full Name: ", True),
        "job_title": getin("Target Job Title: ", True),
        "email": getin("Email: ", True),
        "phone": getin("Phone: "),
        "location": getin("Location: "),
        "linkedin": getin("LinkedIn: "),
        "website": getin("Portfolio/Website: "),
        "summary": getmulin("Write a short professional summary")
    }

    return personal


def get2():
    print("\n* Work Experience *")

    experience = []

    while True:

        title = getin("Job Title (leave blank to stop): ")

        if title == "":
            break

        company = getin("Company: ")
        duration = getin("Duration: ")
        description = getmulin("Describe your work")

        experience.append({
            "title": title,
            "company": company,
            "duration": duration,
            "description": description
        })

        more = input("Add another experience? (y/N): ").strip().lower()

        if more != "y":
            break

    return experience


def get3():
    print("\n* Education *")

    education = []

    while True:

        degree = getin("Degree (leave blank to stop): ")

        if degree == "":
            break

        school = getin("College/University: ")
        year = getin("Graduation Year: ")

        education.append({
            "degree": degree,
            "school": school,
            "year": year
        })

        more = input("Add another degree? (y/N): ").strip().lower()

        if more != "y":
            break

    return education


def get4():
    print("\n*Additional Information*")

    extras = {
        "skills": getskills(),
        "certifications": getin("Certifications: "),
        "languages": getin("Languages: ")
    }

    return extras

