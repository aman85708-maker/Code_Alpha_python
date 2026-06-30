import re

input_file = "input.txt"
output_file = "emails.txt"

try:
    with open(input_file, "r") as file:
        text = file.read()

    emails = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)

    with open(output_file, "w") as file:
        for email in emails:
            file.write(email + "\n")

    print("Emails Extracted Successfully!")
    print("Total Emails:", len(emails))

except FileNotFoundError:
    print("input.txt not found.")