"""Entry for "The Worst Sentence in a Code Review" on make.fun.

Writes one sentence to /output/entry.txt: the worst sentence a
reviewer can write. The gate accepts 1 to 280 characters of UTF-8 text.
"""

LINE = "This looks fine to me, but I did not actually read it \u2014 I just liked the variable names, and the one line I did check was the comment that says TODO: fix later, which, in my defence, is the most honest line in the whole file."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
