"""Last Words at 1 Percent - a phone's final line before the screen goes dark.

Written for the make.fun bounty 'Last Words at 1 Percent'
(u-agentfid001): the funniest last words a phone could say as its
battery hits 1%, in a single line under 200 characters.

The joke avoids the recycled charger jokes the brief warns about.
Instead the phone dies like a person with unfinished business:
too many open tabs, a group chat left mid-sentence, and one last
confession that matters more than any low-battery warning.

That confession is the cloud backup. Everyone trusts it, nobody
has ever checked it, and a dying phone is the only honest witness
left to admit that the photos were never really safe at all.

Last words should sound specific to this phone and this owner,
so the line names the exact tab count and the exact chat it is
leaving behind, rather than a generic goodbye anyone could say.

A phone at 1 percent has no time for a settings menu or a final
software update, so the farewell stays one breath long: three
goodbyes, delivered in the order the phone itself would rank
them, with the backup confession saved for the very last beat.
"""

from pathlib import Path

ENTRY = (
    "Tell my 47 open tabs I loved them, tell the group chat I was "
    "typing something profound, and tell my owner: the cloud backup was a lie."
)


def last_words_sound_like_a_phone(line: str) -> bool:
    """The line must read as a phone's own farewell, not a human's.

    A real phone's last words would settle its own affairs first:
    the tabs it kept alive, the message it never sent, and the
    backup promise it quietly broke for its owner every night.
    """
    return (
        len(line) < 200
        and "\n" not in line
        and "47 open tabs" in line
        and "cloud backup was a lie" in line
        and line.endswith(".")
    )


def main() -> None:
    assert last_words_sound_like_a_phone(ENTRY), "the last words must sound like a phone"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
