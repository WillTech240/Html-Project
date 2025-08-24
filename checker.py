import random
import re
import string

# ---------- Config ----------
SERIAL_REGEX = re.compile(r"^25\d{2}000\d{5}$")  # 25##000#####
PIN_REGEX    = re.compile(r"^[0-9][A-Z]{3}[0-9]{3}[A-Z][0-9]{4}$")  # DLLLDDDLLDDD
SECRET_SALT  = 0  # change this integer to alter mapping while staying deterministic

# ---------- Helpers ----------
def num_to_letter(n: int) -> str:
    return chr(ord('A') + (n % 26))

def validate_serial(serial: str) -> bool:
    return bool(SERIAL_REGEX.fullmatch(serial))

def validate_pin(pin: str) -> bool:
    return bool(PIN_REGEX.fullmatch(pin))

# ---------- Core mapping: serial -> pin ----------
def pin_from_serial(serial: str, salt: int = SECRET_SALT) -> str:
    """
    Deterministically derive PIN in pattern DLLLDDDLLDDD from serial '25##000#####'.
    Positions (digits):
        s[0]=2,s[1]=5,s[2]=a,s[3]=b,s[4]=0,s[5]=0,s[6]=0,s[7]=c,s[8]=d,s[9]=e,s[10]=f,s[11]=g
    """
    if not validate_serial(serial):
        raise ValueError("Invalid serial: expected 12 digits in format 25##000#####")

    digits = [int(ch) for ch in serial]
    a, b = digits[2], digits[3]
    c, d, e, f, g = digits[7], digits[8], digits[9], digits[10], digits[11]
    ssum = sum(digits) + (salt % 97)

    # D L L L D D D L D D D D  -> DLLLDDDLLDDD
    D1 = (ssum % 10)
    L1 = num_to_letter(a * 10 + b + 2 + salt)
    L2 = num_to_letter(c * 10 + d + 5 + salt)
    L3 = num_to_letter(e * 10 + f + g + salt)
    D2 = a
    D3 = b
    D4 = (c + d + salt) % 10
    L4 = num_to_letter(a + e + g + 25 + salt)

    # Last 4 digits: compact checksum across blocks (stable, reproducible)
    block1 = a * 10 + b
    block2 = c * 10000 + d * 1000 + e * 100 + f * 10 + g
    last4_num = (block1 * 97 + block2 * 37 + ssum * 11) % 10000
    last4 = f"{last4_num:04d}"

    return f"{D1}{L1}{L2}{L3}{D2}{D3}{D4}{L4}{last4}"

# ---------- Serial generator ----------
def generate_serial() -> str:
    """
    Serial format: 25##000##### (12 digits)
    """
    pre2 = f"{random.randint(0, 99):02d}"   # two digits after '25'
    post5 = f"{random.randint(0, 99999):05d}"  # five digits after '000'
    return f"25{pre2}000{post5}"

# ---------- Batch utilities ----------
def generate_cards(n: int, ensure_unique: bool = True):
    """
    Generate n (serial, pin) pairs. If ensure_unique, avoid duplicate serials within the batch.
    PIN is derived from serial (unique if serial is unique).
    """
    seen = set()
    cards = []
    while len(cards) < n:
        s = generate_serial()
        if not ensure_unique or s not in seen:
            seen.add(s)
            p = pin_from_serial(s)
            cards.append((s, p))
    return cards

def pair_matches(serial: str, pin: str) -> bool:
    """Check if a given pin is the correct one for the serial (under this mapping)."""
    try:
        return pin.upper() == pin_from_serial(serial)
    except ValueError:
        return False

# ---------- Demo ----------
if __name__ == "__main__":
    # Example: compute PIN for your sample serial (will follow THIS mapping)
    sample_serial = "255800013986"  # 25 58 000 13986
    if validate_serial(sample_serial):
        print("Sample PIN for", sample_serial, "->", pin_from_serial(sample_serial))
    else:
        print("Sample serial is not in 25##000##### format")

    # Generate a few cards
    for i, (s, p) in enumerate(generate_cards(3), 1):
        print(f"{i}. Serial: {s} | PIN: {p}")
