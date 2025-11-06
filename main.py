import argparse
from RedBlackTree import RBT


def make_larger_tree():
    rbt = RBT()
    rbt.insert(8)
    rbt.insert(5)
    rbt.insert(15)
    rbt.insert(12)
    rbt.insert(19)
    rbt.insert(9)
    rbt.insert(13)
    rbt.insert(23)
    return rbt


def demo_rotations():
    """Demonstrate tree rotations (ignoring color fixes for clarity)"""
    print("\n" + "=" * 60)
    print("DEMONSTRATION: TREE ROTATIONS")
    print("=" * 60)
    rbt = RBT()
    rbt.insert(5)
    rbt.insert(2)
    rbt.insert(10)
    rbt.insert(8)
    rbt.insert(12)
    rbt.insert(6)
    rbt.insert(9)
    print("\n-- Original tree --")
    rbt.print_tree()
    print("\n\n-- After left rotation on node 5 --")
    five = rbt.search(5)
    rbt.left_rotate(five)
    rbt.print_tree()
    print("\n\n-- After right rotation on node 10 (back to original) --")
    ten = rbt.search(10)
    rbt.right_rotate(ten)
    rbt.print_tree()


def demo_insertion_cases():
    """Demonstrate the three insertion fixup cases"""
    print("\n" + "=" * 60)
    print("DEMONSTRASI: KASUS PENYISIPAN RED-BLACK TREE")
    print("=" * 60)
    rbt = RBT()
    print("\n\n-- Kasus 0: Sisipkan node pertama (menjadi root hitam) --")
    print("Menyisipkan: 15")
    rbt.insert(15, verbose=True)

    print("\n\n-- Sisipkan 5 (node merah, tidak ada pelanggaran) --")
    print("Menyisipkan: 5")
    rbt.insert(5, verbose=True)

    print("\n\n-- Sisipkan 1 (memicu Kasus 3: rotasi + pewarnaan ulang) --")
    print("Menyisipkan: 1")
    rbt.insert(1, verbose=True)

    print("\n\n-- Membangun pohon yang lebih besar --")
    rbt = make_larger_tree()
    print("Pohon dengan node: 8, 5, 15, 12, 19, 9, 13, 23")
    rbt.print_tree()

    print("\n\n-- Sisipkan 10 (memicu Kasus 1, lalu Kasus 2, lalu Kasus 3) --")
    print("Menyisipkan: 10")
    rbt.insert(10, verbose=True)


def interactive_demo():
    """Interactive demo for experimenting with insertions"""
    print("\n" + "=" * 60)
    print("INTERACTIVE MODE")
    print("=" * 60)
    print("Enter numbers to insert (one per line)")
    print("Commands: 'print' to show tree, 'quit' to exit")
    print("=" * 60 + "\n")
    rbt = RBT()
    while True:
        try:
            user_input = input("Insert value (or command): ").strip()
            if user_input.lower() == "quit":
                break
            elif user_input.lower() == "print":
                rbt.print_tree()
            else:
                key = int(user_input)
                print(f"\nInserting {key} with verbose output:")
                rbt.insert(key, verbose=True)
                print("\nCurrent tree:")
                rbt.print_tree()
                print()
        except ValueError:
            print("Invalid input. Enter a number, 'print', or 'quit'")
        except KeyboardInterrupt:
            print("\nExiting...")
            break


def main():
    parser = argparse.ArgumentParser(
        description="Red-Black Tree Educational Demonstrations"
    )
    _ = parser.add_argument(
        "-i", "--interactive", action="store_true", help="Run in interactive mode only"
    )
    args = parser.parse_args()

    if args.interactive:  # pyright: ignore[reportAny]
        interactive_demo()
    else:
        # Demo 1: Rotations
        demo_rotations()

        # Demo 2: Insertion cases
        demo_insertion_cases()


if __name__ == "__main__":
    main()
