# Dotfiles Manager

Manage dotfiles with Git and symlinks.

## Features

- 📁 Track dotfiles with Git
- 🔗 Create symlinks automatically
- 📤 Push to GitHub
- 📥 Pull from GitHub
- 🔄 Sync across machines

## Usage

```bash
dot init https://github.com/user/dotfiles
dot add ~/.bashrc
dot add ~/.vimrc
dot sync  # Create symlinks
dot status
dot push
dot pull
```

## Install

```bash
pip install dotfiles-manager
```

## Directory Structure

```
~/dotfiles/
├── .bashrc
├── .vimrc
├── .gitignore
└── install.sh
```

## License

MIT
