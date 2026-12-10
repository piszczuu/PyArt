import json
import requests
from os import system, name

MODES = ("artworks", "creators")


def main():
    system("cls" if name == "nt" else "clear")

    mode = get_mode()

    url = f"https://openaccess-api.clevelandart.org/api/{mode}/"
    print(url)

    params = {"q": "", "skip": 0, "limit": 1, "has_image": 0}
    result = get_data(url=url, params=params)
    show_results(result, mode)


def get_mode() -> str:
    while True:
        mode_id = str(input("Choose mode: 1 - artworks | 2 - creators\n> "))
        if mode_id in ["1", "2"]:
            mode = MODES[int(mode_id) - 1]
            return mode
        print("type 1 or 2...\n")


def get_data(url: str, params: dict) -> None:
    r = requests.get(url, params)
    return r.json()


def show_results(results:dict, mode: str) -> None:
    for result in results["data"]:
        if mode == "artworks":
            tombstone = result["tombstone"]
            image = result["images"]["web"]["url"]

            print(f"{tombstone}\n{image}\n---")
        
        elif mode == "creators":
            for x in result:
                print(x)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass


