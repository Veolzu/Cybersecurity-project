https://github.com/Veolzu/Cybersecurity-project

# Instructions for installation

## 1. Uv method:

This is the easiest and will be familiar to you, for example if you have taken Ohjelmistotuotanto course here at the University of Helsinki. First ensure that you have uv installed on your machine or install it by following [the uv installation instructions](https://studies.cs.helsinki.fi/ohtu/uv#asennus).

Secondly clone the project with (for example):

```
git clone https://github.com/Veolzu/Cybersecurity-project.git
```
then cd into the projectory with (for example)

```
cd Cybersecurity-project
```
Afterwards type

```
uv sync
```
followed by 

```
uv run python src/db_helper.py
```
and
```
uv run python src/index.py
```
The software should now be running at (just an example, flask should show the address when running `index.py`) `http://127.0.0.1:5001/`

## 2. The alternative method

Install a modern python version or ensure that you have one. This software has been tested at python 3.14 but is expected to work with 3.9+

I would highly encourage using virtual environments (although not mandatory).

First, make sure you are in the project directory. Make a virtual environment with:

```
python -m venv .venv
```

Activate it using the command for your operating system:

```
# Linux/macOS
source .venv/bin/activate
```

```
# Windows PowerShell
.venv\Scripts\Activate.ps1
```

```
# Windows Command Prompt
.venv\Scripts\activate.bat
```

Install Flask:

```
python -m pip install flask
```

Initialize the database, then start the application:

```
python src/db_helper.py
python src/index.py
```

The application should now be running at `http://127.0.0.1:5001/`.

**Note:** Running `db_helper.py` recreates `database.db`, deleting any existing database contents. Run it only when you want to initialize or reset the database.

FLAW 1:
exact source link pinpointing flaw 1...
description of flaw 1...
how to fix it...

FLAW 2:
exact source link pinpointing flaw 2...
description of flaw 2...
how to fix it...

...

FLAW 5:
exact source link pinpointing flaw 5...
description of flaw 5...
how to fix it...