
# Partie 1 : Classe avec __enter__ et __exit__

from pathlib import Path

class TempFileManager:
    def __enter__(self):
        self.path = Path("temp.txt")
        self.file = self.path.open("w+")
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.file.close()
        self.path.unlink()


with TempFileManager() as f:
    f.write("Contenu temporaire")


# Partie 2 : contextlib.contextmanager

from contextlib import contextmanager
from pathlib import Path

@contextmanager
def temp_file():
    path = Path("temp2.txt")
    f = path.open("w+")
    try:
        yield f
    finally:
        f.close()
        path.unlink()


with temp_file() as f:
    f.write("Autre texte")


# Partie 3 : ExitStack

from contextlib import ExitStack

paths = ["f1.txt", "f2.txt", "f3.txt"]

with ExitStack() as stack:
    files = [stack.enter_context(open(p, "w")) for p in paths]
    for f in files:
        f.write("Test ExitStack")
