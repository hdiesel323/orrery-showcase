![Orrery project illustration](header.svg)

# Orrery

**The repair page appeared 300 more times in search and lost 12 clicks. What would you investigate first?**

Orrery connects website scans, search performance and buyer questions. This example follows a fictional bike shop across two equal reporting periods.

## Find the page worth opening

| Page | Previous clicks / impressions | Current clicks / impressions | Decision |
|---|---:|---:|---|
| Repairs | 30 / 600 | 18 / 900 | Review |
| Hours | 12 / 300 | 14 / 350 | Watch |
| Delivery | 0 / 0 | 8 / 200 | Establish a baseline |

The repairs page fell from 5% to 2% click-through. The delivery page had no previous impressions, so a change in click-through rate is undefined.

## Run the comparison

Run from the repository root with Python 3.10 or newer. The demo uses the standard library and synthetic data. No accounts, network calls or dependencies to install.

```sh
python3 demo.py
```

```text
/repairs | 5.0% to 2.0% | -3.0 pp | review
/hours | 4.0% to 4.0% | +0.0 pp | watch
/delivery | insufficient data
```

Here `pp` means percentage points. The example flags a drop of at least one point when impressions hold steady or grow. Change the repairs result to 45 clicks on 900 impressions and compare the decision.

## From signal to experiment

1. Separate queries about price from queries about opening hours. Check whether the mix changed.
2. If price queries grew, inspect the page and ask whether a rider can find an estimate for a puncture repair.
3. If the shop can verify its prices, test one clear answer. Record the publication date and compare similar queries, devices and periods.
4. Check completed bookings alongside clicks. A better answer might save an unnecessary visit.

This screening rule selects a page for investigation. It cannot tell us why clicks changed or predict the effect of an edit. The demo uses no private scans or ranking rules.

---

[HD · More projects](https://github.com/hdiesel323#more-open-source-projects) · [futr.work](https://futr.work)
