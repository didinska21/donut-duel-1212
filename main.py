from pathlib import Path


ENTRY = 'Vanilla-Bean Tangzhong Donuts (10 + holes)\nBread flour 300g (100%), milk 170g, beaten egg 50g, sugar 33g (11%), instant yeast 3.6g (1.2%), salt 5.4g (1.8%), soft butter 30g, vanilla-bean seeds 1g.\nWhisk 20g flour + 100g milk over low heat 1-2min to thick paste; cool below 30C. Add remaining flour/milk, egg, sugar, yeast, salt, vanilla; knead 5min. Add butter; knead 8-10min smooth/tacky. Cover; rise at 26C 60-90min until doubled. Dust board with 10g flour; roll 12mm; cut 8cm rings with 2cm holes; reroll once. Cover; proof at 26C 30-45min until puffy with slow spring-back.\nFry 2 at a time in 5cm neutral oil in a deep pot at 175C, 60-75sec/side; holes 30sec/side. First ring: core 94C+. Drain on rack; restore 175C between batches. Cool 5min.\nGlazes (5 rings each): brown 25g butter over medium heat 3-4min until nutty with amber flecks; cool 2min, whisk in 80g icing sugar + 15g milk. Chocolate: microwave 50g dark chocolate + 35g cream in 15sec bursts, stirring smooth. Dip tops; rack 15min.'


def main():
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
