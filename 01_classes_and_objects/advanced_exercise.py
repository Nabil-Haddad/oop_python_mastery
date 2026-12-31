# MODULE 01 — ADVANCED EXERCISES (production-style + interview problems)
#
# Everything here only needs Module 1 ideas: classes, __init__, self, methods,
# and object identity. The difficulty comes from real-world traps, not new syntax.
#
# HOW TO USE
#   1. Solve each problem by editing the stub class in the "YOUR CODE" section.
#   2. Run:  python advanced_exercise.py
#      Each problem reports PASS / FAIL independently, so you can go in any order.
#   3. Don't peek at the tests first. Read the spec, write the code, then run.
#
# Difficulty: P1 warm-up | P2-P4 production | P5-P8 interview-level


import time  # used by P5 as the default clock


# =============================================================================
# YOUR CODE
# =============================================================================


# -----------------------------------------------------------------------------
# P1. PREDICT THE OUTPUT  (no running code first, commit to an answer!)
# -----------------------------------------------------------------------------
# Read each snippet and fill in what the LAST expression evaluates to.
# Only then run the file to check yourself. Each of these is a real bug
# (or a classic interview question) that has burned people in production.
#
# q1:
#     class Box:
#         def __init__(self, items=[]):
#             self.items = items
#     a = Box(); b = Box()
#     a.items.append(1)
#     b.items                                  -> ?
#
# q2:
#     class User:
#         def __init__(self, name): self.name = name
#         def greet(self): return "hi " + self.name
#     u = User("ann")
#     g = u.greet
#     u.name = "bob"
#     g()                                      -> ?
#
# q3:
#     u1 = User("a"); u2 = u1; u2.name = "z"
#     (u1.name, u1 is u2)                      -> ?
#
# q4:
#     User.greet(User("cy"))                   -> ?
#
# q5:
#     u = User("a"); u.age = 3; v = User("b")
#     hasattr(v, "age")                        -> ?
#
# q6:
#     class P:
#         def __init__(self, tags): self.tags = tags
#     t = ["a"]; p = P(t); t.append("b")
#     p.tags                                   -> ?
#
# q7:
#     a = User("x"); b = User("x")
#     (a == b, a.name == b.name)               -> ?     (no __eq__ is defined)

ANSWERS = {
    "q1": [1],
    "q2": 'hi bob',
    "q3": ('z', True),
    "q4": 'hi cy',
    "q5": False,
    "q6": ['a' , 'b'],
    "q7": (False,True),
}


# -----------------------------------------------------------------------------
# P2. VALIDATED, "IMMUTABLE-STYLE" CONFIG
# -----------------------------------------------------------------------------
# Production story: a training job crashed 6 hours in because someone passed
# batch_size=0 (or "32" as a string). Fail at construction time, not hours later.
#
# ModelConfig(model_name, learning_rate, batch_size)
#   - model_name: non-empty str           else ValueError
#   - learning_rate: int/float, > 0       else ValueError
#   - batch_size: int, > 0 (bool is NOT ok; `True` is technically an int!)
#                                         else ValueError
#   - with_overrides(**changes) -> returns a NEW ModelConfig with the changes
#     applied. The original must NOT be modified. The new config is validated
#     too. An unknown field name raises TypeError.
#   - summary() -> "resnet50 | lr=0.001 | batch=32"
#
# Hint: how can with_overrides build the new object without repeating the
# field names in three places?

class ModelConfig:

    _FIELDS = ("model_name", "learning_rate", "batch_size")

    def __init__(self, model_name, learning_rate, batch_size):
        if not isinstance(model_name , str) or len(model_name) <= 0:
            raise ValueError('The model name must be an non empty string ')
        
        if not isinstance(learning_rate, (int, float)) or learning_rate <= 0:
            raise ValueError('The learning rate must be positive integer or float ')
        
        if isinstance(batch_size, bool) or not isinstance(batch_size, int) or batch_size <= 0:
                raise ValueError('batch_size must be positive integer')
        
        self.model_name = model_name
        self.learning_rate = learning_rate
        self.batch_size = batch_size

    def with_overrides(self ,**changes):
        unknown = set(changes) - set(self._FIELDS)
        if unknown:
            raise TypeError(f"unknown field(s): {sorted(unknown)}")
        values = {name : getattr(self, name) for name in self._FIELDS}
        values.update(changes)
        return ModelConfig(**values)

    def summary(self):
        return f'{self.model_name} | lr={self.learning_rate} | batch={self.batch_size}'

            



