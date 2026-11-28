from pathlib import Path

from mailroom import check_issue

GOOD_ISSUE = """Subject: The Steep Club opens Monday
Preview: Your monthly tea box, chosen by our blenders.
Hi {{first_name}},

You joined our waitlist because you love good tea.

[Join The Steep Club](https://kettlebird.example/steep-club)

Steep well,
The Kettlebird Tea team

You're getting this because you joined the Kettlebird Tea waitlist.
Kettlebird Tea, {{company_address}} · Unsubscribe: {{unsubscribe_url}}
"""


def test_accepts_a_valid_issue():
    assert check_issue(GOOD_ISSUE) == []


def test_rejects_a_preview_of_91_characters():
    issue = GOOD_ISSUE.replace(
        "Preview: Your monthly tea box, chosen by our blenders.",
        "Preview: " + "x" * 91,
    )
    assert check_issue(issue) == ["preview is too long"]


def test_rejects_a_missing_preview():
    issue = GOOD_ISSUE.replace(
        "Preview: Your monthly tea box, chosen by our blenders.\n", ""
    )
    assert check_issue(issue) == ["no Preview line"]


def test_rejects_a_missing_greeting():
    issue = GOOD_ISSUE.replace("Hi {{first_name}},", "Hi,")
    assert check_issue(issue) == ["greeting is missing"]


def test_rejects_two_links():
    issue = GOOD_ISSUE + "\n[Another link](https://example.com)\n"
    assert check_issue(issue) == ["more than one link"]


def test_rejects_an_issue_with_no_link():
    issue = GOOD_ISSUE.replace(
        "[Join The Steep Club](https://kettlebird.example/steep-club)\n", ""
    )
    assert check_issue(issue) == ["no link"]


def test_counts_an_http_link():
    issue = GOOD_ISSUE.replace(
        "https://kettlebird.example/steep-club",
        "http://kettlebird.example/steep-club",
    )
    assert check_issue(issue) == []


def test_rejects_a_missing_footer():
    issue = GOOD_ISSUE.replace(
        "You're getting this because you joined the Kettlebird Tea waitlist.\n", ""
    ).replace(
        "Kettlebird Tea, {{company_address}} · Unsubscribe: {{unsubscribe_url}}\n", ""
    )
    assert check_issue(issue) == ["footer is missing"]


def test_rejects_a_missing_footer_and_greeting():
    issue = (
        GOOD_ISSUE.replace("Hi {{first_name}},", "Hi,")
        .replace("You're getting this because you joined the Kettlebird Tea waitlist.\n", "")
        .replace("Kettlebird Tea, {{company_address}} · Unsubscribe: {{unsubscribe_url}}\n", "")
    )
    assert check_issue(issue) == ["greeting is missing", "footer is missing"]


def test_accepts_the_practice_issue():
    issue = Path("issues/issue-01.md").read_text(encoding="utf-8")
    assert check_issue(issue) == []
