#!/usr/bin/env python3
import subprocess, sys
from pathlib import Path

MODEL = "gemma:2b"
AUTO_COMMIT = True

def run(cmd):
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(res.stderr)
        sys.exit(res.returncode)
    return res.stdout.strip()

def staged_files():
    return run(["git", "diff", "--name-only", "--staged"]).splitlines()

def staged_diff():
    return run(["git", "diff", "--staged"])

def generate_commit_message(files, diff):
    file_list = "\n".join(files)
    prompt = (
        "You are an AI Git commit assistant. "
        "Generate a **single-line conventional commit message** in the format "
        "type(scope): short summary. Only output the first line.\n\n"
        f"Files changed:\n{file_list}\nDiff:\n{diff}\n"
    )
    return run(["ollama", "run", MODEL, prompt])

def write_commit_file(commit_file: Path, message: str):
    lines = message.splitlines()
    first_line = lines[0] if lines else "chore: update code"
    body = "\n".join(lines[1:]).strip()
    content = first_line + ("\n\n" + body if body else "")
    commit_file.write_text(content + "\n")
    return first_line

def git_commit(commit_file: Path):
    if AUTO_COMMIT:
        run(["git", "commit", "-F", str(commit_file)])
        print("✅ Commit created successfully!")
    else:
        print(f"Review/edit commit message in: {commit_file}")

def main():
    if len(sys.argv) < 2:
        print("Usage: git_ollama_commit.py <commit-file-path>")
        sys.exit(1)
    commit_file = Path(sys.argv[1])

    files = staged_files()
    if not files:
        print("No staged changes. Stage files before committing.")
        sys.exit(0)

    diff = staged_diff()
    message = generate_commit_message(files, diff)
    first_line = write_commit_file(commit_file, message)
    print(f"AI-generated commit message: {first_line}")
    git_commit(commit_file)

if __name__ == "__main__":
    main()
