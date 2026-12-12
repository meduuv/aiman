import re
from pathlib import Path


class Workspace:
    def __init__(self, root: Path):
        self.root = root.expanduser().resolve()
        self.root.mkdir(parents=True, exist_ok=True)

    def resolve(self, relative_path: str) -> Path:
        candidate = (self.root / relative_path).resolve()
        if candidate != self.root and self.root not in candidate.parents:
            raise ValueError("Workspace paths must stay inside AI man's workspace.")
        return candidate

    def list_files(self, limit: int = 80) -> list[str]:
        items = []
        for path in sorted(self.root.rglob("*")):
            if path.is_file() and not any(part.startswith(".") for part in path.relative_to(self.root).parts):
                items.append(path.relative_to(self.root).as_posix())
                if len(items) >= limit:
                    break
        return items

    def read_text(self, relative_path: str) -> str:
        path = self.resolve(relative_path)
        if not path.is_file():
            raise FileNotFoundError(relative_path)
        if path.stat().st_size > 250_000:
            raise ValueError("File is too large to read.")
        return path.read_text(encoding="utf-8")

    def write_note(self, relative_path: str, content: str, append: bool = False) -> str:
        path = self.resolve(relative_path)
        if path.suffix.lower() not in {".md", ".txt", ".json", ".csv"}:
            raise ValueError("The workspace currently accepts only text and data notes.")
        if len(content) > 30_000:
            raise ValueError("Generated note exceeds the 30 KB limit.")
        path.parent.mkdir(parents=True, exist_ok=True)
        if append and path.exists():
            with path.open("a", encoding="utf-8") as handle:
                handle.write("\\n\\n" + content)
        else:
            path.write_text(content, encoding="utf-8")
        return path.relative_to(self.root).as_posix()
