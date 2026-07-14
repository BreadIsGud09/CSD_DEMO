"""
demo_run.py
File chạy thử và nghiệm thu toàn bộ các cấu trúc dữ liệu trong thư viện.
Chạy trực tiếp bằng: python demo_run.py  (từ thư mục gốc DataStructures_Lib)
"""

from stacks_queues.array_stack import ArrayStack
from stacks_queues.array_queue import ArrayQueue
from linked_lists.SinglyLinkedList import SinglyLinkedList
from linked_lists.doubly_linked_list import _DoublyLinkedBase
from trees.binary_search_tree import BinarySearchTree
from trees.avl_tree import AVLTree
from hash_tables.hash_map import HashMap
from exceptions import Empty


def demo_stack() -> None:
    print("\n=== 1. ArrayStack (LIFO) ===")
    s: ArrayStack[int] = ArrayStack()
    for x in [1, 2, 3]:
        s.push(x)
    print("Sau khi push 1, 2, 3 -> top:", s.top())
    print("Pop:", s.pop(), "| Còn lại:", len(s), "phần tử")
    try:
        ArrayStack[object]().pop()
    except Empty as e:
        print("Bắt lỗi Empty khi pop stack rỗng:", e)


def demo_queue() -> None:
    print("\n=== 2. ArrayQueue (FIFO, mảng vòng) ===")
    q: ArrayQueue[int] = ArrayQueue()
    for x in [10, 20, 30]:
        q.enqueue(x)
    print("Sau khi enqueue 10, 20, 30 -> first:", q.first())
    print("Dequeue:", q.dequeue(), "| Còn lại:", len(q), "phần tử")


def demo_singly_linked_list() -> None:
    print("\n=== 3. SinglyLinkedList ===")
    sll: SinglyLinkedList[int] = SinglyLinkedList()
    for x in [3, 2, 1]:
        sll.add_first(x)
    print("Kích thước sau khi add_first 3, 2, 1:", len(sll))
    print("remove_first ->", sll.remove_first())


def demo_doubly_linked_base() -> None:
    print("\n=== 4. _DoublyLinkedBase (lớp cơ sở, dùng sentinel) ===")
    dll: _DoublyLinkedBase[str] = _DoublyLinkedBase()
    node = dll._insert_between("A", dll._header, dll._trailer)
    print("Kích thước sau khi chèn 1 phần tử:", len(dll))
    print("Xóa node vừa chèn ->", dll._delete_node(node))


def demo_bst() -> None:
    print("\n=== 5. BinarySearchTree ===")
    bst = BinarySearchTree()
    for key in [5, 3, 8, 1, 4]:
        bst.insert(key)
    print("Duyệt trung tự (inorder):", bst.inorder_traversal(bst.root))
    print("Tìm kiếm key=4:", bst.search(4), "| key=99:", bst.search(99))


def demo_avl() -> None:
    print("\n=== 6. AVLTree (tự cân bằng) ===")
    avl = AVLTree()
    root = None
    for key in [10, 20, 30, 40, 50]:  # dãy tăng dần -> ép cây phải tự xoay
        root = avl.insert(root, key)
    
    if root is not None:
        print("Chèn 10,20,30,40,50 (tăng dần) -> chiều cao gốc sau khi cân bằng:", avl.get_height(root))
        print("Khóa tại gốc sau khi xoay:", root.key)


def demo_hashmap() -> None:
    print("\n=== 7. HashMap (chaining) ===")
    hm: HashMap[str, str] = HashMap()
    hm["mssv"] = "20120001"
    hm["ten"] = "Nguyen Van A"
    print("hm['mssv'] =", hm["mssv"])
    hm["mssv"] = "20120099"  # cập nhật giá trị
    print("Sau khi cập nhật, hm['mssv'] =", hm["mssv"])
    try:
        hm["khong_ton_tai"]
    except KeyError as e:
        print("Bắt lỗi KeyError:", e)


if __name__ == "__main__":
    demo_stack()
    demo_queue()
    demo_singly_linked_list()
    demo_doubly_linked_base()
    demo_bst()
    demo_avl()
    demo_hashmap()
    print("\nTất cả cấu trúc dữ liệu đã chạy thử thành công.")