# -----------------------------------------------------------------------------
# P3. THE ALIASING TRAP
# -----------------------------------------------------------------------------
# Production story: two experiments in a notebook mysteriously shared tags,
# because of a mutable default argument AND because the constructor stored the
# caller's list directly.
#
# Experiment(name, tags=None)
#   - Each experiment owns its OWN tag list, even when none is passed.
#   - If the caller passes a list, later changes to the caller's list must NOT
#     leak into the experiment (and vice versa).
#   - add_tag(tag): appends if not already present (keep insertion order).
#   - get_tags() -> a COPY of the tags (callers must not be able to mutate
#     internal state through the return value).

class Experiment:
    pass  # replace with your implementation


# -----------------------------------------------------------------------------
# P4. JOB STATE MACHINE
# -----------------------------------------------------------------------------
# Production story: a worker marked a failed job "done" and nobody noticed.
# Objects should REFUSE illegal state changes.
#
# Job(name, max_retries=2)
#   status starts as "pending". attempts starts at 0.
#   Legal transitions:
#     start()            pending -> running      (attempts += 1)
#     finish(result)     running -> done         (stores .result)
#     fail(error)        running -> failed       (stores .error)
#     retry()            failed  -> pending      only if attempts <= max_retries
#                                                (so max_retries=2 allows 3 total runs)
#   Anything else raises RuntimeError and leaves the job UNCHANGED.
#   retry() when out of retries raises RuntimeError too.
#   is_terminal() -> True if status is "done", or "failed" with no retries left.

class Job:
    pass  # replace with your implementation


# -----------------------------------------------------------------------------
# P5. SLIDING-WINDOW RATE LIMITER   (very common interview + real API code)
# -----------------------------------------------------------------------------
# RateLimiter(max_calls, period_seconds, clock=time.monotonic)
#   - allow() -> True and records the call if fewer than max_calls calls were
#     ACCEPTED in the last `period_seconds`; otherwise False (and records nothing).
#   - A call made at time t0 stops counting once now - t0 >= period_seconds.
#   - `clock` is a zero-arg function returning "now". Injecting it is what makes
#     time-dependent code testable without sleeping. Use self.clock(), never
#     time.time() directly inside the logic.
#   - remaining() -> how many more calls would be allowed right now.
#   - Memory must not grow forever: drop expired timestamps.

class RateLimiter:
    pass  # replace with your implementation


# -----------------------------------------------------------------------------
# P6. MIN STACK   (classic interview)
# -----------------------------------------------------------------------------
# MinStack with push(x), pop(), top(), get_min(), size(). ALL O(1).
#   - pop()/top()/get_min() on an empty stack raise IndexError.
#   - get_min() must stay correct after pops (this is the whole trick!).
#   - Duplicates of the minimum are the usual place solutions break.

class MinStack:
    pass  # replace with your implementation


# -----------------------------------------------------------------------------
# P7. BANK ACCOUNT WITH ATOMIC TRANSFER   (classic interview + real invariant)
# -----------------------------------------------------------------------------
# Amounts are INTEGER cents (never use floats for money).
#
# class InsufficientFunds(Exception)  -- already provided below.
#
# Account(owner, balance=0)
#   - deposit(amount): amount must be int > 0 else ValueError. Records history.
#   - withdraw(amount): amount must be int > 0 else ValueError;
#                       raises InsufficientFunds if amount > balance.
#   - transfer_to(other, amount): moves money to another Account.
#       * ATOMIC: if anything fails, BOTH accounts' balances and histories must
#         be exactly as before. No half-done transfer.
#       * transferring to the same account raises ValueError.
#   - history: list of tuples (kind, amount), kind in
#       "deposit" | "withdraw" | "transfer_out" | "transfer_in"
#   - A negative starting balance raises ValueError.

class InsufficientFunds(Exception):
    pass


class Account:
    pass  # replace with your implementation


# -----------------------------------------------------------------------------
# P8. LRU CACHE   (the most-asked "design a class" interview question)
# -----------------------------------------------------------------------------
# LRUCache(capacity)
#   - capacity <= 0 raises ValueError.
#   - get(key) -> value, or None if missing. A hit makes key "most recently used".
#   - put(key, value): inserts/updates; makes key most recently used.
#     When size would exceed capacity, evict the LEAST recently used key.
#   - size() -> current number of entries.
#   - keys_by_recency() -> list of keys, least recent first.
#   Both get and put should be O(1). (Hint: a plain dict remembers insertion
#   order, or look at collections.OrderedDict.move_to_end.)

class LRUCache:
    pass  # replace with your implementation


# =============================================================================
# TESTS  (don't edit below this line)
# =============================================================================


def check_p1():
    expected = {
        "q1": [1],
        "q2": "hi bob",
        "q3": ("z", True),
        "q4": "hi cy",
        "q5": False,
        "q6": ["a", "b"],
        "q7": (False, True),
    }
    wrong = [k for k, v in expected.items() if ANSWERS.get(k) != v]
    assert not wrong, f"wrong or unanswered: {wrong}"


