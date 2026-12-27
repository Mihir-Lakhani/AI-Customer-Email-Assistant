from pydantic import ValidationError

from schemas_and_inputs.email_schemas import EmailInput
from schemas_and_inputs.sample_inputs import SAMPLE_EMAILS
from services.email_service import process_email
from exceptions.exceptions import (
    ConfigurationError,
    TokenBudgetError,
    GuardrailError,
    OutputValidationError,
)
from utils.logger import configure_logging



def main():
    configure_logging()
    while True:
        print("\nAI Customer Email Assistant")

        for index, email in enumerate(SAMPLE_EMAILS, start=1):
            print(f"{index}. {email['subject']}")

        print("C. Enter a custom email")
        print("Q. Exit")

        choice = input("Choose an option: ").strip().lower()

        if choice == "q":
            break

        if choice == "c":
            data = {
                "sender_name": input("Sender name: "),
                "subject": input("Subject: "),
                "body": input("Email body: "),
            }

        elif choice in [str(i) for i in range(1, len(SAMPLE_EMAILS) + 1)]:
            data = SAMPLE_EMAILS[int(choice) - 1]

        else:
            print("Please choose a valid option.")
            continue

        try:
            email = EmailInput.model_validate(data)
            result = process_email(email)

            print(result.model_dump_json(indent=2))

        except ValidationError:
            print("Please provide valid email details.")

        except (
                ConfigurationError,
                TokenBudgetError,
                GuardrailError,
                OutputValidationError,
        ) as error:
            print(f"Could not process email. {error}")


if __name__ == "__main__":
    main()