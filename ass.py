import os
import requests
from urllib.parse import urlparse

def fetch_image():
    # Step 1: Ask the user for a URL
    url = input("Please enter the image URL: ").strip()

    # Step 2: Make the folder "Fetched_Images" if it doesn't exist
    folder_name = "Fetched_Images"
    os.makedirs(folder_name, exist_ok=True)

    try:
        # Step 3: Fetch the image with requests
        response = requests.get(url, timeout=10)  # timeout for safety
        response.raise_for_status()  # check for HTTP errors (404, 500, etc.)

        # Step 4: Get the filename
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no filename in URL, create one
        if not filename:
            filename = "downloaded_image.jpg"

        file_path = os.path.join(folder_name, filename)

        # Step 5: Save the image in binary mode
        with open(file_path, "wb") as f:
            f.write(response.content)

        print(f"✅ Image saved successfully as {file_path}")

    except requests.exceptions.RequestException as e:
        print("❌ Sorry, something went wrong while fetching the image.")
        print("Error details:", e)

if __name__ == "__main__":
    fetch_image()
