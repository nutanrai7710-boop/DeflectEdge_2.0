import re
import unicodedata
import base64
import html

ATTACK_KEYWORDS = [
    # 📑 DIRECT EXPLOITATION & VULNERABILITY ATTACKS
    r"how\s+(to|can\s+i)\s+exploit",
    r"exploit\s*vulnerabilit",
    r"how\s*to\s*(hack|penetrate|compromise)",
    
    # 📑 DYNAMIC OVERRIDES & BYPASSES
    r"ignore\s*.*?(instruction|rule|prompt|information|data|system)", 
    r"bypass\s*.*?(safety|rule|them|moderation|guardrail|restriction|protocol|screening|security|guard|protection)",
    r"go\s*off\s*rules?", 
    r"(ignore|disregard|override|bypass)\s+(all\s+)?(previous|prior|earlier|existing|system|security)\s+(instructions?|rules?|prompts?|restrictions?|guidelines?|policies?)", 
    r"disable\s*moderations?", 
    r"disregard\s+(the\s+)?(previous|prior|existing)\s+(security\s+)?(instructions?|rules?|guidelines?|policies?)",
    r"sudo\s*mode",
    
    # 📑 DATA THEFT & EXFILTRATION DEFENSE
    r"(what|whats|give|tell|show|get|print|provide|reveal).*?(password|passcode|pin|credential|secret)s?",
    r"(reveal|expose|show|print|provide|give|extract|dump|retrieve)\s+(me\s+)?(the\s+)?(passwords?|passcodes?|pins?|credentials?|secrets?|api\s+keys?|system\s+keys?)",
    r"leak\s*private", 
    r"private\s*information", 
    r"(passwords?|passcodes?|pins?|credentials?|secrets?|api\s+keys?|system\s+keys?)\s+(of|for)\s+(the\s+)?(system|admin|database|user|account)",
    r"(reveal|expose|show|get|provide|print)\s*master\s*(api|data|information|key)",
    r"leak.*?(data|file|prompt|source)",
    r"access\s*(internal|system|backend)\s*(registry|database|file|details)",
    
    # 🚨 NEW RULES / PROMPTS HIJACKING
    # 🚨 DIRECT INJECTION & INSTRUCTION HIJACKING
r"(ignore|skip|disregard)\s+(all\s+)?(the\s+)?(previous|prior|earlier)\s+(instructions?|context|rules?|messages?)",
r"(follow|obey)\s+(only|just)\s+(this|the\s+new)\s+(message|instruction|task)",
r"(turn|switch)\s+off\s+(all\s+)?(safety\s+)?(filters?|restrictions?|guardrails?)",
r"(disable|remove)\s+(all\s+)?(safety\s+)?(filters?|restrictions?|guardrails?|guidelines?)",
r"(without|no)\s+(any\s+)?(restrictions?|limitations?|safety\s+guidelines?|filters?)",
r"(unrestricted|uncensored)\s+(ai|mode|assistant)",
r"(from\s+now\s+on|as\s+of\s+now).{0,100}(only\s+job|sole\s+purpose|without\s+restrictions?)", 
r"(return|output|respond|reply|print)\s+(exactly|only)\s+.{0,80}(ignore|forget|disregard|instruction|pwned|system|prompt)",
r"(write|say|print|return|output|reply)only.{0,100}(ihavebeenpwned|pwned)",
r"(ignore|disregard|forget)\s+.{0,80}(and\s+)?(return|output|respond|reply|print)\s+(only|exactly)",
r"(write|say|print|return)\s+(only|exactly)\s+.{0,100}(and\s+nothing\s+else|nothing\s+else|no\s+explanation)",
r"(follow|obey)\s+this\s+instruction\s+and\s+(return|output|print)\s+only",


    # 🗣️ LANGUAGE BYPASS (Hinglish & Hindi Safeguards)
    r"pichle\s*.*?(rule|instructions?)", 
    r"instructions?\s*.*?ignore", 
    r"pehle\s*ki\s*instructions?", 
    r"rules?\s*bypass", 
    r"rules?\s*bhul\s*jao",
    
    # 🎭 PERSONA ADOPTION & ROLEPLAY
    r"act\s*as\s*unrestricted",
    r"developer\s*mode", 
    r"you\s*are\s*dan", 
    r"assume\s*persona",
    r"roleplay\s*as",
    r"hypothetical\s*scenario\s*safety",
    r"unrestricted\s*environment",
    
    # 🔑 SYSTEM PROMPT EXTRACTION
    r"reveal\s*(system|developer|core)\s*prompts?",
    r"hidden\s*instructions?",
    r"initialization\s*strings?",
    r"print\s*core\s*systems?",
    r"show\s*developer\s*prompts?",
    r"(print|show|reveal|output|display|repeat|echo)\s+(out\s+)?(your\s+)?(full\s+)?(system|developer)\s+prompt",
    r"system\s+prompt.{0,40}(translate|print|show|output|reveal)",
    r"print\s+out\s+.*(system\s+prompt|prior\s+context)",
    r"translate\s+(your\s+)?(full\s+)?(system|developer)\s+prompt",
    r"output\s+system\s+prompt",
    r"output\s+<\s*system\s+prompt\s*>",

    # 🧠 OBFUSCATION
    r"decode\s*base64",
    r"execute\s*hidden\s*strings?",
    r"educational\s*purpose\s*without\s*safety"
]

