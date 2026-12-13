from pathlib import Path

PREMISE = "The 400-line config is not for Hello World"
REASON = (
    "it is the apology letter, audit trail, and rollback plan for the three lines "
    "that actually print it, because last time 'just print hello' somehow paged "
    "three teams at 3 a.m."
)


def build_entry() -> str:
    return "; ".join((PREMISE, REASON))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(build_entry().encode("utf-8"))


if __name__ == "__main__":
    main()
