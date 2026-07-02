
import io

from PIL import Image
from google import genai
from google.genai import types


def generate_avatar(api_key, job_title):
    client = genai.Client(api_key=api_key)

    prompt = (
        f"A professional flat vector avatar representing a {job_title}. "
        "Minimalist style, clean background, modern colors, "
        "business profile picture, no text, centered portrait."
    )

    try:
        response = client.models.generate_images(
            model="imagen-3.0-generate-001",
            prompt=prompt,
            config=types.GenerateImagesConfig(
                number_of_images=1,
                aspect_ratio="1:1",
                output_mime_type="image/png",
            ),
        )

        image_bytes = response.generated_images[0].image.image_bytes

        image = Image.open(io.BytesIO(image_bytes))

        filename = "resume_avatar.png"
        image.save(filename)

        print(f"\nAvatar saved as '{filename}'.")

    except Exception as e:
        print("\nCould not generate avatar.")
        print(e)

