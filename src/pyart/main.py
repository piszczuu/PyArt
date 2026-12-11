from os import system, name
from sys import exit
from pyart.utils.misc import get_mode, greet, get_options, get_amount
from pyart.core import get_data, get_imgs, show_results
import time
from rich.console import Console
from questionary import select


def main():
    console = Console()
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

    key,value = next(iter(options_param.items()))
   
    if key in ["artwork_id", "creator_id"]:
        url = f"https://openaccess-api.clevelandart.org/api/{mode}/{value}/"
    else:
        url = f"https://openaccess-api.clevelandart.org/api/{mode}/"

    amount  = get_amount()

    base_params = {"limit": amount, "has_image": 1, "cc0": ""}
    artworks_fields_params = {
        "fields": "id,tombstone,images,creators",
    }

    if mode == "artworks":
        base_params.update(artworks_fields_params)

    base_params.update(options_param)

    # print(f"DEBUG {base_params}")

    
    get_data(url=url, params=base_params)
    get_imgs(mode)
    show_results(mode)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
