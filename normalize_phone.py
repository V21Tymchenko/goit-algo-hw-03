import re

def normalize_phone(phone):
    normalized_phone = re.sub(r"[^\d+]", "", phone)

    if normalized_phone.startswith("380"):
        normalized_phone = "+" + normalized_phone

    elif not normalized_phone.startswith("+"):
        normalized_phone = "+38" + normalized_phone

    return normalized_phone

print(normalize_phone("(050)8889900"))