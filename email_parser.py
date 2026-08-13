import email
from email import policy #email parsing
import re #regular expression for cleaning
import concurrent.futures #process multiple mails
import pandas as pd
# first define keywords
KEYWORDS = {
    "Spam": [
        "claim",
        "reward",
        "selected",
        "free gift",
        "bonus",
        "congratulations"
    ],
    "Promotional": [
        "offer",
        "discount",
        "sale",
        "coupon",
        "shop now",
        "unsubscribe"
    ],
    "Important": [
        "deadline",
        "project",
        "meeting",
        "update",
        "invoice",
        "client",
        "schedule"
    ]
}

#sample data
raw_emails = [

    """From: manager@company.com
To: you@company.com
Subject: Project Deadline Tomorrow
Date: Wed, 15 Jul 2026 10:00:00 -0000

Hi,
Please submit the final project report before tomorrow's deadline.
Let's discuss the updates in today's meeting.
Thanks.""",

    """From: offers@fashionstore.com
To: you@company.com
Subject: Flat 40% Off on Your Next Purchase
Date: Wed, 15 Jul 2026 11:30:00 -0000

Don't miss our special offer!
Use coupon SAVE40 and enjoy free shipping.
Shop now before the offer ends.
Unsubscribe anytime.""",

    """From: rewards@easybonus.net
To: you@company.com
Subject: Congratulations! You've Been Selected
Date: Wed, 15 Jul 2026 12:45:00 -0000

Congratulations!
You have been selected to receive a free gift.
Claim your reward today and don't miss this exclusive opportunity.""",

    """From: friend@college.edu
To: you@company.com
Subject: Lunch Break
Date: Wed, 15 Jul 2026 13:00:00 -0000

Hey,
Are you free after class?
Let's grab lunch together if you're available.
See you!"""
]

#process a mail
def process_email(raw_email_string):

    # step 1: read email info
    email_data = email.message_from_string(
        raw_email_string,
        policy=policy.default
    )

    email_info = {
        "From": email_data.get("From", "Unknown"),
        "To": email_data.get("To", "Unknown"),
        "Subject": email_data.get("Subject", "No Subject"),
        "Date": email_data.get("Date", "Unknown")
    }

    # step 2: read email body
    body = ""
    payload = None

    if email_data.is_multipart():
        for part in email_data.walk():#check every section
            if part.get_content_type() == "text/plain":
                payload = part.get_payload(decode=True)
                #store as bytes
                if payload:
                    body = payload.decode(
                        part.get_content_charset() or "utf-8",
                        errors="ignore"
                    )
                break
    else:
        payload = email_data.get_payload(decode=True)

        if payload:
            body = payload.decode(
                email_data.get_content_charset() or "utf-8",
                errors="ignore"
            )

    # step 3: clean the text
    subject_text = re.sub(r"[^\w\s]", "", email_info["Subject"].lower())
    body_text = re.sub(r"[^\w\s]", "", body.lower())

    # step 4: check keywords
    scores = {
        "Spam": 0,
        "Promotional": 0,
        "Important": 0
    }

    for category, keywords in KEYWORDS.items():
        for keyword in keywords:

            # subject keywords have higher priority
            if keyword in subject_text:
                scores[category] += 2

            # body keywords
            if keyword in body_text:
                scores[category] += 1

    # step 5: choose the category
    highest_score = max(scores.values())

    if highest_score == 0:
        category = "Uncategorized"
    else:
        category = max(scores, key=scores.get)

    return {
        "Date": email_info["Date"],
        "From": email_info["From"],
        "To": email_info["To"],
        "Subject": email_info["Subject"],
        "Category": category,
        "Important Score": scores["Important"],
        "Promotional Score": scores["Promotional"],
        "Spam Score": scores["Spam"]
    }

#concurrent processing
def run_pipeline(emails):

    #create pool of worker threads
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
        results = [result for result in executor.map(process_email, emails)]

    return results


#result
processed_data = run_pipeline(raw_emails)

df = pd.DataFrame(processed_data)

df = df[
    [
        "Date",
        "From",
        "To",
        "Subject",
        "Category",
        "Important Score",
        "Promotional Score",
        "Spam Score"
    ]
]

print(df.to_string(index=False))