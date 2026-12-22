import json
import os
from pathlib import Path
import shlex
import sys
import tempfile


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False, encoding="utf-8") as file:
        json.dump(data, file, allow_nan=False, sort_keys=True)
    os.replace(file.name, path)


def run(folder, command):
    state = folder / STATE
    backup = folder / (STATE + ".backup")
    if command == "restore":
        data = json.loads(backup.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("invalid backup")
        save(state, data)
        return data
    data = json.loads(state.read_text(encoding="utf-8")) if state.exists() else {}
    if command == "backup":
        save(backup, data)
        return "backup saved"
    if command == "show":
        return data
    args = shlex.split(command)
    if not args:
        raise ValueError("missing command")
    output = handle(data, *args)
    save(state, data)
    return output
STATE = "open-salon-booking.json"

def handle(data, action, *args):
    bookings = data.setdefault("bookings", {})
    if action == "list" and len(args) == 1:
        resource = args[0]
        return sorted([[key,value["start"],value["end"]] for key,value in bookings.items()
                       if value["resource"] == resource and not value["cancelled"]], key=lambda row:row[1])
    if action == "cancel" and len(args) == 1 and args[0] in bookings:
        bookings[args[0]]["cancelled"] = True
        return "cancelled"
    if action != "book" or len(args) != 4:
        raise ValueError("invalid command")
    key, resource, raw_start, raw_end = args
    start, end = int(raw_start), int(raw_end)
    value = {"resource":resource,"start":start,"end":end,"cancelled":False}
    if not key or not resource or start >= end:
        raise ValueError("invalid interval")
    if key in bookings:
        if bookings[key] != value:
            raise ValueError("conflicting replay")
        return value
    for existing in bookings.values():
        if not existing["cancelled"] and existing["resource"] == resource and start < existing["end"] and end > existing["start"]:
            raise ValueError("occupied")
    bookings[key] = value
    return value


if __name__ == "__main__":
    print("open-salon-booking")
    print("show | backup | restore | quit")
    for line in sys.stdin:
        if line.strip() == "quit":
            break
        try:
            print(json.dumps(run(Path.cwd(), line.strip()), ensure_ascii=True))
        except (ValueError, KeyError, TypeError, OSError, IndexError) as error:
            print("Check input or local data:", type(error).__name__)
