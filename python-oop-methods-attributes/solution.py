from typing import Any


class Accumulator:
    """
    Keeps a running total.

    __init__(self):
        Set the attribute `total` to 0.

    add(self, x):
        Add `x` to self.total, then return `self` (so calls can
        be chained).

    value(self):
        Return the current total.
    """

    def __init__(self) -> None:
        self.total = 0

    def add(self, x: int) -> Any:
        """
        Implement a class with methods that act on the instance they are called on, functions that call methods explicitly through the class to expose what `self` really is and a class that tracks how many instances exist using a class attribute, exposing how attribute lookup works.

        Returns:
            Any
        """
        self.total += x
        return self

    def value(self) -> Any:
        """
        Implement a class with methods that act on the instance they are called on, functions that call methods explicitly through the class to expose what `self` really is and a class that tracks how many instances exist using a class attribute, exposing how attribute lookup works.

        Returns:
            Any
        """
        return self.total


def add_via_class(acc: Any, x: int) -> Any:
    """
    Add `x` to the Accumulator `acc` by calling the method
    THROUGH THE CLASS, not through the instance: use
    Accumulator.add(acc, x). Return the value returned by that
    call.
    """
    return Accumulator.add(acc, x)


def bound_method_target(method: Any) -> Any:
    """
    `method` is a bound method (for example acc.add). Return the
    instance it is bound to, using the method's __self__
    attribute.
    """
    return method.__self__


def chain_adds(acc: Any, numbers: list) -> Any:
    """
    Add every number in `numbers` to `acc` using method calls
    that return `self`, building one chained expression per
    number (do not store intermediate results). Return `acc`.
    An empty list changes nothing.
    """
    for number in numbers:
        acc = acc.add(number)

    return acc


class Tracker:
    """
    Counts how many Tracker instances have been created.

    Define a CLASS attribute `count`, initialized to 0.

    __init__(self, label):
        Store `label` as an instance attribute, and increase the
        class attribute Tracker.count by 1 (assign through the
        class, not through self).
    """
    count  = 0

    def __init__(self, label: Any) -> None:
        self.label = label
        Tracker.count = Tracker.count + 1


def where_is_attribute(obj: Any, attr: str) -> str:
    """
    Report where the attribute with the string label `attr` would
    be found for `obj`. Return exactly one of:
      "instance"  if it is in obj's own attributes (obj.__dict__)
      "class"     if it is not in obj's own attributes but is
                  found through the class (hasattr is True)
      "missing"   if the attribute does not exist at all
    """
    if attr in obj.__dict__:
        return 'instance'
    elif hasattr(obj, attr):
        return 'class'
    else:
        return "missing"


def shadow_count(tracker: Any, value: int) -> None:
    """
    Make the given Tracker instance report `value` for `.count`
    WITHOUT changing the shared class attribute Tracker.count:
    assign the attribute through the instance. Return nothing.
    """
    tracker.count = value
