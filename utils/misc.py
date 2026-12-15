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

    soup = BeautifulSoup(html, "html.parser")

    for br in soup.find_all("br"):
        br.replace_with("\n")

    text = soup.get_text("\n", strip=True)
    lines = [" ".join(line.split()) for line in text.splitlines()]
    return "\n\n".join(line for line in lines if line)
