import json
import requests
from time import sleep
from rich.console import Console
from rich.table import Table
from rich.padding import Padding
from pyart.utils.paths import DATA_DIR, IMG_DIR

DATA_FILE = DATA_DIR / "data.json"

console = Console()


def get_data(url: str, params: dict) -> None:
    response = requests.get(url, params)
    print("DEBUG: ", response.url)
    response = response.json()

    with open(DATA_FILE, "w") as file:
        json.dump(response, file, indent=4)


def get_imgs(mode: str) -> None:

    with open(DATA_FILE, "r") as results:
        results = json.load(results)

        for result in results["data"]:
            if mode == "artworks":
                id = str(result["id"])
                image = result["images"]["web"]["url"]

                img = requests.get(image)
                with open(f"{IMG_DIR / id}.png", "wb") as f:
                    f.write(img.content)

                f.close()


def show_results(mode: str) -> None:
    with open(DATA_FILE, "r") as results:
        results = json.load(results)

        for result in results["data"]:
            if mode == "artworks":
                tombstone = result["tombstone"]
                img_url = result["images"]["web"]["url"]

                print()
                print(f"{tombstone}")
                id = str(result["id"])
                print()
                print_img(f"{IMG_DIR / id}.png")
                print()

            elif mode == "creators":
                name = result["name"]
                nationality = result["nationality"]
                birth_year = result["birth_year"]
                death_year = result["death_year"]
                artworks = result["artworks"]

                console.print(f"[bold]{name}[/] ([dim]{birth_year}-{death_year}[/]) - {nationality}")

                if artworks:
                    console.print("[bold]Art:[/]")
                    grid = Table.grid(padding=(0, 1))
                    grid.add_column()
                    grid.add_column()

                    for artwork in artworks:
                        title = artwork["title"]
                        grid.add_row("•", f"{title} ({artwork["accession_number"]})")

                    console.print(Padding(grid, (0, 0, 1, 2)))


def print_img(img_path):
    from chafa import CanvasConfig, Canvas
    from chafa.loader import Loader
    from os import get_terminal_size
    from PIL import Image

    with Image.open(img_path) as image:
        width, height = image.size

    columns, lines = get_terminal_size()

    config = CanvasConfig()
    char_ratio = 2
    config.height = int(lines * 0.5)

    ratio = width / height
    config.width = int(config.height * ratio * char_ratio)

    canvas = Canvas(config)
    image = Loader(img_path)
    canvas.draw_all_pixels(
        image.pixel_type, image.get_pixels(), image.width, image.height, image.rowstride
    )

    output = canvas.print().decode()
    print(output)
