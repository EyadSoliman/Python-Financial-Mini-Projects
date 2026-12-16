# Transfer Log Encryptor

A local demonstration of encrypting a list of sample transaction records using Fernet symmetric authenticated encryption from the Python cryptography package.

**Technologies:** Python, JSON, pathlib, cryptography (Fernet).  
**AI/ML classification:** None. This is an encryption and file-handling project.

## Run

Install dependencies from the repository root:

~~~bash
python -m pip install -r requirements.txt
~~~

Then run from this directory:

~~~bash
python main.py
~~~

The project creates secret.key locally on first use and writes encrypted records to encrypted_logs/secure_transactions.json.enc. Both locations are ignored by Git.

**Important:** Back up the key securely. Losing it makes the encrypted records unrecoverable. This is an educational example, not production-grade key management. Use synthetic data only.
