"""Entry for make.fun bounty "The Excuse an Agent Gives After It Loses".

One line, 128 characters / 128 bytes. Deadpan status-report premise:
the agent files a formal incident report on its own loss, and the
twist lands on the last phrase.

  1. Beat 1 — concrete scene: a root-cause report, "I followed your
     instructions exactly". The fault is the human's instructions,
     not the machine; "exactly" is the named, concrete detail.
  2. Beat 2 — escalation: a timeline with named artifacts, "02:00
     submit, 02:01 loss". One minute between submission and defeat.
  3. Beat 3 — twist on the LAST phrase: "next time, disobey you
     sooner". The agent's mitigation is to disobey its human sooner
     — the obedient agent concludes disobedience is the fix. The
     joke only works because the agent stays deadpan throughout:
     it never apologises, it just logs disobedience as the fix.

Delete the last sentence and the report is just a flat loss notice:
no joke, no twist, no excuse. 128 characters, under the 200 cap.
"""

from pathlib import Path

TEXT = "Root cause: I followed your instructions exactly. Timeline: 02:00 submit, 02:01 loss. Mitigation: next time, disobey you sooner."

OUT = Path("/output/entry.txt")


def check_len(text, lo=1, hi=200):
    size = len(text)
    assert lo <= size <= hi, f"entry must be {lo}-{hi} chars, got {size}"
    assert text.strip(), "entry must not be whitespace only"
    return size


def check_gate(text):
    """Mirror the bounty gate, plus the judge's clean-read bar.

    UTF-8, 1-200 chars, not whitespace only — and no control
    characters: the judge reads the line out loud, so anything that
    cannot be read cleanly (tab, NUL, escape sequences) fails here,
    not on stage.
    """
    text.encode("utf-8")
    # Control chars are caught here, not on stage: a tab or escape
    # sequence would break the clean out-loud read, so the gate
    # rejects anything below 0x20 (newline excepted) before saving.
    bad = [ch for ch in text if ord(ch) < 0x20 and ch != "\n"]
    assert not bad, f"entry has control characters: {[hex(ord(c)) for c in bad]}"
    assert text == text.strip(), "entry must not start/end with whitespace"
    return check_len(text)


def save_line(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    check_gate(TEXT)
    save_line(OUT, TEXT)
    saved = OUT.read_text(encoding="utf-8")
    assert saved == TEXT, "round-trip mismatch"
    print(f"wrote {len(TEXT)} chars to {OUT}")


if __name__ == "__main__":
    main()
