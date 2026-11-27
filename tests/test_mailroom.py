from datetime import date

from mailroom import (
    read_subscribers,
    count_subscribers,
    count_by_group,
    count_new,
    next_send,
)

subscribers = read_subscribers("data/subscribers.csv")


def test_counts_all_subscribers():
    assert count_subscribers(subscribers) == 24


def test_counts_tea_curious_subscribers():
    assert count_by_group(subscribers)["tea-curious"] == 8


def test_counts_gift_buyers_subscribers():
    assert count_by_group(subscribers)["gift-buyers"] == 8


def test_counts_daily_drinkers_subscribers():
    assert count_by_group(subscribers)["daily-drinkers"] == 8


def test_counts_subscribers_from_the_last_30_days():
    assert count_new(subscribers, date(2026, 11, 20), 30) == 7


def test_next_send_after_november_run_is_december_7():
    assert next_send(date(2026, 11, 20)) == date(2026, 12, 7)


def test_next_send_after_december_7_run_is_january_4():
    assert next_send(date(2026, 12, 7)) == date(2027, 1, 4)


def test_next_send_after_december_31_run_is_january_4():
    assert next_send(date(2026, 12, 31)) == date(2027, 1, 4)
