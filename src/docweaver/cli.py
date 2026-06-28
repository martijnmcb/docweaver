import typer

app = typer.Typer(help="DocWeaver command-line interface.")

@app.command()
def build() -> None:
    """Build the Markdown knowledge base."""
    typer.echo("DocWeaver build is not implemented yet.")

if __name__ == "__main__":
    app()
