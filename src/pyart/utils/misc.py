from questionary import Choice, select, text
from sys import exit


def get_mode():
    try:
        answer = select(
            "What do you want to see?",
            choices=[
                Choice(title="Artworks", value="artworks"),
                Choice(title="Creators", value="creators"),
            ],
        ).unsafe_ask()
        return answer

    except KeyboardInterrupt:
        exit("Bye")


def get_amount():
    try:
        while True:
            answer = text("How many results?").unsafe_ask()

            if type(answer) == str:
                try:
                    answer = int(answer)
                    return answer
                except ValueError:
                    print("It must be an integer...")

    except KeyboardInterrupt:
        exit("Bye")


def get_options(mode: str) -> dict:
    if mode == "artworks":
        try:
            answer_a = select(
                "Which art do you want?",
                choices=[
                    Choice(title="Art highlights", value="highlight"),
                    Choice(title="Recently acquired art", value="recent"),
                    Choice(title="Currently on view art", value="current"),
                    Choice(title="With specific keyword", value="keyword"),
                    Choice(title="With specific ID", value="artwork_id"),
                ],
            ).unsafe_ask()

        except KeyboardInterrupt as e:
            exit("Bye")

        if answer_a in ["keyword", "artwork_id"]:
            prompts = {
                "artwork_id": "Enter the artwork's ID:",
                "keyword": "Enter the keyword:",
            }

            try:
                search_value = text(prompts[answer_a]).unsafe_ask()
                return answer_a, search_value
            except KeyboardInterrupt as e:
                exit("Bye")

        else:
            return answer_a, None

    elif mode == "creators":
        try:
            answer_c = select(
                "How do you want to find artist/s?",
                choices=[
                    Choice(title="By name", value="name"),
                    Choice(title="By keyword in biography", value="biography"),
                    Choice(title="By keyword in nationality", value="nationality"),
                    Choice(title="By creator ID", value="creator_id"),
                ],
            ).unsafe_ask()

        except KeyboardInterrupt as e:
            exit("Bye")

        prompts = {
            "name": "Enter the artist's name:",
            "biography": "Enter a keyword from the biography:",
            "nationality": "Enter a nationality keyword:",
            "creator_id": "Enter creator's ID:",
        }

        try:
            search_value = text(prompts[answer_c]).unsafe_ask()
            return answer_c, search_value
        except KeyboardInterrupt as e:
            exit("Bye")

    else:
        return None, None


def greet():

    from rich import print
    from rich.panel import Panel

    print(
        Panel(
            ascii,
            title=" Welcome to ",
            subtitle="[dim] I hope you will like it! [/dim]",
            title_align="left",
            subtitle_align="right",
        ),
        "",
    )


ascii = r"""
       ___       ___       __ 
      / _ \__ __/ _ | ____/ /_
     / ___/ // / __ |/ __/ __/
    /_/   \_, /_/ |_/_/  \__/ 
         /___/                
"""


def clean_html(html):
    from bs4 import BeautifulSoup

    if html is None:
        return

    return BeautifulSoup(html, "html.parser").get_text(" ", strip=True)
