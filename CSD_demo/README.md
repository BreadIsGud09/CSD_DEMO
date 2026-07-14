# Cấu Trúc Dữ Liệu & Giải Thuật Python (Demo Thư Viện)

Gói mã nguồn này tổng hợp toàn bộ các thuật toán cốt lõi theo tiêu chuẩn giáo trình *Data Structures and Algorithms in Python*. Mã nguồn được phân chia gọn gàng thành các mô-đun (class) và thư mục riêng biệt.

## Kiến trúc thư mục
1. **`exceptions.py`**: Lớp xử lý ngoại lệ chung (VD: khi thao tác pop() trên Stack rỗng).
2. **`stacks_queues/`**:
   - `array_stack.py`: Ngăn xếp (LIFO).
   - `array_queue.py`: Hàng đợi sử dụng mảng vòng để chèn/xóa đạt $O(1)$ (FIFO).
3. **`linked_lists/`**:
   - `singly_linked_list.py`: Danh sách liên kết đơn.
   - `doubly_linked_list.py`: Danh sách liên kết đôi (Lớp cơ sở kèm Sentinel nodes).
4. **`trees/`**:
   - `binary_search_tree.py`: Cây nhị phân tìm kiếm tiêu chuẩn kèm duyệt In-order.
   - `avl_tree.py`: Cây AVL tự cân bằng sử dụng các phép xoay (Left Rotate, Right Rotate).
5. **`hash_tables/`**:
   - `hash_map.py`: Bảng băm cơ bản với kỹ thuật băm mở (Chaining) xử lý va chạm.
6. **`demo_run.py`**: File chạy thử và nghiệm thu các cấu trúc.

## Cách sử dụng

Mở Terminal / Command Prompt tại thư mục giải nén và chạy file demo:

```bash
python CSD_demo/demo_run.py
```

Kiểm tra toàn bộ type annotations bằng Pyright:

```bash
npx pyright --project pyrightconfig.json
```
