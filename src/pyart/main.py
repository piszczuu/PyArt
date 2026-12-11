from os import system, name
from pyart.utils.misc import get_mode, greet
from pyart.core import get_data, get_imgs, show_results
import time
from rich.console import Console
from questionary import select


def main():
    console = Console()
    system("cls" if name == "nt" else "clear")

    greet()
    mode = get_mode()
    # options = get_options()
    # print(options)

    # artworks_options_map = {
    #     "highlights": {"highlight": "1"},
    #     "recent": {"recently_acquired": ""},
    #     "current": {"currently_on_view": ""},
    # }

    # creators_options_map = {
    #     "name": {"name": ""},
    #     "biography": {"": ""},
    #     "nationality": {"": ""},
    #     "accession": {"": ""},
    # }


    url = f"https://openaccess-api.clevelandart.org/api/{mode}/"
    params = {"q": "Adoration", "skip": 0, "limit": 5, "has_image": 1, "cc0": ""}

    with console.status("Downloading data...", spinner="dots") as status:
        get_data(url=url, params=params)
        status.update("Getting images..")
        get_imgs(mode)

    show_results(mode)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
