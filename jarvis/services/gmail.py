import base64
from email.mime.text import MIMEText
from ..config import GMAIL_CREDENTIALS_FILE, GMAIL_TOKEN_FILE

class GmailService:
    def _service(self):
        if not GMAIL_CREDENTIALS_FILE.exists():
            raise RuntimeError("Gmail OAuth credentials.json is not configured.")
        from google.auth.transport.requests import Request
        from google.oauth2.credentials import Credentials
        from google_auth_oauthlib.flow import InstalledAppFlow
        from googleapiclient.discovery import build
        scopes = ["https://www.googleapis.com/auth/gmail.send"]
        creds = None
        if GMAIL_TOKEN_FILE.exists():
            creds = Credentials.from_authorized_user_file(str(GMAIL_TOKEN_FILE), scopes)
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file(str(GMAIL_CREDENTIALS_FILE), scopes)
                creds = flow.run_local_server(port=0)
            GMAIL_TOKEN_FILE.parent.mkdir(parents=True, exist_ok=True)
            GMAIL_TOKEN_FILE.write_text(creds.to_json(), encoding="utf-8")
        return build("gmail", "v1", credentials=creds, cache_discovery=False)

    def send(self, to, subject, body):
        message = MIMEText(body)
        message["to"] = to
        message["subject"] = subject
        raw = base64.urlsafe_b64encode(message.as_bytes()).decode()
        sent = self._service().users().messages().send(userId="me", body={"raw":raw}).execute()
        return sent.get("id", "")
