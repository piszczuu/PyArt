import json
import requests

from os import system, name
from sys import exit

from rich.console import Console
from rich.table import Table
from rich.padding import Padding

from utils.paths import DATA_DIR, IMG_DIR
from utils.misc import clean_html
from utils.get_stuff import get_mode, get_options, get_amount
from utils.misc import greet

DATA_FILE = DATA_DIR / "data.json"

console = Console()


def main():
    system("cls" if name == "nt" else "clear")

    greet()
    mode = get_mode()
    option, search_value = get_options(mode)

    match option:
        case "highlight":
            options_param = {"highlight": "1"}
        case "recent":
            options_param = {"recently_acquired": ""}
        case "current":
            options_param = {"currently_on_view": ""}
        case "artwork_id":
            options_param = {"artwork_id": search_value}
        case "name":
            options_param = {"name": search_value}
        case "biography":
            options_param = {"biography": search_value}
        case "nationality":
            options_param = {"nationality": search_value}
        case "creator_id":
            options_param = {"creator_id": search_value}
        case "keyword":
            options_param = {"q": search_value}
        case _:
            options_param = {}

    key, value = next(iter(options_param.items()))

    if key in ["artwork_id", "creator_id"]:
        url = f"https://openaccess-api.clevelandart.org/api/{mode}/{value}/"
    else:
        url = f"https://openaccess-api.clevelandart.org/api/{mode}/"

    if "creator_id" not in options_param and "artwork_id" not in options_param:
        amount = get_amount()
        base_params = {"limit": amount, "has_image": 1, "cc0": ""}
    else:
        base_params = {"limit": 1, "has_image": 1, "cc0": ""}

    artworks_fields_params = {
        "fields": "id,tombstone,images,creators",
    }

    if mode == "artworks":
        base_params.update(artworks_fields_params)

    base_params.update(options_param)

    get_data(url=url, params=base_params)  # additional function 1
    get_imgs(mode)  # additional function 2
    show_results(mode)  # additional function 3


################################################################################


def get_data(url: str, params: dict) -> None:
    with console.status("Downloading data...", spinner="dots") as status:
        try:
            response = requests.get(url, params=params, timeout=60)
            response.raise_for_status()
        except requests.exceptions.RequestException:
            print("Couldn't connect to the Cleveland Museum API.")
            exit(1)

        response = response.json()

        if "data" not in response:
            exit("Didn't find any results")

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
                        result_id = str(result["id"])

                        try:
                            image = result["images"]["web"]["url"]
                        except Exception:
                            print("Didn't find the image")
                            continue

                        try:
                            img = requests.get(image, timeout=60)
                            img.raise_for_status()
                        except requests.exceptions.RequestException:
                            print("Couldn't connect to the Cleveland Museum API.")
                            exit(1)

                        with open(f"{IMG_DIR / result_id}.png", "wb") as f:
                            f.write(img.content)

                    img_id = img_id + 1

            elif type(results["data"]) == dict:
                result = results["data"]
                if mode == "artworks":
                    result_id = result["id"]

                    if type(result_id) == int:
                        result_id = str(result_id)

                    try:
                        image = result["images"]["web"]["url"]
                    except Exception:
                        print("Didn't found the image")
                        return

                    try:
                        img = requests.get(image, timeout=60)
                        img.raise_for_status()
                    except requests.exceptions.RequestException:
                        print("Couldn't connect to the Cleveland Museum API.")
                        exit(1)

                    with open(f"{IMG_DIR / result_id}.png", "wb") as f:
                        f.write(img.content)


def show_results(mode: str) -> None:
    with open(DATA_FILE, "r") as results:
        results = json.load(results)

        if type(results["data"]) == list:
            if len(results["data"]) == 0:
                exit("Didn't find any results")

            for result in results["data"]:
                if mode == "artworks":
                    tombstone = result["tombstone"]
                    img_url = result["images"]["web"]["url"]

                    try:
                        creator_id = next(iter(result["creators"]))["id"]
                    except StopIteration:
                        creator_id = None

                    console.rule(style="white")
                    if creator_id is not None:
                        console.print(
                            Padding(f"{tombstone} [dim](id: {creator_id})[/]", (1, 2, 1, 2))
                        )
                    else:
                        console.print(
                            Padding(f"{tombstone}", (1, 2, 1, 2))
                        )

                    result_id = result["id"]
                    if type(result_id) == int:
                        result_id = str(result_id)

                    print_img(f"{IMG_DIR / result_id}.png")

                    console.print(Padding(f"Source: {img_url}", (1, 2, 1, 2)))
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

        elif type(results["data"]) == dict:
            result = results["data"]
            if mode == "artworks":
                tombstone = result["tombstone"]
                img_url = result["images"]["web"]["url"]
                try:
                    creator_id = next(iter(result["creators"]))["id"]
                except StopIteration:
                    creator_id = None

                console.rule(style="white")
                
                if creator_id is not None:
                    console.print(
                        Padding(f"{tombstone} [dim](id: {creator_id})[/]", (1, 2, 1, 2))
                    )
                else:
                    console.print(
                        Padding(f"{tombstone}", (1, 2, 1, 2))
                    )

                result_id = result["id"]
                if type(result_id) == int:
                    result_id = str(result_id)

                print_img(f"{IMG_DIR / result_id}.png")

                console.print(Padding(f"Source: {img_url}", (1, 2, 1, 2)))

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
    import inkaterm
    from os import get_terminal_size
    from PIL import Image

    with Image.open(img_path) as image:
        width, height = image.size

    columns, lines = get_terminal_size()

    character_ratio = 2
    desired_height = int(lines * 0.75)

    ratio = width / height

    max_possible_width = columns
    height_from_width = int(max_possible_width / (ratio * character_ratio))

    target_height = min(desired_height, height_from_width)
    target_width = int(target_height * ratio)
    target_width = min(target_width, columns)

    ink = inkaterm.Ink()
    img = ink.image(img_path)
    img.resize(target_width, target_height)
    print(img)


################################################################################


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
