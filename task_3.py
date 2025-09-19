# Imports

from sys import argv, exit
from pathlib import Path
from colorama import Fore, Back, Style

# Verifying

if len(argv) != 2:
    print('Please provide a file path')
    exit()

# Configure path

raw_path = argv[1]
path = Path(raw_path)

if not path.is_dir():
    print(f"Вказаний шлях не є директорією: {path}")
    exit()

# Function

def parse_folder(path, level=0):
    try:
        for i in path.iterdir(): 
            indent ='   ' * level
            if i.is_dir():
                print(f"{indent}{Fore.BLUE}{Style.BRIGHT}{i.name}{Style.RESET_ALL}")
                parse_folder(i, level+1)
            if i.is_file():
                print(f"{indent}{Fore.GREEN}{i.name}{Style.RESET_ALL}")
    except FileNotFoundError:
        print(f'Такий шлях не існує! {path} ')
        exit()
    except PermissionError:
        print(f"Немає доступу до цієї директорії! {path}")
        exit()

parse_folder(path)



