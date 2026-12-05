import json
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types


PROJECT_DIR = Path(__file__).resolve().parent

def main():
    load_dotenv(PROJECT_DIR / ".env")
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "your_gemini_api_key":
        raise RuntimeError("Set GEMINI_API_KEY in email_replier/.env before running.")

    client = genai.Client(api_key=api_key)

    with (PROJECT_DIR / "SKILL.md").open(encoding="utf-8") as file:
        skill = file.read()

    with (PROJECT_DIR / "emails.json").open(encoding="utf-8") as file:
        emails = json.load(file)

    replies = []
    print("CUSTOMER SUPPORT EMAIL REPLIER\n")

    for email in emails:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=f"{skill}\n\nCustomer Email:\n{json.dumps(email, ensure_ascii=False)}",
            config=types.GenerateContentConfig(response_mime_type="application/json"),
        )
        result = json.loads(response.text)
        reply = {
            "id": email["id"],
            "customer": email["customer"],
            "issue": result["issue"],
            "reply": result["reply"],
        }
        replies.append(reply)

        print(f"Customer: {reply['customer']}")
        print(f"Issue: {reply['issue']}")
        print(f"Generated Reply:\n{reply['reply']}\n")

    with (PROJECT_DIR / "replies.json").open("w", encoding="utf-8") as file:
        json.dump(replies, file, indent=2, ensure_ascii=False)
        file.write("\n")

    print("All Replies Generated Successfully!")
    print("Saved in replies.json")


if __name__ == "__main__":
    main()
