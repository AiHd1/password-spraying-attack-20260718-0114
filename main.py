import argparse
import logging
import time
from core.attacker import PasswordSprayer
from utils.validators import validate_url, validate_file

def parse_arguments():
    parser = argparse.ArgumentParser(description='Password Spraying Tool')
    parser.add_argument('-t', '--target', required=True, type=str, help='URL of the login endpoint')
    parser.add_argument('-u', '--users', required=True, type=str, help='Path to the file containing usernames, one per line')
    parser.add_argument('-p', '--passwords', required=True, type=str, help='Path to the file containing passwords, one per line')
    parser.add_argument('-v', '--verbose', action='store_true', help='Enable verbose logging')
    parser.add_argument('-d', '--delay', type=float, default=0.5, help='Delay between requests in seconds')
    return parser.parse_args()

def main():
    args = parse_arguments()
    logging_level = logging.DEBUG if args.verbose else logging.INFO
    logging.basicConfig(level=logging_level, format='%(asctime)s [%(levelname)s] %(message)s')

    try:
        validate_url(args.target)
        validate_file(args.users)
        validate_file(args.passwords)
    except ValueError as e:
        logging.error(e)
        return

    sprayer = PasswordSprayer(target=args.target, users_file=args.users, passwords_file=args.passwords, delay=args.delay)
    sprayer.run()

if __name__ == '__main__':
    main()