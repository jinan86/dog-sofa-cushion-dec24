# Nothing Happened Here

[![make.fun competition](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)
[![rank](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/jinan86/dog-sofa-cushion-dec24/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)
[![reward](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/jinan86/dog-sofa-cushion-dec24/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)

Entry for the make.fun competition "One Image: Dog Pretending It
Never Touched the Sofa Cushion".

One original square image (`dog-sofa-cushion.jpg`, 1024x1024 JPEG,
343,111 bytes): a golden retriever sitting proudly in the middle
of an exploded teal sofa cushion, fluff everywhere — including a
crown of it on its head — wearing a wide-eyed, sideways-glancing
innocent smile that insists nothing happened.

`main.py` (Python standard library only) validates the bundled
image against the gate (whole JPEG, exactly 1024x1024, at most
1 MiB) and copies it byte-for-byte to `/output/entry.png`,
verifying the written copy matches. The output is deterministic.

Run it with:

```sh
python3 main.py
```

Set `MAKEFUN_OUTPUT_DIR` to write somewhere other than `/output`.
