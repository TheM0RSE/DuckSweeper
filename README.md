# :duck:Sweeper

Sweep the field of tiles and avoid hitting the hidden :duck:s.

<img width="200" height="200" alt="image" src="https://github.com/user-attachments/assets/cb5c2239-90e2-4e2c-bb68-bfc34cb45108" />

> _A²+B²=C²_
>
> _- Albert Einstein_

Left-click to clear tiles, right-click to flag the tiles you think the :duck:s are hiding.

Cleared tiles will show how many :duck:s are surrounding them.

<img width="200" height="200" alt="image" src="https://github.com/user-attachments/assets/b3e07008-8043-4043-908e-76c232444cb2" />

> _To be, or not to be, that is the question_
>
> _- William Shakespeare_

# INSTALLATION GUIDE:
_Windows and Linux tested to work. Not completely sure if MacOS works, but it should..._
## 1. Install uv (for easy installation of dependencies and virtual environment)
_Open the terminal._

**_Windows (PowerShell)_**
```
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh | iex"
```
**_Linux / MacOS_**
```
curl -LsSf https://astral.sh | sh
```

## 2. Install project and run

**_Git installation (should work on all operating systems)_**
```
git clone https://github.com/TheM0RSE/DuckSweeper.git
cd DuckSweeper
uv run main.py # start game
```
**_Non-Git installation_**

1. Download ZIP-file and unpack (https://github.com/TheM0RSE/DuckSweeper/archive/refs/heads/main.zip)
2. Open folder in terminal:
- _**Windows:** Right-click folder and 'open in terminal', or go into the folder and type 'cmd' in address bar_
- _**Linux:** i think you know how to get into the folder in the terminal_
- _**MacOS:** Control-click or right-click folder and 'open in terminal'_
- _**Universal:** You could just cd into the folder..._

3. Start game by running this:
```
uv run main.py
```
