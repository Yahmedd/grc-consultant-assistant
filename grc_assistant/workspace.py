"""Client workspaces: one folder per client under workspaces/.

Only the two fictional demos (velmora, brightlane) are published. Every other workspace
is ignored by git, so real client data stays on this machine.
"""
import json
from pathlib import Path, PureWindowsPath

ROOT = Path(__file__).resolve().parent.parent
WORKSPACES = ROOT / "workspaces"
KNOWLEDGE = ROOT / "knowledge"


def inside(folder, name):
    """Path of a file named in a client's file, or None if it would leave the folder.

    The name is checked as text first, so a network path is never even contacted.
    """
    p = PureWindowsPath(name)  # understands both slash directions, on every system
    if p.drive or p.root or ".." in p.parts or ":" in name:
        return None
    path = folder.joinpath(*p.parts)
    return path if path.resolve().is_relative_to(folder.resolve()) else None


class Workspace:
    def __init__(self, slug):
        self.slug = slug
        self.dir = WORKSPACES / slug
        if not self.dir.is_dir():
            raise SystemExit(f"No workspace '{slug}'. Create it with: assistant.py new {slug} \"Client name\"")
        meta = self.dir / "workspace.json"
        self.meta = json.loads(meta.read_text(encoding="utf-8")) if meta.exists() else {}
        self.name = self.meta.get("name", slug)
        self.fictional = self.meta.get("fictional", False)
        self.output = self.dir / "output"
        self.output.mkdir(exist_ok=True)

    @property
    def label(self):
        return f"{self.name} (fictional)" if self.fictional else self.name


def list_workspaces():
    return sorted(p.name for p in WORKSPACES.iterdir() if p.is_dir())


def create(slug, name):
    d = WORKSPACES / slug
    if d.exists():
        raise SystemExit(f"Workspace '{slug}' already exists.")
    for sub in ("questionnaires", "suppliers/responses", "suppliers/risks", "suppliers/pci", "output"):
        (d / sub).mkdir(parents=True)
    (d / "workspace.json").write_text(json.dumps({"name": name, "fictional": False}, indent=2), encoding="utf-8")
    (d / "evidence.csv").write_text("annex_a_control,status,evidence,owner,last_reviewed\n", encoding="utf-8")
    return d
