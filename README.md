# code-plateau-test

A minimal command-line to-do list manager backed by a JSON file.

## Usage

```
python todo.py add <text>          # add a new item
python todo.py list [all|done|pending]  # list items
python todo.py complete <id>       # mark an item done
python todo.py delete <id>         # remove an item
python todo.py search <keyword>    # find items by keyword
```

## Example

```
$ python todo.py add "Buy groceries"
Added: Buy groceries
$ python todo.py add "Write tests"
Added: Write tests
$ python todo.py list
[ ] 1. Buy groceries
[ ] 2. Write tests
$ python todo.py complete 1
Completed: Buy groceries
$ python todo.py list done
[x] 1. Buy groceries
$ python todo.py search "test"
[ ] 2. Write tests
```
