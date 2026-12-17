"""Find a page worth investigating using two equal fictional periods."""



def rate(clicks, impressions):
    if not 0 <= clicks <= impressions:
        raise ValueError("Invalid click count")
    return clicks / impressions if impressions else None


def screen(before, after):
    old, new = rate(*before), rate(*after)
    if old is None or new is None:
        return "insufficient data"
    delta = 100 * (new - old)
    flag = "review" if delta <= -1 and after[1] >= before[1] else "watch"
    return f"{old:.1%} to {new:.1%} | {delta:+.1f} pp | {flag}"


if __name__ == "__main__":
    # Each pair is (clicks, impressions).
    pages = {
        "/repairs": ((30, 600), (18, 900)),
        "/hours": ((12, 300), (14, 350)),
        "/delivery": ((0, 0), (8, 200)),
    }
    for page, windows in pages.items():
        print(page, screen(*windows), sep=" | ")
