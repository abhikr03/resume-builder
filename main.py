import os
import json

from input_handler import (
    get1,
    get2,
    get3,
    get4,
)

from gemini_resume import generate_resume
from display import print_resume
from file_handler import save_resume
from avatar import generate_avatar


def main():

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        print("\nGEMINI_API_KEY not found")
        return

    try:

        perdet = get1()
        experience = get2()
        education = get3()
        extras = get4()

        resume_data = {
            "perdet": perdet,
            "experience": experience,
            "education": education,
            "extras": extras,
        }

        resume = generate_resume(api_key, resume_data)
        print_resume(resume)

        choice = input("\nSave resume as text file? (y/n): ").strip()

        if choice != "n":

            filename = input("Filename [resume.txt]: ").strip()
            save_resume(resume, filename)

        choice = input("\nGenerate profile avatar? (y/n): ").strip()

        if choice == "y":

            generate_avatar(api_key,perdet["job_title"])


    except KeyboardInterrupt:
        print("\nProgram cancelled.")

    except Exception as e:
        print("\nSomething went wrong.")


if __name__ == "__main__":
    main()