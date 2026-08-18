import re

def extract_kyc_details(file_path= "sample_id.txt"):
    
    """
    Extract KYC details (Name, Date of Birth, Nationality, Passport Number) from a text-based ID document.

    Args:
        file_path (str): Path to the text file containing the ID document.

    Returns:
        dict: Extracted KYC details with keys: 'name', 'dob', 'nationality', 'passport'.
    """
    
    try:
        with open(file_path, "r") as file:
            content = file.read()

        # Regex patterns
        name_match = re.search(r"Name:\s*(.+)", content)
        dob_match = re.search(r"Date of Birth:\s*(\d{4}-\d{2}-\d{2})", content)
        nationality_match = re.search(r"Nationality:\s*(.+)", content)
        passport_match = re.search(r"(?:Passport|Document) Number:\s*([A-Z0-9\-]+)", content)

        return {
            "name": name_match.group(1).strip() if name_match else "Not found",
            "dob": dob_match.group(1).strip() if dob_match else "Not found",
            "nationality": nationality_match.group(1).strip() if nationality_match else "Not found",
            "passport": passport_match.group(1).strip() if passport_match else "Not found"
        }

    except FileNotFoundError:
        print(f"File not found: {file_path}")
        return {}

    except Exception as e:
        print(f"Error extracting details: {e}")
        return {}
