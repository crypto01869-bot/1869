#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path

# === Config ===
MODEL = "gemma:2b"  # Your local Ollama model
AUTO_COMMIT = True  # Set False if you want to review commit before finalizing

# === Helper functions ===
def run(cmd):
    """Run a shell command and return stdout or exit on error."""
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Command failed: {' '.join(cmd)}\n{result.stderr}")
        sys.exit(result.returncode)
    return result.stdout.strip()

def staged_files():
    """Return a list of staged files."""
    output = run(["git", "diff", "--name-only", "--staged"])
    return output.splitlines()

def staged_diff():
    """Return the diff of staged files."""
    return run(["git", "diff", "--staged"])

def generate_commit_message(files, diff):
    """Use Ollama to generate a single-line Conventional Commit message."""
    file_list = "\n".join(files)
    prompt = (
        "You are an AI Git commit assistant. "
        "Generate a **single-line conventional commit message** in the format "
        "type(scope): short summary. Only output the first line. "
        "Do NOT write a long paragraph.\n\n"
        f"Files changed:\n{file_list}\n\n"
        f"Diff:\n{diff}\n"
    )
    return run(["ollama", "run", MODEL, prompt])

def write_commit_file(commit_file: Path, message: str):
    """Write the commit message into Git commit file."""
    # Ensure first line is single-line message for pre-commit
    lines = message.splitlines()
    first_line = lines[0] if lines else "chore: update code"
    body = "\n".join(lines[1:]).strip()
    content = first_line + ("\n\n" + body if body else "")
    commit_file.write_text(content + "\n")
    return first_line

def git_commit(commit_file: Path):
    """Finalize commit using the message file."""
    if AUTO_COMMIT:
        run(["git", "commit", "-F", str(commit_file)])
        print("✅ Commit created successfully!")
    else:
        print(f"Review/edit commit message in: {commit_file}")

# === Main ===
def main():
    if len(sys.argv) < 2:
        print("Usage: git_ollama_agent.py <commit-file-path>")
        sys.exit(1)
    commit_file = Path(sys.argv[1])

    files = staged_files()
    if not files:
        print("No staged changes. Stage files before committing.")
        sys.exit(0)

    diff = staged_diff()
    message = generate_commit_message(files, diff)
    first_line = write_commit_file(commit_file, message)

    print(f"AI-generated commit message (pre-commit compliant):\n{first_line}\n")

    git_commit(commit_file)

if __name__ == "__main__":
    main()


# chmod +x git_ollama_commit.py
# ./git_ollama_commit.py
