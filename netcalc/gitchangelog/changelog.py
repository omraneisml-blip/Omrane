import subprocess

def get_commits():
    result = subprocess.run(
        ["git", "log", "--pretty=format:%h - %s (%an)"],
        capture_output=True,
        text=True
    )
    return result.stdout.splitlines()

def generate():
    commits = get_commits()

    with open("CHANGELOG.md", "w") as f:
        f.write("# Changelog\n\n")
        for c in commits:
            f.write(f"- {c}\n")

    print("CHANGELOG.md generated")

if __name__ == "__main__":
    generate()
