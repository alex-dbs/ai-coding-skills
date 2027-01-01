# Names

Each rule states one requirement. The examples use neutral pseudocode. Apply the rule with the target language's naming conventions.

## N1: Choose names that reveal intent

A name states what the value or operation means. The reader must not need a comment or a mental lookup to understand it.

```text
# BAD
d = 86400
function proc(values):
    return filter(values, value -> value > 0)

# GOOD
SECONDS_PER_DAY = 86400
function filter_positive_numbers(values):
    return filter(values, value -> value > 0)
```

## N2: Name at the concept's abstraction level

Use the name the caller cares about. Do not put the storage mechanism or an implementation detail in the name.

```text
# BAD
function get_map_of_user_ids_to_names(users): ...

# GOOD
function get_user_directory(users): ...
```

The caller wants the directory. The implementation can change without renaming the function.

## N3: Use standard domain and pattern names

Use the vocabulary of the domain, established patterns, and the language community. Invent a new label only for a new concept.

```text
# BAD
function calc_stuff(p, r, t): ...

# GOOD
function calculate_amortization(principal, annual_rate, term_months): ...
```

Names such as Factory, Repository, Adapter, and Observer are useful only when the code implements that pattern.

## N4: Make names unambiguous

Each name has one meaning. Each parameter identifies its role.

```text
# BAD
function rename(source, target): ...

# GOOD
function rename_file(old_path, new_path): ...
```

A reader can swap `source` and `target`, or guess what kind of thing is renamed. The explicit names remove the doubt.

## N5: Match name length to scope

Short names fit tiny scopes. A public interface, module constant, or long-lived variable needs a descriptive, searchable name.

```text
# BAD
MAX = 5

# GOOD
MAX_RETRY_ATTEMPTS = 5

# Short names are fine in tiny scopes:
for n in numbers:
    total = total + n
```

## N6: Do not encode types or scopes in names

Use the name for meaning. The language and editor show the type and scope.

```text
# BAD
str_name = "Ada"
users_array = []
user_count_int = 0
class IUserRepository: ...

# GOOD
name = "Ada"
users = []
user_count = 0
class UserRepository: ...
```

Type and kind prefixes repeat what the language shows, and they become false when the type changes. Visibility conventions such as Go's capitalization or Python's leading underscore are not type encodings.

## N7: Name side effects in the function name

The name includes every observable effect. If a function creates, writes, deletes, or sends, the name says so.

```text
# BAD
function get_config(path):
    if not exists(path):
        write_file(path, "{}")
    return read_json(path)

# GOOD
function get_or_create_config(path):
    if not exists(path):
        write_file(path, "{}")
    return read_json(path)
```

A name that promises a read must not create, delete, write, or send. If the effect is not intended, remove it.
