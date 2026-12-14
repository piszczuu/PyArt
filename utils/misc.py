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
