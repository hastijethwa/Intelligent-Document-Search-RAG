import re


def highlight_text(text, query):

    words = query.split()

    highlighted = text

    for word in words:

        if len(word) < 3:
            continue

        pattern = re.compile(
            re.escape(word),
            re.IGNORECASE
        )

        highlighted = pattern.sub(
            lambda m: "<span style='background-color:yellow; color:black; "
                      "padding:2px 4px; border-radius:3px; font-weight:bold;'>"
                      + m.group(0) +
                      "</span>",
            highlighted
        )

    return highlighted