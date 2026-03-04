import os
import requests
import base64
from dotenv import load_dotenv
from langchain_core.documents import Document

load_dotenv()

github_token = os.getenv("GITHUB_TOKEN")


def fetch_github(owner, repo, endpoint):
    url = f"https://api.github.com/repos/{owner}/{repo}/{endpoint}"
    headers = {
        "Authorization": f"token {github_token}",
        "Accept": "application/vnd.github+json",
    }

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        return response.json()
    else:
        print("Failed with status code:", response.status_code)
        return None



def fetch_github_readme(owner, repo):
    data = fetch_github(owner, repo, "readme")

    if not data:
        return []

    
    content_base64 = data.get("content", "")
    decoded = base64.b64decode(content_base64).decode("utf-8", errors="ignore")

    metadata = {
        "repo": repo,
        "owner": owner,
        "path": data.get("path"),
    }

    doc = Document(page_content=decoded, metadata=metadata)

    return [doc]