import math
from collections.abc import Callable
from typing import Any


class Vector:
    """
    A one-dimensional sequence of numbers that can be a view onto
    shared data.

    __init__(self, buffer, indices=None):
        Store `buffer` (a list; do NOT copy it) in self.buffer.
        Store `indices` (a range of buffer positions) in
        self.indices; if None, use range(len(buffer)).

    __len__(self):
        Number of positions exposed.

    __getitem__(self, key):
        int   -> the element at that position of the view
                 (negative allowed; out of range raises
                 IndexError).
        slice -> a NEW Vector that is a VIEW of the same buffer
                 (indices = self.indices[key]).

    __setitem__(self, key, value):
        int   -> write `value` into the buffer at that position.
        slice -> `value` is either a single number, written to
                 EVERY selected position, or a sequence (anything
                 with a length) whose elements are written to the
                 selected positions in order. Take a snapshot
                 list of a sequence value BEFORE writing, so
                 overlapping source and target cannot corrupt
                 each other. The lengths must match for a
                 sequence value.
        Writes go into the buffer and are visible through every
        view of it.

    to_list(self):
        A NEW list of the exposed values.

    copy(self):
        A NEW Vector that owns a NEW buffer holding the exposed
        values (independent of this one).

    map(self, func):
        A NEW Vector (new buffer) holding func(x) for every
        exposed x.

    __add__(self, other):
        `other` is either a number (add it to every element) or a
        sequence with a length, such as another Vector or a list
        (add element-wise; equal lengths). Return a NEW Vector
        with a NEW buffer. Decide scalar vs sequence with
        hasattr(other, "__len__"), not isinstance.

    __radd__(self, other):
        Return self + other, so sum([...vectors...]) works.

    normalize_(self, eps=1e-5):
        Layer-normalize the exposed values IN PLACE: with
        mean = sum/n and variance = sum((x - mean)**2)/n, write
        (x - mean) / sqrt(variance + eps) back into the buffer
        at the exposed positions. Positions outside the view are
        untouched. Return self. An empty view does nothing.

    __repr__(self):
        "Vector(" + repr(self.to_list()) + ")",
        for example "Vector([1, 2, 3])".
    """

    def __init__(self, buffer: Any, indices: None=None) -> None:
        self.buffer = buffer
        if indices is None:
            indices = range(len(buffer))
        self.indices = indices

    def __len__(self) -> int:
        return len(self.indices)

    def __getitem__(self, key: Any) -> "Vector":
        if isinstance(key, int):
            return self.buffer[self.indices[key]]
        return Vector(self.buffer, self.indices[key])

    def __setitem__(self, key: Any, value: Any) -> None:
        if isinstance(key, int):
            self.buffer[self.indices[key]] = value
        elif isinstance(key, slice):
            target_indices = self.indices[key]

            if hasattr(value, "__len__"):
                # Snapshot first so overlapping writes like v[1:] = v[:-1] stay safe
                snapshot = list(value)
                if len(snapshot) != len(target_indices):
                    raise ValueError(
                        f"Length mismatch: got {len(snapshot)} values for {len(target_indices)} positions"
                    )
                for idx, item in zip(target_indices, snapshot):
                    self.buffer[idx] = item
            else:
                for idx in target_indices:
                    self.buffer[idx] = value
        else:
            raise TypeError(f"Indices must be int or slice, not {type(key).__name__}")

    def to_list(self) -> list[Any]:
        """
        Implement a `Vector` class that combines views and copies, special methods, duck-typed arithmetic with broadcasting and an in-place normalization, behaving in miniature like an array library.

        Returns:
            list[Any]
        """
        return [self.buffer[i] for i in self.indices]

    def copy(self) -> "Vector":
        """
        Implement a `Vector` class that combines views and copies, special methods, duck-typed arithmetic with broadcasting and an in-place normalization, behaving in miniature like an array library.

        Returns:
            "Vector"
        """
        return Vector(self.to_list())

    def map(self, func: Callable[..., Any]) -> "Vector":
        """
        Implement a `Vector` class that combines views and copies, special methods, duck-typed arithmetic with broadcasting and an in-place normalization, behaving in miniature like an array library.

        Returns:
            "Vector"
        """
        buffer = []

        for i in self.indices:
            buffer.append(func(self.buffer[i]))
        return Vector(buffer)

    def __add__(self, other: Any) -> "Vector":
        values = self.to_list()
        if not hasattr(other, "__len__"):
            return Vector([x + other for x in values])
        if len(other) != len(values):
            raise ValueError("Length Mismatch")
        return Vector([val + o for val, o in zip(values, other)])
                        

    def __radd__(self, other: Any) -> Any:
        return self + other

    def normalize_(self, eps: float=1e-5) -> Any:
        """
        Implement a `Vector` class that combines views and copies, special methods, duck-typed arithmetic with broadcasting and an in-place normalization, behaving in miniature like an array library.

        Returns:
            Any
        """
        n = len(self.indices)
        if n == 0:
            return self
        values = self.to_list()
        mean = sum(values) / n
        variance = sum((x - mean) ** 2 for x in values) / n
        denom = math.sqrt(variance + eps)
        for i in self.indices:
            self.buffer[i] = (self.buffer[i] - mean) / denom
        return self
             

    def __repr__(self) -> str:
        return f"Vector({repr(self.to_list())})"
