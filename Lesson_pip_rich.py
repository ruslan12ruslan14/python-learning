#Завдання 2
from rich.console import Console
console = Console()
console.print("[red]Помилка![/red]")
console.print("[green]Помилка![/green]")
console.print("[blue]Помилка![/blue]")

#Завдання 3
from rich.console import Console
from rich.table import Table

console = Console()
table = Table(title="Ігри")

table.add_column("Ігри")
table.add_column("Ціна")

table.add_row("Minecraft","35")
table.add_row("Terraria","25")
table.add_row("Roblox","0")
table.add_row("GTA V","50")
table.add_row("GTA VI","100")
console.print(table)

#Завдання 3
items = {
    "Dimond":10,
    "Granite":20,
    "Gold":30,
    "Coal":40,
    "Silver":50,
}
console = Console()
table = Table(title="Предмети")
table.add_column("Предмет")
table.add_column("Кількість")
for key,value in items.items():
    table.add_row(key,str(value))
console.print(table)
#15.0.0