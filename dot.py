import subprocess
import os
from pathlib import Path
import typer
from rich import print

app = typer.Typer()
DOTFILES_DIR = Path.home() / "dotfiles"


def run(cmd):
    return subprocess.run(cmd, shell=True)


@app.command()
def init(repo_url: str = None):
    """Initialize dotfiles repo."""
    DOTFILES_DIR.mkdir(exist_ok=True)
    os.chdir(DOTFILES_DIR)
    
    if not (DOTFILES_DIR / ".git").exists():
        run("git init")
    
    if repo_url:
        run(f"git remote add origin {repo_url}")
        run("git checkout -b main")
    
    print(f"[green]Initialized in {DOTFILES_DIR}[/]")


@app.command()
def add(file_path: str):
    """Add dotfile to tracking."""
    path = Path(file_path).expanduser()
    if not path.exists():
        print("[red]File not found[/]")
        return
    
    os.chdir(DOTFILES_DIR)
    dest = DOTFILES_DIR / path.name
    path.replace(dest)
    run(f"git add {path.name}")
    print(f"[green]Added: {path.name}[/]")


@app.command()
def sync():
    """Create symlinks for all dotfiles."""
    os.chdir(DOTFILES_DIR)
    for f in DOTFILES_DIR.iterdir():
        if f.name.startswith("."):
            home_path = Path.home() / f.name
            if home_path.exists() or home_path.is_symlink():
                home_path.unlink()
            home_path.symlink_to(f)
    print("[green]Symlinks created[/]")


@app.command()
def status():
    """Show dotfiles status."""
    os.chdir(DOTFILES_DIR)
    run("git status")


@app.command()
def push():
    """Push to remote."""
    os.chdir(DOTFILES_DIR)
    run("git add .")
    msg = input("Commit message: ")
    run(f'git commit -m "{msg}"')
    run("git push origin main")
    print("[green]Pushed to origin/main[/]")


@app.command()
def pull():
    """Pull from remote."""
    os.chdir(DOTFILES_DIR)
    run("git pull origin main")
    print("[green]Pulled from origin/main[/]")