def check_p2():
    cfg = ModelConfig("resnet50", 0.001, 32)
    assert (cfg.model_name, cfg.learning_rate, cfg.batch_size) == ("resnet50", 0.001, 32)
    assert cfg.summary() == "resnet50 | lr=0.001 | batch=32"

    bad_args = [
        ("", 0.1, 8), (123, 0.1, 8),
        ("m", 0, 8), ("m", -1, 8), ("m", "0.1", 8),
        ("m", 0.1, 0), ("m", 0.1, -4), ("m", 0.1, "32"), ("m", 0.1, 8.0), ("m", 0.1, True),
    ]
    for args in bad_args:
        try:
            ModelConfig(*args)
        except ValueError:
            continue
        raise AssertionError(f"ModelConfig{args} should raise ValueError")

    new = cfg.with_overrides(batch_size=64, learning_rate=0.01)
    assert new is not cfg
    assert (new.model_name, new.learning_rate, new.batch_size) == ("resnet50", 0.01, 64)
    assert (cfg.learning_rate, cfg.batch_size) == (0.001, 32), "original was mutated!"
    assert cfg.with_overrides().summary() == cfg.summary()

    try:
        cfg.with_overrides(batch_size=0)
    except ValueError:
        pass
    else:
        raise AssertionError("with_overrides must validate the new values")
    try:
        cfg.with_overrides(momentum=0.9)
    except TypeError:
        pass
    else:
        raise AssertionError("unknown field should raise TypeError")
    assert cfg.batch_size == 32


def check_p3():
    e1, e2 = Experiment("a"), Experiment("b")
    e1.add_tag("x")
    assert e2.get_tags() == [], "experiments share a default list!"
    assert e1.get_tags() == ["x"]

    shared = ["p", "q"]
    e3 = Experiment("c", shared)
    shared.append("leak")
    assert e3.get_tags() == ["p", "q"], "constructor stored caller's list directly"
    e3.add_tag("r")
    assert shared == ["p", "q", "leak"], "experiment mutated the caller's list"

    e3.add_tag("p")  # duplicate ignored
    assert e3.get_tags() == ["p", "q", "r"]

    out = e3.get_tags()
    out.append("hack")
    assert e3.get_tags() == ["p", "q", "r"], "get_tags exposed internal list"


def check_p4():
    j = Job("train", max_retries=2)
    assert (j.status, j.attempts) == ("pending", 0)
    assert not j.is_terminal()

    for illegal in (lambda: j.finish(1), lambda: j.fail("e"), lambda: j.retry()):
        try:
            illegal()
        except RuntimeError:
            pass
        else:
            raise AssertionError("illegal transition from pending was allowed")
    assert (j.status, j.attempts) == ("pending", 0)

    j.start()
    assert (j.status, j.attempts) == ("running", 1)
    try:
        j.start()
    except RuntimeError:
        pass
    else:
        raise AssertionError("start() while running must raise")
    assert j.attempts == 1, "failed start() must not change attempts"

    j.fail("oom")
    assert j.status == "failed" and j.error == "oom"
    assert not j.is_terminal()
    j.retry()
    assert j.status == "pending"
    j.start(); j.fail("oom2"); j.retry()      # attempts == 2
    j.start(); j.fail("oom3")                 # attempts == 3 -> out of retries
    assert j.attempts == 3 and j.status == "failed"
    assert j.is_terminal()
    try:
        j.retry()
    except RuntimeError:
        pass
    else:
        raise AssertionError("retry beyond max_retries must raise")
    assert j.status == "failed"

    ok = Job("eval")
    ok.start(); ok.finish({"acc": 0.9})
    assert ok.status == "done" and ok.result == {"acc": 0.9} and ok.is_terminal()
    try:
        ok.fail("x")
    except RuntimeError:
        pass
    else:
        raise AssertionError("done job must not become failed")
    assert ok.status == "done"


def check_p5():
    class FakeClock:
        def __init__(self): self.t = 0.0
        def __call__(self): return self.t

    clock = FakeClock()
    rl = RateLimiter(3, 10, clock=clock)
    assert rl.remaining() == 3
    assert [rl.allow() for _ in range(3)] == [True, True, True]
    assert rl.remaining() == 0
    assert rl.allow() is False
    clock.t = 9.9
    assert rl.allow() is False, "calls at t=0 are still inside the window"
    clock.t = 10.0
    assert rl.allow() is True, "calls at t=0 expire exactly at t=10"
    assert rl.remaining() == 2

    # staggered expiry
    clock2 = FakeClock()
    rl2 = RateLimiter(2, 10, clock=clock2)
    assert rl2.allow()                 # t=0
    clock2.t = 5
    assert rl2.allow()                 # t=5
    assert not rl2.allow()             # rejected, must NOT be recorded
    clock2.t = 10
    assert rl2.allow()                 # t=0 expired, t=5 alive -> 1 slot
    assert not rl2.allow()
    clock2.t = 15
    assert rl2.allow()                 # t=5 expired
    # rejected calls were not recorded, so memory stays bounded
    clock2.t = 1000
    rl2.allow()
    stored = [v for v in vars(rl2).values() if isinstance(v, (list, tuple)) or hasattr(v, "popleft")]
    assert all(len(s) <= 2 for s in stored), "expired timestamps are not being dropped"

    # default clock really is time-based (smoke test, no sleeping)
    real = RateLimiter(1, 60)
    assert real.allow() and not real.allow()


