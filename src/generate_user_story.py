import json
from pathlib import Path

requirement = {
    "requirement_id": "BR-001",
    "requirement_name": "Password Reset Using OTP",
    "description": """
Customers should be able to reset their banking application password
using their registered mobile number and OTP.

OTP must expire after 5 minutes.
Maximum 3 incorrect attempts are allowed.
A valid OTP should allow password reset.
""",
}


def generate_user_story(requirement):
    return {
        "requirement_id": requirement["requirement_id"],
        "title": requirement["requirement_name"],
        "user_story": (
            "As a banking customer, I want to reset my password using "
            "OTP verification so that I can securely regain access to "
            "my banking application."
        ),
    }


def generate_acceptance_criteria():
    return [
        {
            "id": "AC001",
            "scenario": "Valid OTP",
            "given": "Customer enters a valid OTP",
            "when": "OTP verification is submitted",
            "then": "Customer should be allowed to reset the password",
        },
        {
            "id": "AC002",
            "scenario": "Invalid OTP",
            "given": "Customer enters an incorrect OTP",
            "when": "OTP verification is submitted",
            "then": "An appropriate error message should appear",
        },
        {
            "id": "AC003",
            "scenario": "Expired OTP",
            "given": "The OTP has expired after 5 minutes",
            "when": "Customer submits the OTP",
            "then": "The system should reject the expired OTP",
        },
        {
            "id": "AC004",
            "scenario": "Maximum incorrect attempts",
            "given": "Customer has entered 3 incorrect OTPs",
            "when": "Another verification attempt is made",
            "then": "Further attempts should be blocked",
        },
        {
            "id": "AC005",
            "scenario": "Successful password reset",
            "given": "Customer enters a valid OTP",
            "when": "Customer submits a valid new password",
            "then": "The password should be updated successfully",
        },
    ]


result = {
    "user_story": generate_user_story(requirement),
    "acceptance_criteria": generate_acceptance_criteria(),
}

print("\n===== AI-NATIVE SDLC OUTPUT =====")
print(json.dumps(result, indent=4))

# Locate the main project folder
project_folder = Path(__file__).resolve().parent.parent

# Create the user_stories folder if it does not exist
output_folder = project_folder / "user_stories"
output_folder.mkdir(parents=True, exist_ok=True)

# Save the generated output
output_file = output_folder / "BR-001_user_story.json"
with output_file.open("w", encoding="utf-8") as file:
    json.dump(result, file, indent=4)
    file.write("\n")

print("\nUser story saved successfully!")
print(f"File location: {output_file}")