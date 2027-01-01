# General rules

These rules cover boundaries, duplication, structure, state, constants, errors, and coupling. Each rule states one requirement. The examples use neutral pseudocode.

## G1: Handle boundary conditions explicitly

Check boundary conditions at the point they apply. Boundaries include empty, zero, one, maximum, minimum, invalid input, and off-by-one positions.

```text
# BAD
function average(values):
    return sum(values) / len(values)

# GOOD
function average(values):
    if values is empty:
        raise EmptyCollection
    return sum(values) / len(values)
```

State the policy for each boundary in code. Do not let an accidental crash or a default value decide the behavior.

## G2: Do not bypass or suppress safety checks

Fix the condition that failed. Do not remove or weaken a safety check to silence it.

```text
# BAD
function process_age(input):
    value = unsafe_cast_to_int(input)
    return value

# GOOD
function process_age(input):
    value = parse_int(input)        # invalid input fails here
    if value < 0 or value > 150:
        raise ValidationError("age out of range")
    return value
```

Type checks, validation, assertions, linter rules, and tests protect the system. If a check is wrong, change that check explicitly and state why.

## G3: Keep one authoritative representation of each rule

Keep one authoritative representation for each piece of knowledge. Duplicate logic drifts when the rule changes.

```text
# BAD
function ca_total(subtotal):
    return subtotal * 1.0825

function ny_total(subtotal):
    return subtotal * 1.07

# GOOD
TAX_RATES = { CA: 0.0825, NY: 0.07 }

function total(subtotal, state):
    return subtotal * (1 + TAX_RATES[state])
```

Duplicate code only when the copies represent separate rules that can change for different reasons.

## G4: Delete dead code and unused declarations

Delete code that nothing uses: unreachable branches, unused imports, unused variables, and unused private helpers.

```text
# BAD
import legacy_formatter
ITEMS_PER_PAGE = 20   # never read

function list_users(users):
    return users

# GOOD
function list_users(users):
    return users
```

Dead code hides live code and slows every reader. Delete functions with no callers under F4.

## G5: Keep variables close to use and scope minimal

Declare a variable where it is needed and in the smallest scope that works.

```text
# BAD
result = none
for item in items:
    result = compute(item)
    record(item, result)

# GOOD
for item in items:
    result = compute(item)
    record(item, result)
```

A wider scope keeps values alive longer and invites accidental reuse. Limit mutable state to the block that needs it.

## G6: Follow the project's conventions consistently

Follow the project's formatting, naming, layout, error, and test conventions in every file you touch.

```text
# BAD
# The same module uses snake_case.
function getUser(): ...
function load_profile(): ...

# GOOD
function get_user(): ...
function load_profile(): ...
```

Run the configured formatter and linter. Match neighboring code instead of introducing a personal style.

## G7: Remove code that does nothing

Remove redundant branches, no-op wrappers, empty blocks, and expressions that do not change behavior.

```text
# BAD
function is_valid(value):
    if value > 0:
        return true
    else:
        return false

# GOOD
function is_valid(value):
    return value > 0
```

Every line carries meaning. Shorter code is not the goal by itself.

## G8: Avoid artificial coupling

Depend only on what the code actually needs. Do not connect unrelated rules, modules, or side effects.

```text
# BAD
SHIPPING_RATE = 5
RETURN_WINDOW_DAYS = SHIPPING_RATE * 6   # two unrelated rules coupled

# GOOD
SHIPPING_RATE = 5
RETURN_WINDOW_DAYS = 30
```

A change to shipping must not silently change the return window. Also remove dependencies that the task does not require.

## G9: Keep behavior with the data it uses

Put an operation with the data it mostly uses. Do not scatter the data's fields across other modules.

```text
# BAD
function shipping_cost(order):
    if order.weight > 10:
        return order.weight * order.heavy_rate
    return order.weight * order.standard_rate

# GOOD
class Order:
    function shipping_cost():
        if self.weight > 10:
            return self.weight * self.heavy_rate
        return self.weight * self.standard_rate
```

In a module-based or functional language, place the operation in the module that owns the data.

## G10: Prefer polymorphic dispatch to type-tag conditionals

Prefer dispatch through a type to a chain of conditionals that checks a type tag. Each case owns its behavior.

