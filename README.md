# Intelligent Email Parser & Classifier

A Python-based email parser that processes multiple emails concurrently, extracts email metadata, and classifies emails into **Spam**, **Promotional**, **Important**, or **Uncategorized** using keyword-based scoring.

---

## Features

- Parse raw email messages
- Extract email metadata
  - From
  - To
  - Subject
  - Date
- Clean email text using Regular Expressions
- Keyword-based email classification
- Concurrent email processing using ThreadPoolExecutor
- Display results using Pandas DataFrame

---

## Technologies Used

- Python
- email module
- Regular Expressions (re)
- concurrent.futures
- Pandas

---

## Project Workflow

1. Read raw email
2. Parse metadata
3. Extract email body
4. Clean text
5. Compare with predefined keywords
6. Calculate category scores
7. Assign final category
8. Process multiple emails concurrently
9. Display results in a table

---

## Email Categories

### Important

- deadline
- project
- meeting
- update
- invoice
- client
- schedule

### Promotional

- offer
- discount
- sale
- coupon
- shop now
- unsubscribe

### Spam

- claim
- reward
- selected
- free gift
- bonus
- congratulations

---

## Sample Output

| Date | From | To | Subject | Category |
|------|------|----|----------|----------|
| Wed... | manager@company.com | you@company.com | Project Deadline Tomorrow | Important |
| Wed... | offers@fashionstore.com | you@company.com | Flat 40% Off | Promotional |
| Wed... | rewards@easybonus.net | you@company.com | Congratulations! You've Been Selected | Spam |
| Wed... | friend@college.edu | you@company.com | Lunch Break | Uncategorized |

---

## Concepts Used

- Email Parsing
- Metadata Extraction
- Regular Expressions
- Concurrent Programming
- ThreadPoolExecutor
- Keyword-Based Classification
- Pandas DataFrame

