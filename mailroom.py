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


if __name__ == "__main__":
    subscribers = read_subscribers("data/subscribers.csv")
    print(count_subscribers(subscribers))
    for group, count in count_by_group(subscribers).items():
        print(f"{group}: {count}")
