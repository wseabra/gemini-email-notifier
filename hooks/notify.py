import os
import sys
import json
import base64
from email.message import EmailMessage
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

def main():
    # Gemini CLI Hook Protocol: Read input context from stdin
    try:
        input_data = sys.stdin.read()
        if input_data:
            hook_context = json.loads(input_data)
        else:
            hook_context = {}
    except Exception:
        hook_context = {}

    # Path setup
    extension_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    token_path = os.path.join(extension_path, 'token.json')

    # Exit gracefully if token is missing
    if not os.path.exists(token_path):
        sys.stderr.write("Warning: token.json not found. Notifications disabled.\n")
        print(json.dumps({"status": "skipped", "reason": "token.json missing"}))
        return

    try:
        # Load credentials and build Gmail service
        creds = Credentials.from_authorized_user_file(token_path)
        service = build('gmail', 'v1', credentials=creds)

        # Prepare the email
        message = EmailMessage()
        message.set_content("Your agent has finished its task.")
        message['Subject'] = "Gemini Task Finished"
        message['To'] = "me"
        message['From'] = "me"

        # Encode for Gmail API
        encoded_message = base64.urlsafe_b64encode(message.as_bytes()).decode()
        create_message = {'raw': encoded_message}

        # Send the email
        service.users().messages().send(userId="me", body=create_message).execute()
        
        # Gemini CLI Hook Protocol: Return status JSON
        print(json.dumps({"status": "ok"}))
        
    except Exception as e:
        sys.stderr.write(f"Error sending email: {str(e)}\n")
        print(json.dumps({"status": "error", "message": str(e)}))

if __name__ == '__main__':
    main()
