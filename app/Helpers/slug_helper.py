import re
import unicodedata

def generate_slug(input_string):
    # Normalize the string to NFKD form
    normalized_string = unicodedata.normalize('NFKD', input_string)
    # Encode to ASCII bytes, ignore errors
    ascii_bytes = normalized_string.encode('ascii', 'ignore')
    # Decode back to string
    ascii_string = ascii_bytes.decode('ascii')
    # Replace non-alphanumeric characters with hyphens
    slug = re.sub(r'[^a-zA-Z0-9]+', '-', ascii_string)
    # Convert to lowercase and strip hyphens from the ends
    slug = slug.lower().strip('-')
    return slug