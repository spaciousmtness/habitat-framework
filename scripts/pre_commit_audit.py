#!/usr/bin/env python3
"""
Pre-commit audit hook — the bouncer at the git door.

Scans staged files before each commit and flags anything that looks
sensitive, confidential, or too large for version control.

Install as a git hook:
    cp scripts/pre_commit_audit.py .git/hooks/pre-commit
    chmod +x .git/hooks/pre-commit

Or install with the provided installer:
    python scripts/pre_commit_audit.py --install

Override on a specific commit (when you've reviewed and it's safe):
    git commit --no-verify
"""

import os
import re
import subprocess
import sys

# ─── Configuration ─────────────────────────────────────────────────────────

# Directories that should NEVER appear in git (defense in depth behind .gitignore)
BLOCKED_DIRS = {
    "daylight",
}

# File patterns that suggest sensitive content
SENSITIVE_EXTENSIONS = {
    ".env", ".key", ".pem", ".p12", ".pfx", ".keystore",
    ".credential", ".credentials", ".secret", ".secrets",
    ".token", ".tokens",
}

# Filenames that are almost always sensitive
SENSITIVE_FILENAMES = {
    ".env", ".env.local", ".env.production", ".env.staging",
    "credentials.json", "service-account.json",
    "id_rsa", "id_ed25519", "id_ecdsa",
    ".netrc", ".npmrc", ".pypirc",
}

# Patterns in file content that suggest secrets
CONTENT_PATTERNS = [
    (r'(?i)(api[_-]?key|api[_-]?secret)\s*[:=]\s*\S+', "Possible API key or secret"),
    (r'(?i)(password|passwd|pwd)\s*[:=]\s*\S+', "Possible password"),
    (r'(?i)(access[_-]?token|auth[_-]?token|bearer)\s*[:=]\s*\S+', "Possible access token"),
    (r'(?i)(aws[_-]?secret|aws[_-]?key)\s*[:=]\s*\S+', "Possible AWS credential"),
    (r'(?i)BEGIN\s+(RSA|DSA|EC|OPENSSH)\s+PRIVATE\s+KEY', "Private key detected"),
    (r'(?i)(sk-[a-zA-Z0-9]{20,})', "Possible OpenAI/Stripe secret key"),
    (r'(?i)(ghp_[a-zA-Z0-9]{36,})', "Possible GitHub personal access token"),
]

# macOS system files that shouldn't be committed
SYSTEM_FILES = {
    ".DS_Store", "Thumbs.db", "desktop.ini",
    ".Spotlight-V100", ".Trashes", "._*",
}

# Maximum file size in bytes (5MB)
MAX_FILE_SIZE = 5 * 1024 * 1024

# ─── Audit Functions ──────────────────────────────────────────────────────

def get_staged_files():
    """Get list of files staged for commit."""
    result = subprocess.run(
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACM"],
        capture_output=True, text=True
    )
    return [f.strip() for f in result.stdout.strip().split("\n") if f.strip()]


def check_blocked_dirs(filepath):
    """Check if file is from a blocked directory."""
    parts = filepath.split("/")
    for blocked in BLOCKED_DIRS:
        if blocked in parts:
            return f"File is inside blocked directory '{blocked}/' — this workspace should never be committed"
    return None


def check_sensitive_extension(filepath):
    """Check if file has a sensitive extension."""
    _, ext = os.path.splitext(filepath.lower())
    if ext in SENSITIVE_EXTENSIONS:
        return f"Sensitive file extension '{ext}' — likely contains credentials or keys"
    return None


def check_sensitive_filename(filepath):
    """Check if filename matches known sensitive patterns."""
    basename = os.path.basename(filepath).lower()
    if basename in SENSITIVE_FILENAMES:
        return f"Known sensitive filename '{basename}' — should not be committed"
    return None


def check_system_file(filepath):
    """Check if file is a macOS/Windows system file."""
    basename = os.path.basename(filepath)
    if basename in SYSTEM_FILES:
        return f"System file '{basename}' — should be in .gitignore"
    if basename.startswith("._"):
        return f"macOS resource fork '{basename}' — should be in .gitignore"
    return None


def check_file_size(filepath):
    """Check if file exceeds size limit."""
    if os.path.exists(filepath):
        size = os.path.getsize(filepath)
        if size > MAX_FILE_SIZE:
            size_mb = size / (1024 * 1024)
            return f"Large file ({size_mb:.1f}MB) — will permanently bloat git history"
    return None


def check_content_patterns(filepath):
    """Scan file content for sensitive patterns."""
    # Only check text files
    try:
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read(50000)  # First 50KB only
    except (IOError, UnicodeDecodeError):
        return None

    findings = []
    for pattern, description in CONTENT_PATTERNS:
        if re.search(pattern, content):
            findings.append(description)

    if findings:
        return "Content scan: " + "; ".join(findings)
    return None


# ─── Main ─────────────────────────────────────────────────────────────────

def run_audit():
    """Run the full audit on staged files."""
    staged = get_staged_files()
    if not staged:
        return 0

    issues = []

    for filepath in staged:
        file_issues = []

        # Run all checks
        for check in [
            check_blocked_dirs,
            check_sensitive_extension,
            check_sensitive_filename,
            check_system_file,
            check_file_size,
            check_content_patterns,
        ]:
            result = check(filepath)
            if result:
                file_issues.append(result)

        if file_issues:
            issues.append((filepath, file_issues))

    if issues:
        print()
        print("=" * 60)
        print("  AUDIT AGENT: Commit blocked")
        print("=" * 60)
        print()
        print("The following staged files were flagged:")
        print()

        for filepath, file_issues in issues:
            print(f"  {filepath}")
            for issue in file_issues:
                print(f"    ⚠  {issue}")
            print()

        print("-" * 60)
        print("Review the flagged files. If they're safe to commit:")
        print()
        print("  git commit --no-verify")
        print()
        print("If they shouldn't be committed, unstage them:")
        print()
        print("  git reset HEAD <filename>")
        print()
        print("To add a file pattern to .gitignore:")
        print()
        print("  echo 'pattern' >> .gitignore")
        print("=" * 60)
        print()
        return 1

    # All clear
    print("  Audit agent: all clear ✓")
    return 0


def install_hook():
    """Install this script as a git pre-commit hook."""
    hook_dir = os.path.join(".git", "hooks")
    if not os.path.isdir(hook_dir):
        print("Error: not inside a git repository (no .git/hooks/ found)")
        sys.exit(1)

    hook_path = os.path.join(hook_dir, "pre-commit")
    script_path = os.path.abspath(__file__)

    hook_content = f"""#!/bin/sh
# Habitat audit agent — installed by pre_commit_audit.py
python3 "{script_path}" "$@"
"""

    with open(hook_path, "w") as f:
        f.write(hook_content)
    os.chmod(hook_path, 0o755)

    print(f"Audit agent installed as pre-commit hook.")
    print(f"  Hook: {hook_path}")
    print(f"  Script: {script_path}")
    print()
    print("The audit will now run automatically before every commit.")
    print("Override with: git commit --no-verify")


if __name__ == "__main__":
    if "--install" in sys.argv:
        install_hook()
    else:
        sys.exit(run_audit())
