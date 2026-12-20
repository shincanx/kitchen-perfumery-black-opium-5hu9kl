import os

TEXT = """Black Opium-inspired, 30g eau de parfum (~20% concentrate). Cosmetic-grade only; weigh on a 0.1g scale into clean glass. Warm thick absolutes (sealed, lukewarm water) to pour.
Top: pear accord 0.6g, pink pepper oil 0.2g. Heart: jasmine absolute 0.8g, orange blossom absolute 0.7g. Base: black coffee absolute 1.3g, vanilla absolute 1.5g, patchouli oil 0.5g, cedarwood oil 0.4g. Concentrate 6.0g + perfumer's alcohol (96%) 24.0g = 30.0g.
Method: use a fresh pipette per material. Add base first and swirl, then heart, then top; add alcohol last, cap, shake gently 1 minute. Rest 24 hours and shake again.
Macerate/cure sealed in a cool dark cupboard 2-4 weeks (best at 3): shake daily in week 1, then twice weekly, until coffee-vanilla rounds under the white flowers.
Safety: patch-test a drop inside the elbow, wait 24 hours; stop if itching/redness. Do not ingest or spray eyes/broken skin. Flammable: keep from flame, heat, children and pets; label with date and ingredients."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
