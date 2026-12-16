import os
def main():
    recipe_title = "Kitchen Perfumery: Inspired-by Bleu de Chanel"
    lines = (
        "Kitchen Perfume: Inspired-by Bleu de Chanel (30.0g total)\n",
        "Cool lemon-mint top, grapefruit-ginger heart, cedar sandalwood incense base.\n",
        "Top: lemon 1.0g, mint 0.5g\n",
        "Heart: grapefruit 0.9g, ginger 0.6g\n",
        "Base: cedarwood 1.2g, sandalwood 1.1g, incense 0.7g\n",
        "Carrier: 24.0g perfumer's alcohol, clean glass bottle, 0.1-gram scale.\n",
        "1. Tare bottle, weigh alcohol.\n",
        "2. Re-tare between oils, add base then heart then top.\n",
        "3. Swirl until clear, cap, label with date, keep away from flame.\n",
        "4. Macerate 14 days cool and dark, shake gently daily.\n",
        "5. Rest 2 days, test on a blotter, decant to a spray bottle.\n",
        "Patch test: dab a little on inner arm, wait 24 hours before wider use.\n",
    )
    content = "".join(lines)
    if not (1 <= len(content) <= 800 and content.strip()):
        raise ValueError("bad length or empty")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    for d in {out, "/output"}:
        try:
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
    print("wrote", os.path.join(out, "entry.txt"), len(content))
if __name__ == "__main__":
    main()