from pathlib import Path

# A small, exact thing can travel where its sender cannot.


POEM = """The Other Mitten

At 11:47, on level three
of the Bell Street garage,
after the shot, he sat with the engine off,
wiping the wheel clean, one spoke at a time.

His phone lit his gloves.
Mara had sent a photograph:
June asleep on the couch, mouth open,
one red mitten still on.

He typed, She left the other in my car.
Deleted it.
Typed, Tell her I found—
Deleted that, too.

Above him, a camera turned
its blind eye toward the ramp.
His shoes left wet commas
all the way to the elevator.

Before the sprinklers woke,
he left the mitten on Mara's porch
in a plain envelope, no name.

Then he walked into the blue hour,
phone dark in his pocket.
Some things he could deliver.
He was not one of them.
"""


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(POEM, encoding="utf-8")


if __name__ == "__main__":
    main()
