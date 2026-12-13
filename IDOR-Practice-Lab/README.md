# IDOR Practice Lab

## Internship
Datheon – Application Security & API Pentesting Internship

## Objective
Understand Insecure Direct Object Reference (IDOR) and learn how to identify and prevent unauthorized access to user records.

## Tools Used
- Python
- Flask
- Postman
- GitHub

## Practical Activities
1. Created a local API using Flask.
2. Tested GET requests using Postman.
3. Practiced changing user IDs in API endpoints.
4. Understood Broken Access Control.
5. Implemented a basic server-side authorization check.
6. Tested HTTP 200, 401 and 403 responses.

## Testing Results

| Test | Expected result |
|---|---|
| Own account access | 200 OK |
| Unauthorized account access | 403 Forbidden |
| Missing identity header | 401 Unauthorized |

## Learning Outcome
Learned how IDOR-style vulnerabilities occur and how server-side authorization checks help prevent unauthorized access.

## Environment
This project uses a local Flask application and dummy test data for educational purposes. It does not demonstrate a confirmed vulnerability in any external application.
