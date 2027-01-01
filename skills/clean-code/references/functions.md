# Functions

Each rule states one requirement. The examples use neutral pseudocode. Apply the mechanism with the target language's constructs.

## F1: Use at most three parameters

Use at most three data parameters. Group related parameters into a named record.

```text
# BAD
function create_user(name, email, age, country, timezone, language):
    ...

# GOOD
type UserDetails = { name, email, age, country, timezone, language }

function create_user(details: UserDetails):
    ...
```

A receiver or `self` does not count. If the parameters do not belong together, split the function instead of grouping unrelated values.

## F2: Return results, not output parameters

Return the result. Do not mutate a parameter to deliver an output.

```text
# BAD
function add_footer(report):
    report.content = report.content + "\n---"

# GOOD
function with_footer(report) -> Report:
    return copy(report, content = report.content + "\n---")
```

The signature shows that a new value is produced, and the input remains unchanged. For a measured in-place operation, name the mutation, for example `append_footer_in_place`.

## F3: Split flag arguments

A flag parameter that selects between different behaviors means the function does two things. Split it into two functions.

```text
# BAD
function render_page(is_test):
    if is_test:
        return render_test_page()
    return render_production_page()

# GOOD
function render_test_page(): ...

function render_production_page(): ...
```

Callers then state the behavior by name. Configuration values that do not select behavior, such as `page_size`, are not flags.

## F4: Delete dead functions

Delete functions that nothing calls.

```text
# BAD
function legacy_export(rows):   # no callers
    ...

# GOOD
# Delete the function. Version control keeps the history.
```

Dead functions hide live code and make changes look riskier than they are. Search the whole repository, including tests and configuration, before deleting.

## F5: Do one thing at one level of abstraction

A function does one thing and works at one level of abstraction.

```text
# BAD
function place_order(order):
    if order.items is empty:
        return error("empty order")
    if not charge_card(order.card, order.total):
        return error("payment failed")
    send_email(order.customer.email, render_receipt(order))
    for item in order.items:
        decrement_stock(item.sku, item.quantity)
    return success

# GOOD
function place_order(order):
    validate_order(order)
    charge_payment(order)
    send_receipt(order)
    reserve_inventory(order)
    return success
```

The good version has one level of policy. Each helper hides the details of one step. Extract a helper when its name describes a real operation, not just to shorten the function.

## F6: Use guard clauses and early returns

Handle invalid and edge cases first with early returns. Keep the main path at the lowest indentation.

```text
# BAD
function withdraw(account, amount):
    if account is active:
        if account.balance >= amount:
            account.balance = account.balance - amount
            return success
        else:
            return error("insufficient funds")
    else:
        return error("inactive account")

# GOOD
function withdraw(account, amount):
    if account is not active:
        return error("inactive account")
    if account.balance < amount:
        return error("insufficient funds")
    account.balance = account.balance - amount
    return success
```

Each guard states one rejected condition. The normal path stays linear.

## F7: Pass dependencies explicitly

Pass collaborators and environment values as explicit parameters or constructor arguments. Do not hide them in globals or ambient state.

```text
# BAD
TAX_TABLE = load_tax_table()

function calculate_tax(order):
    return order.subtotal * TAX_TABLE[order.region]

# GOOD
function calculate_tax(order, tax_table):
    return order.subtotal * tax_table[order.region]
```

The signature shows what the function needs. Callers control the value in tests and in different environments. A fixed, immutable domain constant is not a hidden dependency.