def check_p6():
    s = MinStack()
    for fn in (s.pop, s.top, s.get_min):
        try:
            fn()
        except IndexError:
            pass
        else:
            raise AssertionError("empty stack operation should raise IndexError")

    s.push(5); s.push(3); s.push(7); s.push(3); s.push(1)
    assert (s.top(), s.get_min(), s.size()) == (1, 1, 5)
    assert s.pop() == 1 and s.get_min() == 3
    assert s.pop() == 3 and s.get_min() == 3, "duplicate minimum handled wrong"
    assert s.pop() == 7 and s.get_min() == 3
    assert s.pop() == 3 and s.get_min() == 5
    assert s.pop() == 5 and s.size() == 0
    s.push(-2)
    assert s.get_min() == -2


def check_p7():
    a, b = Account("ann", 1000), Account("bob")
    a.deposit(500)
    a.withdraw(200)
    assert a.balance == 1300
    assert a.history == [("deposit", 500), ("withdraw", 200)]

    a.transfer_to(b, 300)
    assert (a.balance, b.balance) == (1000, 300)
    assert a.history[-1] == ("transfer_out", 300)
    assert b.history == [("transfer_in", 300)]

    snap = (a.balance, list(a.history), b.balance, list(b.history))

    def unchanged():
        return snap == (a.balance, list(a.history), b.balance, list(b.history))

    try:
        a.transfer_to(b, 10_000)
    except InsufficientFunds:
        pass
    else:
        raise AssertionError("overdraft transfer must raise InsufficientFunds")
    assert unchanged(), "failed transfer left partial state"

    for bad in (0, -5, 1.5, "10"):
        try:
            a.transfer_to(b, bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"transfer amount {bad!r} should raise ValueError")
        assert unchanged()
    try:
        a.transfer_to(a, 10)
    except ValueError:
        pass
    else:
        raise AssertionError("self-transfer must raise ValueError")
    assert unchanged()

    for bad in (0, -1, 2.5):
        for method in (a.deposit, a.withdraw):
            try:
                method(bad)
            except ValueError:
                pass
            else:
                raise AssertionError(f"{method.__name__}({bad!r}) should raise ValueError")
    try:
        Account("neg", -1)
    except ValueError:
        pass
    else:
        raise AssertionError("negative opening balance must raise ValueError")
    try:
        a.withdraw(10**9)
    except InsufficientFunds:
        pass
    else:
        raise AssertionError("overdraft must raise InsufficientFunds")


def check_p8():
    try:
        LRUCache(0)
    except ValueError:
        pass
    else:
        raise AssertionError("capacity 0 should raise ValueError")

    c = LRUCache(2)
    assert c.get("a") is None
    c.put("a", 1); c.put("b", 2)
    assert c.get("a") == 1                     # a is now most recent
    c.put("c", 3)                              # evicts b
    assert c.get("b") is None
    assert c.keys_by_recency() == ["a", "c"]
    c.put("a", 10)                             # update, not insert -> no eviction
    assert c.size() == 2 and c.get("a") == 10
    assert c.keys_by_recency() == ["c", "a"]
    c.put("d", 4)                              # evicts c
    assert c.get("c") is None and c.keys_by_recency() == ["a", "d"]

    one = LRUCache(1)
    one.put("x", 1); one.put("y", 2)
    assert one.get("x") is None and one.get("y") == 2 and one.size() == 1

    c3 = LRUCache(2)
    c3.put("k", None)                          # a stored None is still an entry
    assert c3.size() == 1


CHECKS = [
    ("P1 predict the output", check_p1),
    ("P2 validated config", check_p2),
    ("P3 aliasing trap", check_p3),
    ("P4 job state machine", check_p4),
    ("P5 rate limiter", check_p5),
    ("P6 min stack", check_p6),
    ("P7 atomic bank transfer", check_p7),
    ("P8 LRU cache", check_p8),
]

if __name__ == "__main__":
    passed = 0
    for title, fn in CHECKS:
        try:
            fn()
        except Exception as e:  # noqa: BLE001 - we want to report anything
            print(f"FAIL  {title}: {type(e).__name__}: {e}")
        else:
            print(f"PASS  {title}")
            passed += 1
    print(f"\n{passed}/{len(CHECKS)} problems solved")
