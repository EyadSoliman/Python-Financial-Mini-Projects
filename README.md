# Python Financial Mini Projects

A portfolio of small Python applications exploring financial workflows, transaction processing, data handling, decision logic, API integration, basic machine learning, text extraction, and file encryption.

**Author:** Eyad A. Soliman  
**GitHub:** https://github.com/EyadSoliman  
**Repository:** https://github.com/EyadSoliman/Python-Financial-Mini-Projects

These are independent learning projects and simulations. They do not connect to banks, move real money, provide regulated financial services, or represent production-grade fraud, risk, identity-verification, or security systems.

## Technical overview

| Project | Main technologies | Classification |
|---|---|---|
| Transaction Validator | Python, dictionaries, conditional rules, file logging | Rule-based validation |
| Currency Rate Fetcher | Python, Requests, ExchangeRate-API, fee calculations | External API integration |
| Budget Tracker CLI | Python, CLI, CSV-style file storage | Conventional application |
| Transfer Simulator | Python, logging, timestamps, generated IDs | Workflow simulation |
| Fraud Detector | Python, CSV, conditional rules | Rule-based flagging; not ML |
| Risk Scoring Engine | Python, CSV, weighted rule aggregation | Rule-based scoring; not ML |
| Multi-Currency Wallet Simulator | Python, classes, dictionaries | Object-oriented simulation |
| FX Rate Predictor | Python, Pandas, NumPy, manually implemented linear regression | Historical data analysis + basic classical ML |
| KYC Extractor (Text-Based) | Python, regular expressions | Pattern-based text extraction; not OCR or model-based NLP |
| Transfer Routing Engine | Python, weighted scoring and normalisation | Decision-logic simulation |
| Transfer Log Encryptor | Python, cryptography / Fernet, JSON | Encryption demonstration |

## Requirements

- Python 3.9 or later
- Install the external packages used by the projects:

~~~bash
python -m pip install -r requirements.txt
~~~

Most projects use only the Python standard library. The Currency Rate Fetcher uses requests, the Transfer Log Encryptor uses cryptography, and the FX Rate Predictor's analysis command uses pandas and numpy.

## Running the projects

Each project is a standalone folder. Open a terminal, change into the relevant project directory, and run its entry point.

Examples:

~~~bash
cd "Project 0-  Transaction Validator"
python "Transaction Validator.py"
~~~

~~~bash
cd "Project 7- FX Rate Predictor"
python main.py
~~~

~~~bash
cd "Project 8- KYC Extractor (Text-Based)"
python main.py
~~~

The other projects that have a main.py entry point can be launched with python main.py from their own directory.

## Project notes

### Currency Rate Fetcher: API key setup

The API key is read from the EXCHANGERATE_API_KEY environment variable. Do not commit API keys to this repository.

PowerShell:

~~~powershell
$env:EXCHANGERATE_API_KEY = "your_new_api_key"
python main.py
~~~

macOS / Linux:

~~~bash
export EXCHANGERATE_API_KEY="your_new_api_key"
python main.py
~~~

An example environment file is provided as .env.example for reference. The project does not automatically load .env files; set the environment variable in your shell or development environment.

### FX Rate Predictor

The project includes two separate commands:

~~~bash
python main.py
python analyze_fx_data.py USD EUR
~~~

The original prediction command uses a manually implemented ordinary least-squares linear regression formula. The analysis command uses pandas to load, clean, filter, sort, and summarise the CSV data. It uses NumPy arrays to calculate daily percentage changes, their average and standard deviation, and the observed minimum and maximum rates.

The included CSV contains only a few sample observations. The analysis is an educational exercise in data processing and descriptive statistics, not a reliable market forecast. The regression example does not include a train/test split, cross-validation, or model-performance metrics.

### KYC Extractor

This project uses regular expressions to extract values from a structured text file. It does not process scanned images, perform OCR, or use a trained NLP model.

### Fraud Detector and Risk Scoring Engine

Both projects use predefined conditions and rules. They do not train machine-learning models or learn from labelled fraud data.

### Transfer Routing Engine and simulators

The transfer routes, rates, costs, speeds, and reliability values are example data. The blockchain-labelled route is a simulation only; there is no blockchain integration or real payment execution.

### Transfer Log Encryptor

This project demonstrates local encryption with Fernet. On first run, it creates a local secret.key file inside its project folder. The key is excluded from Git by .gitignore.

**Keep a secure backup of the key.** If it is lost, encrypted records cannot be decrypted. This is an educational demonstration, not a production key-management system. Do not store real customer or financial data in this project.

## Repository hygiene

- API keys belong in environment variables, never source files.
- Local encryption keys, environment files, logs, generated bytecode, and encrypted runtime outputs are ignored by Git.
- Use synthetic sample data only. Do not commit personal, customer, or confidential information.

## Current scope

The repository contains small, independently developed projects. The strongest demonstrated areas are Python programming, modular application logic, file/CSV handling, one external API integration, rule-based decision systems, a basic linear regression implementation, regular-expression text extraction, and a Fernet encryption example.
