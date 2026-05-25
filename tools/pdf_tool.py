import os
import requests


def download_pdf(url, folder="papers"):

    if not os.path.exists(folder):
        os.makedirs(folder)

    filename = url.split("/")[-1] + ".pdf"

    filepath = os.path.join(folder, filename)

    response = requests.get(url)

    with open(filepath, "wb") as f:
        f.write(response.content)

    return filepath