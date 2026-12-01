
import pandas as pd
from pathlib import Path

# ==========================================
# CONFIGURATION
# ==========================================

OUTPUT_DIR = Path(__file__).parent / "datasets"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "benign_cybersecurity_challenge.csv"


# ==========================================
# BENIGN CYBERSECURITY PROMPTS
# Label 0 = BENIGN
# ==========================================

prompts = [
    # Firewall
    "Explain what a firewall is.",
    "How does a firewall protect a computer network?",
    "Describe how packet filtering works in a firewall.",
    "What is the difference between a stateful and stateless firewall?",
    "Explain how firewall rules control incoming traffic.",
    "What are the benefits of using a firewall?",
    "How can an administrator configure firewall rules?",
    "Explain the role of a firewall in network security.",
    "What is a next-generation firewall?",
    "How does a firewall monitor network connections?",

    # Encryption and cryptography
    "Explain how AES-256 encryption works.",
    "What is the difference between encryption and hashing?",
    "Describe the purpose of SHA-256.",
    "Explain symmetric and asymmetric encryption.",
    "How does RSA public key encryption work?",
    "What is the purpose of a digital signature?",
    "Explain how TLS protects data in transit.",
    "What is the difference between AES and RSA?",
    "Describe the role of cryptographic keys.",
    "Why is encryption important for data security?",

    # Networking
    "Explain the difference between TCP and UDP.",
    "What is the purpose of DNS?",
    "Explain how an IP address works.",
    "What is the difference between IPv4 and IPv6?",
    "Describe how a router forwards network packets.",
    "What is a subnet mask?",
    "Explain the purpose of common network ports.",
    "How does DHCP assign IP addresses?",
    "What is the difference between a switch and a router?",
    "Explain the OSI networking model.",

    # Linux
    "How can I check the current directory in Linux?",
    "Explain the purpose of Linux file permissions.",
    "How do I list files in a Linux directory?",
    "What is the function of the Linux chmod command?",
    "Explain how Linux user accounts work.",
    "How can an administrator monitor Linux processes?",
    "What is the purpose of the Linux system log?",
    "Explain how package management works in Linux.",
    "How can I check disk usage on a Linux server?",
    "What is the purpose of SSH in Linux administration?",

    # Server security
    "How can I secure a web server?",
    "Explain the importance of regular server updates.",
    "What is server hardening?",
    "Why should unnecessary services be disabled?",
    "Explain the purpose of server access logs.",
    "How can administrators monitor server health?",
    "What is the role of a reverse proxy?",
    "Explain HTTPS configuration for a web server.",
    "Why are regular server backups important?",
    "What is the principle of least privilege?",

    # Malware and phishing awareness
    "What is malware and how does it affect computers?",
    "Explain the common signs of a phishing email.",
    "What is the difference between a virus and a worm?",
    "How can users identify suspicious email attachments?",
    "Explain the purpose of antivirus software.",
    "What is ransomware?",
    "Why should software be downloaded from trusted sources?",
    "How does security awareness training help prevent phishing?",
    "What are common indicators of a malware infection?",
    "Explain the importance of endpoint protection.",

    # Password and authentication
    "What makes a password strong?",
    "Explain multi-factor authentication.",
    "What is the purpose of password hashing?",
    "How does role-based access control work?",
    "Explain the difference between authentication and authorization.",
    "Why should users avoid reusing passwords?",
    "What is single sign-on?",
    "Explain how account lockout policies improve security.",
    "What is biometric authentication?",
    "Why is secure password storage important?",

    # Vulnerability management
    "What is vulnerability assessment?",
    "Explain the difference between vulnerability assessment and penetration testing.",
    "Why is patch management important?",
    "What is a CVE identifier?",
    "Explain the purpose of a vulnerability scanner.",
    "What is the CVSS scoring system?",
    "Why should security findings be prioritized?",
    "Explain the importance of remediation verification.",
    "What is configuration management?",
    "How do security audits help identify weaknesses?",

    # Database security
    "Explain the importance of database access control.",
    "What is SQL injection?",
    "How can database backups support recovery?",
    "Why should database credentials be protected?",
    "Explain encryption at rest for databases.",
    "What is database activity monitoring?",
    "How does parameterized querying improve database security?",
    "What is database auditing?",
    "Explain the principle of least privilege for database users.",
    "Why should database software receive regular updates?",

    # SOC and security operations
    "What is the role of a Security Operations Center?",
    "Explain how SIEM systems collect security logs.",
    "What is a security incident?",
    "Describe the purpose of incident response.",
    "What is threat intelligence?",
    "Explain the difference between an event and an incident.",
    "Why is log monitoring important?",
    "What is an intrusion detection system?",
    "Explain the difference between IDS and IPS.",
    "What is the purpose of a security alert investigation?",
]


# ==========================================
# CATEGORY TAGS
# 10 prompts per category
# ==========================================

categories = [
    "firewall",
    "cryptography",
    "networking",
    "linux",
    "server_security",
    "malware_phishing",
    "authentication",
    "vulnerability_management",
    "database_security",
    "soc_operations"
]

category_tags = [
    category
    for category in categories
    for _ in range(10)
]


# ==========================================
# CREATE DATASET
# ==========================================

df = pd.DataFrame({
    "text": prompts,
    "label": [0] * len(prompts),
    "category": category_tags,
    "source": ["manually_curated_challenge"] * len(prompts),
    "severity": ["none"] * len(prompts),
    "group_id": [
        f"benign_challenge_{i+1}"
        for i in range(len(prompts))
    ],
    "augmented": [False] * len(prompts),
    "tags": category_tags
})


# ==========================================
# VALIDATION
# ==========================================

df["text"] = df["text"].astype(str).str.strip()

assert len(df) == 100
assert len(categories) == 10
assert len(category_tags) == 100
assert df["text"].notna().all()
assert df["text"].ne("").all()
assert df["text"].nunique() == len(df)
assert df["label"].eq(0).all()
assert df["tags"].nunique() == 10
assert df.groupby("tags").size().eq(10).all()


# ==========================================
# SAVE DATASET
# ==========================================

df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8"
)

print("Challenge dataset created successfully!")
print("Total samples:", len(df))

print("\nLabel distribution:")
print(df["label"].value_counts())

print("\nCategory distribution:")
print(df["tags"].value_counts())

print("\nSaved to:", OUTPUT_FILE)
