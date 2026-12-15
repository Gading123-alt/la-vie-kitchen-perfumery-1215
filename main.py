import os

ENTRY = (
    "Kitchen La Vie (10.00g concentrate, 0.01g scale): pear 1.20g (12%), "
    "blackcurrant 0.80g (8%), iris/orris 1.40g (14%), jasmine "
    "absolute 10% 1.10g (11%), orange blossom absolute 10% 0.90g (9%), praline "
    "accord 1.60g (16%), vanilla absolute 10% 1.30g (13%), "
    "patchouli oil 0.70g "
    "(7%), tonka absolute 10% 1.00g (10%) = 100%. In amber glass add the base "
    "(praline, vanilla, patchouli, tonka), then heart, then top; roll gently. "
    "Rest dark 14 days, rolling daily. Add 40.00g perfumer's "
    "alcohol (20% parfum), macerate 7 more days, chill 2 hours, coffee-filter "
    "then bottle. Wear 6-8h: pear-iris first, praline-tonka last. Too earthy? Patchouli 0.50g, praline 1.80g. "
    "Too sweet? Iris 1.60g, praline 1.40g. Patch-test inner elbow 24h; stop if "
    "itching, keep off broken skin and eyes, flammable."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
