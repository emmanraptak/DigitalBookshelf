from pathlib import Path

import click

from src.app import start_app
from src.goodreads_importer import import_from_goodreads

PATH_TO_DB = Path("./data/bookshelf.db")


@click.command()
@click.option(
    "--goodreads_import",
    type=str,
    help="Import reading data from goodreads. Example: uv run main.py --goodreads_import PATH_TO_EXPORTED_CSV",
)
@click.option("--app", is_flag=True, help="Startup the app.")
def main(goodreads_import: str, app: bool) -> None:

    if (goodreads_import != None and app) or not (goodreads_import != None or app):
        raise ValueError(
            "Exactly one entrypoint of --goodreads_import or --app must be chosen!"
        )

    if goodreads_import:
        import_from_goodreads(goodreads_import)
    else:
        start_app()


if __name__ == "__main__":
    main()
