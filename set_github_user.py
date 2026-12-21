"""If your GitHub user name is not 'umeshmeena', run:  python set_github_user.py YOUR_NAME
It rewrites the Open-in-Colab links in every README file."""
import sys
from pathlib import Path
new = sys.argv[1]
for f in Path(__file__).parent.rglob("README.md"):
    s = f.read_text()
    f.write_text(s.replace("github/umeshmeena/", f"github/{new}/"))
print("Links now point to github.com/" + new)
