# Comments

Each rule states one requirement. The examples use neutral pseudocode.

## C1: Keep metadata out of comments

Comments hold technical information about the code. Authors, dates, and change history belong in version control.

```text
# BAD
# Author: Ada
# Created: 2024-01-15
# Ticket: JIRA-123
function apply_tax(amount): ...

# GOOD
function apply_tax(amount): ...
```

Version control records who changed the code, when, and for which ticket. Keep a ticket reference only when it explains a constraint that the code cannot show.

## C2: Delete obsolete comments

Update or delete a comment that no longer matches the code.

```text
# BAD
# Returns null when the entry is missing.
function load_entry(key):
    if key in cache:
        return cache[key]
    raise CacheMiss(key)

# GOOD
function load_entry(key):
    if key in cache:
        return cache[key]
    raise CacheMiss(key)
```

A comment that contradicts the code misleads every reader. Update or delete it in the same change that changes the code.

## C3: Delete comments that restate the code

Delete comments that repeat what the code already says. Keep comments that explain why or state a non-obvious constraint.

```text
# BAD
i = i + 1      # increment i
save(user)     # save the user

# GOOD
i = i + 1
save(user)

# Keep a comment only for the non-obvious reason:
display_position = i + 1   # display positions start at 1
```

A comment that repeats the code adds words, not information. The code already says what it does.

## C4: Use comments for reasons, constraints, and contracts

When code needs a comment, explain the reason, a non-obvious constraint, a warning, or a public contract. Write it in short, correct prose.

```text
# BAD
# magic number
if elapsed_seconds > 30:
    close_connection()

# GOOD
# The gateway drops idle connections after 30 seconds.
# Close first to avoid writing to a half-open socket.
if elapsed_seconds > 30:
    close_connection()
```

A reader can see what the code does. The comment must add why. For a public interface, state inputs, outputs, errors, units, and side effects.

## C5: Delete commented-out code

Delete commented-out code. Version control preserves it.

```text
# BAD
# function old_total(items):
#     return sum(item.price for item in items)

function total(items):
    return sum(item.price for item in items)

# GOOD
function total(items):
    return sum(item.price for item in items)
```

Commented-out code becomes stale and hides the live code. Recovering it from history takes seconds.
