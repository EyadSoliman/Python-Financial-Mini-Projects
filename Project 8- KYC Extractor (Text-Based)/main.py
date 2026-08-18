from kyc_extractor import extract_kyc_details

def main():
    print("\n=== KYC Extractor ===")

    file_path = input("Enter path to the ID document text file: ").strip()

    kyc = extract_kyc_details(file_path)

    if not kyc:
        print("No details extracted.")
        return

    print("\n--- Extracted KYC Information ---")
    print(f"Name:        {kyc.get('name')}")
    print(f"DOB:         {kyc.get('dob')}")
    print(f"Nationality: {kyc.get('nationality')}")
    print(f"Passport:    {kyc.get('passport')}")
    print("---------------------------------")

if __name__ == "__main__":
    main()