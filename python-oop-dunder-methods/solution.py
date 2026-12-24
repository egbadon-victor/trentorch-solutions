from typing import Any


class Vec:
    """
    A fixed sequence of numbers.

    __init__(self, *components):
        Store the components in an attribute `data`, as a list.

    __repr__(self):
        Return a string of the form "Vec(1, 2, 3)" showing the
        components separated by ", ". An empty Vec is "Vec()".

    __eq__(self, other):
        If `other` is not a Vec, return NotImplemented. Otherwise
        return True if both have the same components in the same
        order, False otherwise.

    __len__(self):
        Return the number of components.

    __getitem__(self, index):
        If `index` is an int, return that component (negative
        indices allowed, out-of-range raises IndexError as a list
        does). If `index` is a slice, return a NEW Vec holding
        the selected components.
    """

    def __init__(self, *components: Any) -> None:
        self.data = list(components)

    def __repr__(self) -> str:
        return f"Vec({', '.join(map(str, self.data))})"

    def __eq__(self, other: list[int]) -> bool:
        if not isinstance(other, Vec):
            return NotImplemented
        return self.data == other.data

    def __len__(self) -> int:
        return len(self.data)

    def __getitem__(self, index: Any) -> "Vec":
        if type(index) is int:
            return self.data[index]
        return Vec(*self.data[index])
