"""Kitchen Candle entry: one inspired-by Mahogany Teakwood recipe card.

Writes the 963-character recipe to /output/entry.txt for the judge.
Amounts are weighable grams: 180g coconut-soy wax at a 10% fragrance
load (18g split across the four public notes), CD-12 wick, quantified
melt/add/pour temperatures and a 10-14 day cure.
"""

import os

ENTRY = """Mahogany Teakwood kitchen candle (inspired-by, original blend)
One 240ml tumbler (7.5cm wide): 180g coconut-soy wax + 18g fragrance oil (10% load): mahogany 7g, black teakwood 5g, dark oak 4g, frosted lavender 2g. Wick CD-12, centred.
1. Melt wax in a double boiler to 82°C, never direct heat.
2. Off heat at 80°C add fragrance, stir slowly 2 minutes so it binds, not burns off.
3. Cool to 60°C, pour slowly down the wick, tap jar to free bubbles; top up sinkholes with leftover wax at 55°C.
4. Cure lidded 10-14 days; soy needs it, a day-2 burn throws half as far.
Test: burn 2 hours. Melt pool should reach the glass ~1cm deep, lavender first, warm woods after. Tunnelling? Wick up to CD-14 next pour.
Swaps: pure soy 464: 8% load (14g), full 14-day cure. 120ml jar: halve all, CD-8.
Safety: trim wick to 5mm each burn, 4 hours max, stop at 1cm wax left, away from drafts.
Our after-dinner candle: lavender cuts cooking grease, the woods stay warm till bedtime.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
