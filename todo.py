#!/usr/bin/env python3
"""Minimal command-line to-do list manager backed by a JSON file."""

import json
import sys
from pathlib import Path

DATA_FILE = Path("todos.json")


def load() -> list[dict]:
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text())
    return []


def save(todos: list[dict]) -> None:
    DATA_FILE.write_text(json.dumps(todos, indent=2))


def add(text: str) -> None:
    todos = load()
    todos.append({"id": len(todos) + 1, "text": text, "done": False})
    save(todos)
    print(f"Added: {text}")


def list_todos(filter_status: str = "all") -> None:
    todos = load()
    if filter_status == "done":
        todos = [t for t in todos if t["done"]]
    elif filter_status == "pending":
        todos = [t for t in todos if not t["done"]]
    if not todos:
        print("No items.")
        return
    for t in todos:
        mark = "x" if t["done"] else " "
        print(f"[{mark}] {t['id']}. {t['text']}")


def complete(item_id: int) -> None:
    todos = load()
    for t in todos:
        if t["id"] == item_id:
            t["done"] = True
            save(todos)
            print(f"Completed: {t['text']}")
            return
    print(f"No item with id {item_id}.")


def delete(item_id: int) -> None:
    todos = load()
    remaining = [t for t in todos if t["id"] != item_id]
    if len(remaining) == len(todos):
        print(f"No item with id {item_id}.")
        return
    save(remaining)
    print(f"Deleted item {item_id}.")


# TODO: add a search command that finds items containing a given keyword
def search(keyword: str) -> None:
    todos = load()
    matches = [t for t in todos if keyword.lower() in t["text"].lower()]
    if not matches:
        print(f"No items matching '{keyword}'.")
        return
    for t in matches:
        mark = "x" if t["done"] else " "
        print(f"[{mark}] {t['id']}. {t['text']}")


USAGE = """Usage:
  todo.py add <text>
  todo.py list [all|done|pending]
  todo.py complete <id>
  todo.py delete <id>
  todo.py search <keyword>
"""


def main() -> None:
    args = sys.argv[1:]
    if not args:
        print(USAGE)
        return

    cmd, *rest = args

    if cmd == "add":
        if not rest:
            print("Provide text for the new item.")
            sys.exit(1)
        add(" ".join(rest))
    elif cmd == "list":
        filter_status = rest[0] if rest else "all"
        if filter_status not in ("all", "done", "pending"):
            print("Filter must be: all, done, or pending.")
            sys.exit(1)
        list_todos(filter_status)
    elif cmd == "complete":
        if not rest:
            print("Provide an item id.")
            sys.exit(1)
        complete(int(rest[0]))
    elif cmd == "delete":
        if not rest:
            print("Provide an item id.")
            sys.exit(1)
        delete(int(rest[0]))
    elif cmd == "search":
        if not rest:
            print("Provide a keyword to search.")
            sys.exit(1)
        search(" ".join(rest))
    else:
        print(USAGE)


if __name__ == "__main__":
    main()
