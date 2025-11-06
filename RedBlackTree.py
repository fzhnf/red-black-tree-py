# source: https://github.com/msambol/dsa/blob/master/trees/red_black_tree.py

BLACK = True
RED = False


class Node:
    def __init__(self, key: int, p: Node, color: bool, left: Node, right: Node):
        self.key: int = key
        self.p: Node = p
        self.color: bool = color
        self.left: Node = left
        self.right: Node = right

    def print_color(self):
        if self.color == BLACK:
            return "(b)"
        return "(r)"


class RBT:
    def __init__(self):
        # Create NIL sentinel - it's a special Node that references itself
        # We use object.__new__ to create the instance without calling __init__
        self.NIL: Node = self._create_leaf()
        self.root: Node = self.NIL

    def _create_leaf(self) -> Node:
        nil: Node = object.__new__(Node)
        nil.key = -1  # arbitrary value
        nil.color = BLACK
        nil.p = nil
        nil.left = nil
        nil.right = nil
        return nil

    def create_node(self, key: int) -> Node:
        """Helper to create a new node with proper NIL references."""
        return Node(key=key, p=self.NIL, color=RED, left=self.NIL, right=self.NIL)

    # O(1)
    def left_rotate(self, x: Node):
        y = x.right
        x.right = y.left

        if y.left != self.NIL:
            y.left.p = x

        y.p = x.p

        if x.p == self.NIL:
            self.root = y
        elif x == x.p.left:
            x.p.left = y
        else:
            x.p.right = y

        y.left = x
        x.p = y

    # O(1)
    def right_rotate(self, x: Node):
        y = x.left
        x.left = y.right

        if y.right != self.NIL:
            y.right.p = x

        y.p = x.p

        if x.p == self.NIL:
            self.root = y
        elif x == x.p.right:
            x.p.right = y
        else:
            x.p.left = y

        y.right = x
        x.p = y
        # O(logn) total

    # O(logn) total
    def insert(self, key: int, verbose: bool = False):
        z = self.create_node(key)

        y = self.NIL
        x = self.root

        while x != self.NIL:
            y = x
            if z.key < x.key:
                x = x.left
            else:
                x = x.right

        z.p = y
        if y == self.NIL:
            self.root = z
        elif z.key < y.key:
            y.left = z
        else:
            y.right = z

        self.insert_fixup(z, verbose)

    # O(logn)
    def insert_fixup(self, z: Node, verbose: bool = False):
        went_through_loop = False
        while z.p != self.NIL and z.p.color == RED:
            went_through_loop = True
            if z.p == z.p.p.left:
                y = z.p.p.right
                if y.color == RED:
                    if verbose:
                        print(f"\n-- Kasus 1: Paman (node {y.key}) berwarna MERAH --")
                        print("Aksi: Warnai ulang parent, paman, dan grandparent")
                    z.p.color = BLACK
                    y.color = BLACK
                    z.p.p.color = RED
                    z = z.p.p
                    if verbose:
                        self.print_tree()
                else:
                    if z == z.p.right:
                        if verbose:
                            print(
                                f"\n-- Kasus 2: Node {z.key} adalah anak KANAN (konversi ke Kasus 3) --"
                            )
                            print("Aksi: Rotasi kiri pada parent")
                        z = z.p
                        self.left_rotate(z)
                        if verbose:
                            self.print_tree()
                    if verbose:
                        print(
                            "\n-- Kasus 3: Node adalah anak KIRI, lakukan rotasi kanan --"
                        )
                        print(
                            "Aksi: Warnai ulang parent dan grandparent, lalu rotasi kanan pada grandparent"
                        )
                    z.p.color = BLACK
                    z.p.p.color = RED
                    self.right_rotate(z.p.p)
                    if verbose:
                        self.print_tree()
            else:
                y = z.p.p.left
                if y.color == RED:
                    if verbose:
                        print(
                            f"\n-- Kasus 1 (cermin): Paman (node {y.key}) berwarna MERAH --"
                        )
                        print("Aksi: Warnai ulang parent, paman, dan grandparent")
                    z.p.color = BLACK
                    y.color = BLACK
                    z.p.p.color = RED
                    z = z.p.p
                    if verbose:
                        self.print_tree()
                else:
                    if z == z.p.left:
                        if verbose:
                            print(
                                f"\n-- Kasus 2 (cermin): Node {z.key} adalah anak KIRI (konversi ke Kasus 3) --"
                            )
                            print("Aksi: Rotasi kanan pada parent")
                        z = z.p
                        self.right_rotate(z)
                        if verbose:
                            self.print_tree()
                    if verbose:
                        print(
                            "\n-- Kasus 3 (cermin): Node adalah anak KANAN, lakukan rotasi kiri --"
                        )
                        print(
                            "Aksi: Warnai ulang parent dan grandparent, lalu rotasi kiri pada grandparent"
                        )
                    z.p.color = BLACK
                    z.p.p.color = RED
                    self.left_rotate(z.p.p)
                    if verbose:
                        self.print_tree()
            if z == self.root:
                break

        if verbose and went_through_loop and self.root.color == RED:
            print(f"\n-- Langkah akhir: Warnai root {self.root.key} menjadi HITAM --")
        self.root.color = BLACK

    # O(h) = O(logn) for RB trees
    def search(self, k: int):
        x = self.root
        while x != self.NIL and k != x.key:
            if k < x.key:
                x = x.left
            else:
                x = x.right
        return x

    # simple level-order tree traversal
    def print_tree(self) -> None:
        """ASCII tree diagram that also shows NIL leaves."""
        if self.root == self.NIL:
            print("<empty>")
            return

        _RED = "\033[91m"
        _BLACK = "\033[90m"
        _RESET = "\033[0m"

        def _build(node: Node, prefix: str, is_tail: bool, sb: list[str]) -> None:
            # current node
            if node is self.NIL:  # sentinel leaf
                sb.append(prefix)
                sb.append("└── " if is_tail else "┌── ")
                sb.append(_BLACK)  # NIL is always black
                sb.append("NIL")
                sb.append(_RESET)
                sb.append("\n")
                return  # Don't recurse on NIL nodes

            # right child
            if node.right != self.NIL:
                _build(node.right, prefix + ("│   " if is_tail else "    "), False, sb)
            else:
                _build(self.NIL, prefix + ("│   " if is_tail else "    "), False, sb)

            # current node (non-NIL)
            colour = _RED if node.color == RED else _BLACK
            sb.append(prefix)
            sb.append("└── " if is_tail else "┌── ")
            sb.append(colour)
            sb.append(str(node.key))
            sb.append(_RESET)
            sb.append("\n")

            # left child
            if node.left != self.NIL:
                _build(node.left, prefix + ("    " if is_tail else "│   "), True, sb)
            else:
                _build(self.NIL, prefix + ("    " if is_tail else "│   "), True, sb)

        out: list[str] = []
        _build(self.root, "", True, out)
        print("".join(out), end="")
