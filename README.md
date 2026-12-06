# Put the Cheese Back, Champ

[![make.fun](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![rank](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/adithyafarhan182-bot/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b-repo/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![reward](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/adithyafarhan182-bot/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b-repo/reward.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)

A one-line forecast for the make.fun bounty
[The 2027 Chaos Forecast Open](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b),
built by [@hanszy](https://make.fun/r/mgwpv082)
([referral link](https://make.fun/r/mgwpv082)).

The forecast is a single supermarket scene: bread at $9, milk repriced
mid-queue in your hand, and a dad quietly telling his kid to put the
$18 cheese back. Inflation you can photograph — and a sentence you can
hear.

> Late 2027: bread hits $9, the clerk reprices milk mid-queue in your
> hand, and a dad whispers, 'Put the $18 cheese back, champ.'

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` validates that the entry is a single line of 1–140 characters,
creates `/output` if needed, and writes the line to `/output/entry.txt`.
No dependencies.
