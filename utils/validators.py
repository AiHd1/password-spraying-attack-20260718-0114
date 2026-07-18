import re
from urllib.parse import urlparse

def validate_url(url: str):
    try:
        result = urlparse(url)
        if all([result.scheme, result.netloc]):
            return True
        raise ValueError(f"Invalid URL: {url}")
    except ValueError as e:
        raise ValueError(e)

def validate_file(file_path: str):
    try:
        with open(file_path, 'r') as f:
            if not f.readable():
                raise ValueError(f"File is not readable: {file_path}")
    except IOError as e:
        raise ValueError(f"File error: {file_path}. {e}")