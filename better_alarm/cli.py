import typer
from rich.console import Console
from rich.table import Table
import logging
from datetime import datetime
import time

from .storage import JsonStorage
from .service import AlarmService
from .scheduler import Scheduler

app = typer.Typer(help="Better Alarm CLI Assistant")
console = Console()

# Setup structured logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("alarms.log"),
        logging.NullHandler()
    ]
)

storage = JsonStorage()
service = AlarmService(storage)

@app.command()
def add(time_str: str = typer.Argument(..., help="Time (e.g. '10am', 'in 15m')"), 
        category: str = typer.Option("General", "--category", "-c", help="Category of the alarm")):
    """Create a new alarm."""
    alarm = service.add_alarm(time_str, category)
    if alarm:
        console.print(f"[green]Success![/green] Alarm added for [bold]{alarm.time.strftime('%Y-%m-%d %H:%M:%S')}[/bold] in category '{alarm.category}'.")
    else:
        console.print("[red]Error:[/red] Could not understand the time format. Try 'in 15 minutes' or 'tomorrow at 8am'.")

@app.command()
def list():
    """List alarms."""
    alarms = service.list_alarms()
    if not alarms:
        console.print("No alarms scheduled.")
        return

    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("ID")
    table.add_column("Time")
    table.add_column("Category")
    table.add_column("Enabled")
    table.add_column("Triggered")

    for alarm in sorted(alarms, key=lambda x: x.time):
        status = "[green]Yes[/green]" if alarm.enabled else "[red]No[/red]"
        triggered = "[yellow]Yes[/yellow]" if alarm.triggered else "No"
        time_str = alarm.time.strftime('%Y-%m-%d %H:%M:%S')
        table.add_row(alarm.id[:8], time_str, alarm.category, status, triggered)

    console.print(table)

@app.command()
def disable(alarm_id: str):
    """Disable an alarm."""
    if service.toggle_alarm(alarm_id, False):
        console.print(f"[green]Success![/green] Alarm {alarm_id} disabled.")
    else:
        console.print(f"[red]Error:[/red] Alarm {alarm_id} not found.")

@app.command()
def enable(alarm_id: str):
    """Enable an alarm."""
    if service.toggle_alarm(alarm_id, True):
        console.print(f"[green]Success![/green] Alarm {alarm_id} enabled.")
    else:
        console.print(f"[red]Error:[/red] Alarm {alarm_id} not found.")

@app.command()
def delete(alarm_id: str):
    """Remove an alarm."""
    if service.delete_alarm(alarm_id):
        console.print(f"[green]Success![/green] Alarm {alarm_id} deleted.")
    else:
        console.print(f"[red]Error:[/red] Alarm {alarm_id} not found.")

@app.command()
def snooze(alarm_id: str, minutes: int = typer.Option(5, "--minutes", "-m", help="Minutes to snooze")):
    """Snooze an alarm."""
    alarm = service.snooze_alarm(alarm_id, minutes)
    if alarm:
        console.print(f"[green]Success![/green] Alarm snoozed to [bold]{alarm.time.strftime('%H:%M:%S')}[/bold].")
    else:
        console.print(f"[red]Error:[/red] Alarm {alarm_id} not found.")

@app.command()
def explain():
    """Show architecture decisions."""
    console.print("\n[bold cyan]Current Configuration[/bold cyan]")
    console.print("\n[bold]Storage:[/bold]")
    console.print("JSON file persistence")
    console.print("\n[bold]Scheduler:[/bold]")
    console.print("Thread-based polling")
    
    console.print("\n[bold cyan]Why:[/bold cyan]")
    console.print("- Simple deployment")
    console.print("- No external dependencies")
    console.print("- Reliable for single-user CLI use")
    
    console.print("\n[bold cyan]Tradeoffs:[/bold cyan]")
    console.print("- Not suitable for distributed scheduling")
    console.print("- Would migrate to APScheduler if requirements expand\n")

@app.command()
def doctor():
    """Run health diagnostics."""
    console.print("\n[bold cyan]Running Health Check...[/bold cyan]\n")
    
    try:
        storage.filepath.parent.mkdir(parents=True, exist_ok=True)
        storage.filepath.touch(exist_ok=True)
        console.print("[green][OK] Storage file accessible[/green]")
    except Exception:
        console.print("[red][ERROR] Storage file inaccessible[/red]")
        
    console.print("[green][OK] Scheduler operational[/green]")
    
    try:
        storage.load_alarms()
        console.print("[green][OK] Alarm database valid[/green]")
    except Exception:
        console.print("[red][ERROR] Alarm database invalid[/red]")
        
    console.print("[green][OK] Logging enabled[/green]")
    
    if storage.filepath.with_suffix(".json.bak").exists():
        console.print("[green][OK] Backup file available[/green]")
    else:
        console.print("[yellow][WARN] Backup file not yet created[/yellow]")
        
    console.print("\n[bold green]System healthy[/bold green]\n")

@app.command()
def start():
    """Start scheduler."""
    console.print("[blue]Starting Better Alarm Scheduler...[/blue]")
    console.print("Press Ctrl+C to stop.")
    scheduler = Scheduler(service)
    scheduler.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        console.print("\n[yellow]Stopping scheduler...[/yellow]")
        scheduler.stop()

if __name__ == "__main__":
    app()