```text
# BAD
function calculate_pay(employee):
    if employee.kind == "salaried":
        return employee.salary
    if employee.kind == "hourly":
        return employee.hours * employee.rate
    if employee.kind == "commissioned":
        return employee.base + employee.commission

# GOOD
interface Employee:
    function calculate_pay() -> Money

class SalariedEmployee implements Employee:
    function calculate_pay(): return self.salary

class HourlyEmployee implements Employee:
    function calculate_pay(): return self.hours * self.rate

class CommissionedEmployee implements Employee:
    function calculate_pay(): return self.base + self.commission
```

Adding a new kind adds one implementation and leaves existing code unchanged. A base type must not check or import its concrete subtypes. In a language without classes, use a tagged union with exhaustive matching or a dispatch table.

## G11: Make intent obvious

Write the operation a reader expects. Replace unexplained arithmetic tricks, nested expressions, and compact encodings with a named operation.

```text
# BAD
return ((x & 0x0f) << 4) | (y & 0x0f)

# GOOD
return pack_coordinates(x, y)
```

A reader must not reverse-engineer the code. Keep a necessary optimization only with a clear local explanation.

## G12: Minimize the public interface

Expose only the operations callers need. Keep fields and helpers private.

```text
# BAD
class UserStore:
    public cache
    public rows
    public function normalize(row): ...
    public function find(id): ...

# GOOD
class UserStore:
    private cache
    private function normalize(row): ...
    public function find(id): ...
```

Every public name becomes a contract. Use the language's visibility feature or module export rules.

## G13: Replace magic numbers and strings with named constants

Replace magic numbers and magic strings with a named constant or enum member.

```text
# BAD
if elapsed_seconds > 86400:
    expire(session)

# GOOD
SECONDS_PER_DAY = 86400
if elapsed_seconds > SECONDS_PER_DAY:
    expire(session)
```

A name states what the value means. A literal used once can stay literal when it is the clearest expression of the rule.

## G14: Handle errors specifically

Catch only the errors you can handle. Do not swallow failures or turn different failures into one vague value.

```text
# BAD
function load_user(id):
    try:
        return database.find_user(id)
    catch any error:
        return none

# GOOD
function load_user(id):
    # Missing user raises NotFound. Other errors reach the caller.
    return database.find_user(id)
```

Callers must be able to tell a missing user from an unavailable database. Add context when you rethrow and keep the original cause.

## G15: Prefer positive, named conditions

State conditions in positive terms. Give a complex condition a name that says what it means.

```text
# BAD
if not not_ready and not access_denied:
    start()

# GOOD
is_ready = status == READY
has_access = access_level >= REQUIRED_LEVEL
if is_ready and has_access:
    start()
```

Positive conditions are easier to read and less likely to be inverted by mistake.

## G16: Name and encapsulate boundary logic

Give repeated boundary formulas and limit checks one home.

```text
# BAD
for i in range(len(items)):
    if i + 1 == len(items):
        last = items[i]
...
total_pages = (count + page_size - 1) / page_size
...
remaining = (count + page_size - 1) / page_size - current_page

# GOOD
function is_last_index(items, i):
    return i + 1 == len(items)

function page_count(count, page_size):
    return (count + page_size - 1) / page_size
```

The boundary is then easy to test once and change once.

## G17: Make required call order explicit

If calls must happen in a fixed order, enforce that order in the API. Do not rely on comments or caller memory.

```text
# BAD
connection = open_socket(address)
# The caller must call configure, then authenticate, before send.
configure(connection, options)
authenticate(connection, credentials)

# GOOD
function connect(address, options, credentials) -> Connection:
    connection = open_socket(address)
    configure(connection, options)
    authenticate(connection, credentials)
    return connection
```

Return an object that is ready to use, or use types and state to reject an invalid sequence. An API that can be used in the wrong order will be used in the wrong order.

## G18: Talk to immediate collaborators

Do not reach through several internal objects to get a value.

```text
# BAD
output_dir = context.options.scratch_dir.absolute_path

# GOOD
output_dir = context.get_scratch_dir()
```

A long chain couples the caller to the structure inside other objects. A direct operation keeps that structure private. Plain data records can be read directly.

## G19: Resolve configuration at the top level

Read and validate configuration at the entry point. Pass the resolved value down.

```text
# BAD
function format_report(rows):
    if global_config["format"] == "pdf":
        return render_pdf(rows)
    return render_csv(rows)

# GOOD
function format_report(rows, format):
    if format == "pdf":
        return render_pdf(rows)
    return render_csv(rows)
```

Lower functions receive what they need and are easy to test with another value. They do not depend on global settings deep inside business logic.
