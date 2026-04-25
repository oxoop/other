import requests
import os
from rich.console import Console
Console = Console()
baseurl = 'https://pokeapi.co/api/v2/'
poke = str(input(f"|-- what poke do you want --|\n|->"))
def getinfo(names):
    url = (f'{baseurl}pokemon/{names}')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return data
    else:
        Console.print(f'[red]broke status code[red] = [green bold]{response.status_code}[green bold]')
p = getinfo(poke)
os.system('cls')

Console.print("_________________________")
Console.print(f"| - id - |{p['id']}|", width=30, overflow='fold', soft_wrap=True)
Console.print(f"| - name -|{p["name"]}|", width=30, overflow='fold', soft_wrap=True)
Console.print