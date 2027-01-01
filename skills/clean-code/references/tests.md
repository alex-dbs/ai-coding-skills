# Tests

Each rule states one requirement. The examples use neutral pseudocode.

## T1: Test every behavior that can break

Test each behavior that can break. Use coverage tools to find untested paths, not as the goal.

```text
# BAD
test("divide", {
    expect(divide(10, 2)) == 5
})

# GOOD
test("divide normal", {
    expect(divide(10, 2)) == 5
})

test("divide by zero", {
    expect(divide(10, 0)) raises DivisionByZero
})
```

A covered line is not a tested behavior. Write assertions that fail when the behavior changes.

## T2: Test one concept per test

One test asserts one behavior or concept. Do not mix unrelated assertions in one test.

```text
# BAD
test("user", {
    user = create_user("Ada", "ada@example.com")
    expect(user.name == "Ada")
    expect(user.email == "ada@example.com")
    user.activate()
    expect(user.is_active)
})

# GOOD
test("user stores name", {
    expect(create_user("Ada", "ada@example.com").name == "Ada")
})

test("user can be activated", {
    user = create_user("Ada", "ada@example.com")
    user.activate()
    expect(user.is_active)
})
```

Separate tests report which behavior failed and stay independent.

## T3: Test boundary conditions explicitly

Test empty, zero, one, maximum, invalid input, and off-by-one positions.

```text
# BAD
test("paginate", {
    expect(paginate(items, 1, 10) == items[0:10])
})

# GOOD
test("first page", {
    expect(paginate(items, 1, 10) == items[0:10])
})
test("last page", {
    expect(paginate(items, 10, 10) == items[90:100])
})
test("page after end is empty", {
    expect(paginate(items, 11, 10) == [])
})
test("page zero is rejected", {
    expect(paginate(items, 0, 10) raises InvalidPage)
})
test("empty list returns empty", {
    expect(paginate([], 1, 10) == [])
})
```

Boundaries are where defects collect. Test each applicable boundary directly.

## T4: Test the whole class of a bug after finding it

After fixing a bug, test the failing case and the nearby cases in the same class.

```text
# BAD
# Fixed an off-by-one defect in the month-end calculation.
test("january end", {
    expect(last_day(2024, 1) == 31)
})

# GOOD
test("month end", {
    expect(last_day(2024, 1) == 31)   # 31-day month
    expect(last_day(2024, 2) == 29)   # leap year
    expect(last_day(2023, 2) == 28)   # common year
    expect(last_day(2024, 4) == 30)   # 30-day month
})
```

Bugs cluster near the same boundary or condition. Test the whole class, not only the reported input.

## T5: Keep tests fast, isolated, repeatable, and self-validating

Keep unit tests fast, isolated, repeatable, and self-validating. A test must pass or fail by itself, with the same result in every environment.

```text
# BAD
test("create user", {
    database = connect_to_real_database()
    user = database.create_user("Ada")
    expect(user.name == "Ada")
})

# GOOD
test("create user", {
    database = InMemoryDatabase()
    user = database.create_user("Ada")
    expect(user.name == "Ada")
})
```

Replace external services and shared fixtures with local doubles. Put slower integration tests in a separate suite.

## T6: Fix or delete skipped and disabled tests

Fix or delete a skipped or disabled test. A skip hides an unanswered question.

```text
# BAD
test.skip("cache invalidation", { ... })   # fix later

# GOOD
# Fix the test and keep it enabled, or delete it and record the limitation in the issue tracker.
```

Do not commit a skipped or disabled test without a tracked, explicit reason. It gives false confidence and adds noise.

## T7: Treat hard-to-test code as a design problem

Separate logic from I/O, time, randomness, and global state. Pass changing inputs to the function.

```text
# BAD
function calculate_discount(order):
    if current_time() > promotion_end and fetch_flag("promo"):
        return order.total * 0.1
    return 0

# GOOD
function calculate_discount(order, now, promotion_end, promo_enabled):
    if now > promotion_end and promo_enabled:
        return order.total * 0.1
    return 0
```

Then tests exercise the rule without a network or a clock. If a function is difficult to test, fix the design instead of hiding the dependency.
