# Password Spraying Tool

## Description
This tool is designed to perform password spraying attacks against a list of credentials against a specified service. It is intended for authorized penetration testing and security research only.

## Install
1. Clone the repository:
   ```
   git clone https://github.com/your-repo/password-sprayer.git
   cd password-sprayer
   ```
2. Install the requirements:
   ```
   pip install -r requirements.txt
   ```

## Usage Examples
```
python main.py -t https://example.com/login -u users.txt -p common_passwords.txt
```

## Options
- `-t, --target`: URL of the login endpoint.
- `-u, --users`: Path to the file containing usernames, one per line.
- `-p, --passwords`: Path to the file containing passwords, one per line.
- `-v, --verbose`: Enable verbose logging.
- `-d, --delay`: Delay between requests in seconds.

## Disclaimer
This tool is for educational purposes ONLY. Unauthorized access to computer systems is illegal. Use this tool at your own risk and with explicit permission from the system owner.