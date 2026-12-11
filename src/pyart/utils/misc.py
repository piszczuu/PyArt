from questionary import Choice, select, text
import questionary

MODES = ("artworks", "creators")
# def get_mode():
#     answer = select(
#         "What do you want to see?",
#         choices=[
#             Choice(title="Artworks", value="artworks"),
#             Choice(title="Creators", value="creators"),
#         ],
#     ).ask()

def get_mode() -> str:
    while True:
        mode_id = str(input("Choose mode: 1 - artworks | 2 - creators\n> "))
        if mode_id in ["1", "2"]:
            mode = MODES[int(mode_id) - 1]
            print()
            return mode
        print("type 1 or 2...\n")

def get_options(mode: str) -> dict:
    if mode == "artworks":
        answer_a1 = select(
            "Which art do you want?",
            choices=[
                Choice(title="Art highlights", value="highlights"),
                Choice(title="Recently acquired art", value="recent"),
                Choice(title="Currently on view art", value="current"),
                Choice(title="Specific accession number", value="accession"),
            ],
        ).ask()

        if answer_a1 == "accession":
            acc_number = text("Enter the accession number:").ask()
            return answer_a1, acc_number

        return answer_a1, None

    elif mode == "creators":
        answer_c1 = select(
            "How do you want to find artist/s?",
            choices=[
                Choice(title="By name", value="name"),
                Choice(title="By keyword in biography", value="biography"),
                Choice(title="By keyword in nationality", value="nationality"),
                Choice(title="By accession number", value="nationality"),
            ],
        ).ask()

        if not search_type:
            return None, None

        prompts = {
            "name": "Enter the artist's name:",
            "biography": "Enter a keyword from the biography:",
            "nationality": "Enter a nationality keyword:",
            "accession_number": "Enter the accession number:",
        }

        search_value = questionary.text(prompts[search_type]).ask()
        return search_type, search_value

    else:
        return None


def greet():

    from rich import print
    from rich.panel import Panel

    print(
        Panel(
            ascii,
            title=" Welcome to: ",
            subtitle="[dim] I hope you will like it! [/dim]",
            title_align="left",
            subtitle_align="right",
        ),
        "",
    )


ascii = """
       ___       ___       __ 
      / _ \__ __/ _ | ____/ /_
     / ___/ // / __ |/ __/ __/
    /_/   \_, /_/ |_/_/  \__/ 
         /___/                
"""
