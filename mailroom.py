import argparse
from datetime import date, timedelta
from pathlib import Path


def read_subscribers(path):
    text = Path(path).read_text(encoding="utf-8")
    lines = text.split("\n")
    header = lines[0].strip().split(",")
    subscribers = []
    for line in lines[1:]:
        line = line.strip()
        if line != "":
            values = line.split(",")
            subscriber = {}
            for index in range(len(header)):
                subscriber[header[index]] = values[index]
            subscribers.append(subscriber)
    return subscribers


def count_subscribers(subscribers):
    return len(subscribers)


def count_by_group(subscribers):
    counts = {}
    for subscriber in subscribers:
        group = subscriber["group"]
        if group in counts:
            counts[group] = counts[group] + 1
        else:
            counts[group] = 1
    return counts


def parse_date(text):
    return date.fromisoformat(text)


def count_new(subscribers, run_date, since_days):
    start = run_date - timedelta(days=since_days)
    count = 0
    for subscriber in subscribers:
        joined = parse_date(subscriber["joined_on"])
        if start <= joined <= run_date:
            count = count + 1
    return count


def next_send(run_date):
    if run_date.month == 12:
        first_of_next_month = date(run_date.year + 1, 1, 1)
    else:
        first_of_next_month = date(run_date.year, run_date.month + 1, 1)
    days_ahead = (0 - first_of_next_month.weekday()) % 7
    return first_of_next_month + timedelta(days=days_ahead)


SUBJECT_LIMIT = 50


def check_subject(issue_text):
    lines = issue_text.split("\n")
    first_line = lines[0] if lines else ""
    if not first_line.startswith("Subject:"):
        return ["no Subject line"]
    subject = first_line[len("Subject:"):].strip()
    if subject == "":
        return ["subject is empty"]
    if len(subject) > SUBJECT_LIMIT:
        return ["subject is too long"]
    return []


def main():
    parser = argparse.ArgumentParser(prog="mailroom")
    commands = parser.add_subparsers(dest="command", required=True)

    subscribers_command = commands.add_parser("subscribers")
    subscribers_command.add_argument("--since-days", type=int)
    subscribers_command.add_argument("--run-date")

    next_send_command = commands.add_parser("next-send")
    next_send_command.add_argument("--run-date")

    args = parser.parse_args()

    if args.run_date:
        run_date = parse_date(args.run_date)
    else:
        run_date = date.today()

    if args.command == "subscribers":
        subscribers = read_subscribers("data/subscribers.csv")
        print(count_subscribers(subscribers))
        for group, count in count_by_group(subscribers).items():
            print(f"{group}: {count}")
        if args.since_days is not None:
            new_count = count_new(subscribers, run_date, args.since_days)
            print(f"{new_count} joined in the last {args.since_days} days")
    elif args.command == "next-send":
        print(next_send(run_date))


if __name__ == "__main__":
    main()
