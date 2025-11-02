"""This module contains the Tree custom class which contains the
standard variables and methods associated with a decision tree abstract data
type"""
from __future__ import annotations
from typing import Any, Optional


class Tree:
    """A recursive tree data structure.

    Note the relationship between this class and RecursiveList; the only major
    difference is that _rest has been replaced by _subtrees to handle multiple
    recursive sub-parts.

    Representation Invariants:
        - self._root is not None or self._subtrees == []
        - all(not subtree.is_empty() for subtree in self._subtrees)
    """
    # Private Instance Attributes:
    #   - _root:
    #       The item stored at this tree's root, or None if the tree is empty.
    #   - _subtrees:
    #       The list of subtrees of this tree. This attribute is empty when
    #       self._root is None (representing an empty tree). However, this attribute
    #       may be empty when self._root is not None, which represents a tree consisting
    #       of just one item.
    _root: Optional[Any]
    _subtrees: list[Tree]

    def __init__(self, root: Optional[Any], subtrees: list[Tree]) -> None:
        """Initialize a new Tree with the given root value and subtrees.

        If root is None, the tree is empty.

        Preconditions:
            - root is not none or subtrees == []
        """
        self._root = root
        self._subtrees = subtrees

    def is_empty(self) -> bool:
        """Return whether this tree is empty.

        >>> t1 = Tree(None, [])
        >>> t1.is_empty()
        True
        >>> t2 = Tree(8, [])
        >>> t2.is_empty()
        False
        """
        return self._root is None

    def __len__(self) -> int:
        """Return the number of items contained in this tree.

        >>> t1 = Tree(None, [])
        >>> len(t1)
        0
        >>> t2 = Tree(1, [Tree(17, []), Tree(8, [])])
        >>> len(t2)
        3
        """
        if self.is_empty():
            return 0
        else:
            size = 1  # count the root
            for subtree in self._subtrees:
                size += subtree.__len__()  # could also write len(subtree)
            return size

    def __contains__(self, item: Any) -> bool:
        """Return whether the given is in this tree.

        >>> t = Tree(6, [Tree(9, []), Tree(77, [])])
        >>> t.__contains__(77)
        True
        >>> t.__contains__(6)
        True
        >>> t.__contains__(4)
        False
        """
        if self.is_empty():
            return False
        elif self._root == item:
            return True
        else:
            for subtree in self._subtrees:
                if subtree.__contains__(item):
                    return True
            return False

    def __str__(self) -> str:
        """Return a string representation of this tree.

        For each node, its item is printed before any of its
        descendants' items. The output is nicely indented.

        You may find this method helpful for debugging.
        """
        return self._str_indented(0).rstrip()

    def _str_indented(self, depth: int) -> str:
        """Return an indented string representation of this tree.

        The indentation level is specified by the <depth> parameter.
        """
        if self.is_empty():
            return ''
        else:
            str_so_far = '  ' * depth + f'{self._root}\n'
            for subtree in self._subtrees:
                # Note that the 'depth' argument to the recursive call is
                # modified.
                str_so_far += subtree._str_indented(depth + 1)
            return str_so_far

    def insert_path(self, player: list) -> None:  # change this
        """Insert the given items into this tree.

        The inserted items form a chain of descendant.
        Preconditions:
            - not self.is_empty()
        """
        if player:
            inserted = False
            for subtree in self._subtrees:

                if subtree._root == player[0]:
                    subtree.insert_path(player[1:])
                    inserted = True
                    break
            if not inserted:
                new_subtree = Tree(player[0], [])
                self._subtrees.append(new_subtree)

                if len(player) > 1:
                    new_subtree.insert_path(player[1:])

    def traverse_path(self, answers: list) -> list:
        """
        Traverse the decision tree based on the given answers.
        """
        subtree = self
        for answer in answers:
            found = False
            for stats in subtree._subtrees:
                if stats._root == answer:
                    subtree = stats
                    found = True
                    break
            if not found:
                return ['No such players exist']
        players = [player._root for player in subtree._subtrees]

        return players if players else ['No players found']


if __name__ == '__main__':
    import python_ta
    import doctest

    doctest.testmod(verbose=True)
    python_ta.check_all(config={
        # the names (strs) of imported modules
        'allowed-io': [''],  # the names (strs) of functions that call print/open/input
        'max-line-length': 120,
    })
