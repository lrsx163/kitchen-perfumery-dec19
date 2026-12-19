import os

ENTRY = """Black Opium-inspired EDP, 30g (15%)
Weigh (0.01g scale) into a tared amber bottle:
1.40g vanilla absolute
0.80g coffee CO2 extract
0.50g pear accord (fragrance-grade)
0.45g patchouli essential oil
0.40g jasmine absolute
0.40g orange blossom absolute
0.40g cedarwood essential oil
0.15g pink pepper essential oil
25.50g perfumer's alcohol (SDA 40B)
Fragrance 4.50g; total 30.00g (~35ml). Vanilla/coffee lead; pear/pepper lift, florals soften, patchouli/cedar anchor.
Mix: patchouli, cedar, vanilla, coffee first, then jasmine, orange blossom, pear, pink pepper. Add alcohol, cap, shake 30 seconds; label/date it.
Macerate dark and cool 2 weeks, shaking daily in week 1; cure 1 more week undisturbed (3 total). Sniff a paper strip on days 7, 14, 21. If cloudy, coffee-filter it, then decant to a spray bottle.
Safety: obey each supplier's IFRA leave-on limit. Patch-test 1 spray inside elbow, wait 24h; stop if itching/redness. Avoid face/broken skin. Flammable. Inspired-by, personal use.
"""


def main():
    # Gate: /output/entry.txt, UTF-8, 1-1000 characters.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
