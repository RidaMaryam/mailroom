from datetime import date

from mailroom import (
    read_subscribers,
    count_subscribers,
    count_by_group,
    count_new,
    next_send,
)

subscribers = read_subscribers("data/subscribers.csv")

assert count_subscribers(subscribers) == 24, "expected 24 subscribers in total"
assert count_by_group(subscribers)["tea-curious"] == 8, "expected 8 tea-curious"
assert count_by_group(subscribers)["gift-buyers"] == 8, "expected 8 gift-buyers"
assert count_by_group(subscribers)["daily-drinkers"] == 8, "expected 8 daily-drinkers"

assert count_new(subscribers, date(2026, 11, 20), 30) == 7, "expected 7 subscribers in the last 30 days"
assert next_send(date(2026, 11, 20)) == date(2026, 12, 7), "expected the next send on 2026-12-07"
assert next_send(date(2026, 12, 7)) == date(2027, 1, 4), "expected the next send on 2027-01-04"
assert next_send(date(2026, 12, 31)) == date(2027, 1, 4), "expected the next send on 2027-01-04"

print("All checks passed.")
