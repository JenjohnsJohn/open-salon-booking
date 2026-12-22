# open-salon-booking

**Developer preview · MIT**

## Purpose

Reserve non-overlapping salon appointments by resource.

## Run

Requires Python 3.12 or later. Run `python app.py` from a fresh working directory, enter one command per line, and type `quit` when finished.

The application saves state atomically in `open-salon-booking.json`. Use `show` to inspect it, `backup` to replace the previous snapshot, and `restore` to replace current state from that trusted local snapshot.

## Commands

`book ID RESOURCE START END`, `cancel ID`, and `list RESOURCE`.

## Test

Run `python -m unittest -v`. The test completes a user journey, reopens saved state, damages a temporary state file, restores its backup, and verifies that a rejected command does not change recovered data.

## Limitations

Whole-minute positions in one local day. No personal data, notifications, recurrence, time zones, or payments. This preview supports one local writer. State and backup files are plaintext. Keep personal data and credentials out of both files.

## Project documents

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)

