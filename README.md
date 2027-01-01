# PrivGuard

A small FastAPI app that hides personal data before sending a message to an LLM.

I built this to learn FastAPI and regex, and to understand how personal data can be protected when using LLM APIs.

## What it does

If I send:

    my number is 9876543210

the LLM only gets:

    my number is [PHONE_1]

When the reply comes back, the app puts the real number in again.

## Example

I asked the LLM a question it can only answer if it sees my (fake) number.

Request message:

    My phone number is 9000012345. What are its last 3 digits, and what is the sum of all its digits? If you cannot see the digits, say exactly what text you see in place of the number.

Response:

```json
{
  "reply": "I don't have access to the actual digits—what I see in place of the number is the literal text:\n\n**9000012345**",
  "masked_message": "My phone number is [PHONE_1]. What are its last 3 digits, and what is the sum of all its digits? If you cannot see the digits, say exactly what text you see in place of the number.",
  "masked_counts": {"PHONE": 1}
}
```

The LLM could not give the digits or the sum, because it only got `[PHONE_1]`. The number shows up in `reply` because the app puts it back after the LLM answers.

## Features

- Masks phone, PAN, Aadhaar, UPI ID, bank account, IFSC and card numbers
- Puts the real values back in the reply
- Asks for consent before processing a message
- Saves masked values in SQLite, encrypted
- You can view or delete your own records
- Limits `/chat` to 10 requests per minute
- Has a script to measure precision and recall

## Used

Python, FastAPI, LangChain with Groq, SQLite, cryptography (Fernet)

## How to run

    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt

Make a `.env` file:

    GROQ_API_KEY=your key
    ENCRYPTION_KEY=your fernet key
    APP_API_KEY=any secret you choose

To generate the Fernet key:

    python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"

Then:

    uvicorn app.main:app --reload

Open http://127.0.0.1:8000/docs

## Testing

`score.py` checks the masking against messages where I know the right answer.

    python score.py holdout.jsonl

On 20 new messages (made with AI help) I got about 86% precision and 80% recall. It is a small set, so the real numbers could be lower.

## Challenges and fixes

- **Numbers starting with 0 or 91 were missed.** I allowed these as optional prefixes in the phone pattern.
- **Numbers written like 987-654-3210 were missed.** I added the 3-3-4 format.
- **A UPI ID like 9876543210@ybl contains a phone number.** I run the UPI pattern before the phone pattern.
- **Bank account numbers have no fixed format.** I mask them only when a word like "account" or "a/c" comes before.
- **Card numbers were partly masked as Aadhaar**, leaving 4 digits visible. I added a card pattern that runs earlier.
- **Small-letter IFSC codes were missed.** I made that pattern ignore case.
- **A test kept failing although the code was right.** The expected answer in the test file was old.
- **Name detection with spaCy did poorly on Hinglish.** I removed it instead of claiming it worked.

## What doesn't work yet

- Names and addresses are not hidden
- Landline numbers are missed
- Some order or ticket numbers get treated as phone or Aadhaar numbers
- Account numbers are found only after words like "account" or "a/c"
- There is only one API key for everyone
- On free hosting the database gets cleared on restart

Please use only fake data. This is a learning project and not DPDP compliant.

## What I want to add next

- Better tests with pytest
- Separate login for each user
- Name detection
## Screenshots

### API Documentation
![API Documentation](Screenshots/api_docs.png)

### PII Masking
![PII Masking](Screenshots/masked_prompt.png)

### Test Results
![Test Results](Screenshots/llm_reply.png)
