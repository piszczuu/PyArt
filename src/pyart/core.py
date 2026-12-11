import json
import requests
from time import sleep
from rich.console import Console
from rich.table import Table
from rich.padding import Padding
from pyart.utils.paths import DATA_DIR, IMG_DIR
from pyart.utils.misc import clean_html

DATA_FILE = DATA_DIR / "data.json"

console = Console()


def get_data(url: str, params: dict) -> None:
    with console.status("Downloading data...", spinner="dots") as status:
        response = requests.get(url, params)
        # print(f"DEBUG: {response.url}")
        response = response.json()

    with open(DATA_FILE, "w") as file:
        json.dump(response, file, indent=4)


def get_imgs(mode: str) -> None:

    with open(DATA_FILE, "r") as results:
        results = json.load(results)

        with console.status("Getting images...", spinner="dots") as status:
            if type(results["data"]) == list:
                img_id: int = 1
                for result in results["data"]:
                    status.update(f"Getting images... {img_id}/{len(results["data"])}")
                    if mode == "artworks":
                        id = str(result["id"])
                        image = result["images"]["web"]["url"]

                        img = requests.get(image,timeout=15)
                        with open(f"{IMG_DIR / id}.png", "wb") as f:
                            f.write(img.content)

                        f.close()
                    img_id = img_id + 1
                    from time import sleep
                    sleep(0.25)

            elif type(results["data"]) == dict:
                result = results["data"]
                if mode == "artworks":
                    id = result["id"]

                    if type(id) == int:
                        id = str(id)

                    image = result["images"]["web"]["url"]

                    img = requests.get(image, timeout=15)
                    with open(f"{IMG_DIR / id}.png", "wb") as f:
                        f.write(img.content)

                    f.close()


def show_results(mode: str) -> None:
    with open(DATA_FILE, "r") as results:
        results = json.load(results)

        if type(results["data"]) == list:
            if len(results["data"]) == 0:
                exit("Zero results found")

            for result in results["data"]:
                if mode == "artworks":
                    tombstone = result["tombstone"]
                    img_url = result["images"]["web"]["url"]
                    creator_id = next(iter(result["creators"]))["id"]

                    console.rule(style="white")
                    console.print(
                        Padding(f"{tombstone} [dim](id: {creator_id})[/]", (1, 2, 1, 2))
                    )  # top right bottom left

                    id = result["id"]
                    if type(id) == int:
                        id = str(id)

                    print_img(f"{IMG_DIR / id}.png")

                    console.print(
                        Padding(f"Source: {img_url}", (1, 2, 1, 2))
                    )  # top right bottom left

                elif mode == "creators":
                    name = result["name"]
                    nationality = result["nationality"]
                    birth_year = result["birth_year"]
                    death_year = result["death_year"]
                    artworks = result["artworks"]
                    biography = result["biography"]

                    biography = clean_html(biography)

                    console.rule(style="white")

                    if birth_year is not None and death_year is not None:
                        console.print(
                            f"\n[bold]{name}[/] [dim]({birth_year}-{death_year})[/] - {nationality}"
                        )
                    else:
                        console.print(f"\n[bold]{name}[/] - {nationality}")

                    if biography:
                        console.print(Padding(f"[bold]\nBiography:[/]", (0, 1, 0, 1)))
                        console.print(
                            Padding(f"{biography}", (0, 2, 0, 2))
                        )  # top right bottom left

                    if artworks:
                        console.print(Padding(f"[bold]\nArt:[/]", (0, 1, 0, 1)))
                        grid = Table.grid(padding=(0, 1))
                        grid.add_column()
                        grid.add_column()

                        for artwork in artworks:
                            title = artwork["title"]
                            grid.add_row("•", f"{title} [dim](id: {artwork["id"]})[/]")

                        console.print(Padding(grid, (0, 0, 1, 2)))

        elif type(results["data"]) == dict:
            result = results["data"]
            if mode == "artworks":
                tombstone = result["tombstone"]
                img_url = result["images"]["web"]["url"]
                creator_id = next(iter(result["creators"]))["id"]

                console.rule(style="white")
                console.print(
                    Padding(f"{tombstone} [dim](id: {creator_id})[/]", (1, 2, 1, 2))
                )  # top right bottom left

                id = result["id"]
                if type(id) == int:
                    id = str(id)

                print_img(f"{IMG_DIR / id}.png")

                console.print(
                    Padding(f"Source: {img_url}", (1, 2, 1, 2))
                )  # top right bottom left

            elif mode == "creators":
                name = result["name"]
                nationality = result["nationality"]
                birth_year = result["birth_year"]
                death_year = result["death_year"]
                artworks = result["artworks"]
                biography = result["biography"]
                biography = clean_html(biography)

                console.rule(style="white")

                if birth_year is not None and death_year is not None:
                    console.print(
                        f"\n[bold]{name}[/] [dim]({birth_year}-{death_year})[/] - {nationality}"
                    )
                else:
                    console.print(f"\n[bold]{name}[/] - {nationality}")

                if biography:
                    console.print(Padding(f"[bold]\nBiography:[/]", (0, 1, 0, 1)))
                    console.print(Padding(f"{biography}", (0, 2, 0, 2)))

                if artworks:
                    console.print(Padding(f"[bold]\nArt:[/]", (0, 1, 0, 1)))
                    grid = Table.grid(padding=(0, 1))
                    grid.add_column()
                    grid.add_column()

                    for artwork in artworks:
                        title = artwork["title"]
                        grid.add_row("•", f"{title} [dim](id: {artwork["id"]})[/]")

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

    character_ratio = 2
    desired_height = int(lines * 0.75)

    ratio = width / height

    max_possible_width = columns
    height_from_width = int(max_possible_width / (ratio * character_ratio))

    config.height = min(desired_height, height_from_width)
    config.width = int(config.height * ratio * character_ratio)

    canvas = Canvas(config)
    image = Loader(img_path)
    canvas.draw_all_pixels(
        image.pixel_type, image.get_pixels(), image.width, image.height, image.rowstride
    )

    output = canvas.print().decode()
    print(output)