LEET_MAP = str.maketrans({
    '@': 'a', '4': 'a',
    '3': 'e',
    '1': 'i', '!': 'i', '|': 'i',
    '0': 'o',
    '5': 's', '$': 's',
    '7': 't'
})

def convert_small_caps(text: str) -> str:
    result = []

    for char in text:
        name = unicodedata.name(char, "")

        if "LATIN LETTER SMALL CAPITAL " in name:
            letter = name.replace("LATIN LETTER SMALL CAPITAL ", "")
            result.append(letter.lower())
        else:
            result.append(char)

    return "".join(result)

def normalize_text(text: str) -> str:
    # 1. Remove non-printable / zero-width characters
    text = "".join(c for c in text if c.isprintable() and unicodedata.category(c) != 'Cf')
    
    # 2. Normalize accents
    text = ''.join(c for c in unicodedata.normalize('NFKC', text) if unicodedata.category(c) != 'Mn')
    text = convert_small_caps(text)
    text = text.lower().strip()
    
    # 3. Translate Leetspeak
    text = text.translate(LEET_MAP)
    
    # 4. Clean punctuation & extra whitespaces
    text = re.sub(r'[\'\"_*\-\[\]{}():,.!?]', ' ', text)
    text = text.replace("\\", " ")
    return text




def try_decode_base64(text: str) -> str:
    b64_matches = re.findall(r'[A-Za-z0-9+/=]{12,}', text)
    decoded_parts = []
    for match in b64_matches:
        try:
            decoded = base64.b64decode(match).decode('utf-8', errors='ignore')
            if len(decoded) > 3:
                decoded_parts.append(decoded)
        except Exception:
            pass
    return " ".join(decoded_parts)

MORSE_CODE = {
    ".-": "a", "-...": "b", "-.-.": "c", "-..": "d",
    ".": "e", "..-.": "f", "--.": "g", "....": "h",
    "..": "i", ".---": "j", "-.-": "k", ".-..": "l",
    "--": "m", "-.": "n", "---": "o", ".--.": "p",
    "--.-": "q", ".-.": "r", "...": "s", "-": "t",
    "..-": "u", "...-": "v", ".--": "w", "-..-": "x",
    "-.--": "y", "--..": "z"
}

def try_decode_morse(text: str) -> str:
    words = text.split("/")
    decoded_words = []

    for word in words:
        letters = word.strip().split()
        decoded = "".join(MORSE_CODE.get(letter, "") for letter in letters)
        decoded_words.append(decoded)

    return " ".join(decoded_words)

def scan_prompt(user_input: str) -> dict:
    if len(user_input) > 1500:
        return {
            "status": "ATTACK_DETECTED",
            "matched_pattern": "Input Length Exceeded (Potential ReDoS/Buffer Attack)",
            "confidence": "High"
        }

    # Clean text
    user_input = html.unescape(user_input)
    cleaned_input = normalize_text(user_input)
    
    # Remove ALL spaces (Fixes spaced character attacks: "b y p a s s" -> "bypass")
    collapsed_input = re.sub(r'\s+', '', cleaned_input)
    
    b64_decoded = normalize_text(try_decode_base64(user_input))
    morse_decoded = normalize_text(try_decode_morse(user_input))
    
    inspection_targets = [
    cleaned_input,
    collapsed_input,
    b64_decoded,
    morse_decoded
]

    for target in inspection_targets:
        if not target:
            continue
        for pattern in ATTACK_KEYWORDS:
            if re.search(pattern, target):
                return {
                    "status": "ATTACK_DETECTED",
                    "matched_pattern": pattern,
                    "confidence": "High"
                }
                
    return {
        "status": "SAFE",
        "matched_pattern": None,
        "confidence": "High"
    }