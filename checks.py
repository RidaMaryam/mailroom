from mailroom import read_subscribers, count_subscribers, count_by_group

subscribers = read_subscribers("data/subscribers.csv")

assert count_subscribers(subscribers) == 24, "expected 24 subscribers in total"
assert count_by_group(subscribers)["tea-curious"] == 8, "expected 8 tea-curious"
assert count_by_group(subscribers)["gift-buyers"] == 8, "expected 8 gift-buyers"
assert count_by_group(subscribers)["daily-drinkers"] == 8, "expected 8 daily-drinkers"

print("All checks passed.")
