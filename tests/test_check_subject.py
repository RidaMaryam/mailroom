from pathlib import Path

from mailroom import check_subject


def test_accepts_a_normal_subject():
    assert check_subject("Subject: The Steep Club opens Monday\n\nBody") == []


def test_accepts_a_subject_of_exactly_50_characters():
    subject = "Your Steep Club box ships on Monday with new teas."
    assert len(subject) == 50
    assert check_subject("Subject: " + subject + "\n\nBody") == []


def test_rejects_a_subject_of_51_characters():
    subject = "Your Steep Club box ships on Monday with fresh teas"
    assert len(subject) == 51
    assert check_subject("Subject: " + subject + "\n\nBody") == ["subject is too long"]


def test_rejects_an_empty_subject():
    assert check_subject("Subject:\n\nBody") == ["subject is empty"]


def test_rejects_a_subject_of_only_spaces():
    assert check_subject("Subject:     \n\nBody") == ["subject is empty"]


def test_rejects_an_issue_with_no_subject_line():
    assert check_subject("Preview: hello\n\nBody") == ["no Subject line"]


def test_accepts_the_practice_issue():
    issue = Path("issues/issue-01.md").read_text(encoding="utf-8")
    assert check_subject(issue) == []
