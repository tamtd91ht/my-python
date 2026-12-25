# Bước 1: Cú pháp và kiểu dữ liệu

Thời gian gợi ý: 1 đến 2 buổi. Đọc mục nào thì chạy phần tương ứng trong `examples.py`.

## 1. Khác Java ngay từ dòng đầu

Cùng một hàm, viết bằng Java:

```java
public class IdUtils {
    private static final String DEFAULT_PREFIX = "user";

    public static String newId(String prefix, int number) {
        if (prefix.isEmpty()) {
            prefix = DEFAULT_PREFIX;
        }
        return prefix + "-" + number;
    }
}
```

Và bằng Python, đây là toàn bộ nội dung file `id_utils.py`:

```python
_DEFAULT_PREFIX = "user"


def new_id(prefix: str, number: int) -> str:
    if not prefix:
        prefix = _DEFAULT_PREFIX
    return f"{prefix}-{number}"
```

### 1.1. Khối lệnh dùng thụt lề

Java dùng `{` để mở khối và `}` để đóng khối. Python thay bằng:

- **Mở khối:** dấu `:` ở cuối dòng (`if ...:`, `for ...:`, `def ...:`, `class ...:`)
- **Trong khối:** các dòng thụt vào thêm 4 dấu cách
- **Đóng khối:** dòng đầu tiên lùi ra. Không có ký hiệu đóng nào khác

Mỗi cấp lồng nhau thụt thêm 4 dấu cách:

```python
def check(score: int) -> str:
    if score > 5:
        print("in if")
        print("still in if")
    print("after if")
    return "done"
```

- `check(9)` in cả ba dòng.
- `check(1)` chỉ in `after if`, vì dòng đó đã lùi ra ngang với `if`, tức nằm ngoài `if`.

**Thụt lề quyết định logic.** Hai hàm sau chỉ khác nhau vị trí dòng `return`:

```python
def total_right(numbers: list[int]) -> int:
    total = 0
    for n in numbers:
        total = total + n
    return total  # outside the loop


def total_wrong(numbers: list[int]) -> int:
    total = 0
    for n in numbers:
        total = total + n
        return total  # inside the loop: stops at the first number
```

`total_right([1, 2, 3])` trả `6`. `total_wrong([1, 2, 3])` trả `1`, vì hàm thoát ngay ở vòng lặp đầu tiên. Python **không báo lỗi**, vì cả hai đều đúng cú pháp. Trong Java, IDE căn lề sai cũng không đổi kết quả; trong Python thì có.

**Khi nào Python báo lỗi?** Khi thụt lề không tạo thành khối hợp lệ. Lỗi hiện trước khi dòng nào trong file được chạy:

- Sau dấu `:` mà dòng kế không thụt vào: `IndentationError: expected an indented block`
- Tự nhiên thụt vào dù không có dấu `:` ở trên: `IndentationError: unexpected indent`
- Lùi ra một mức không khớp cấp nào: `IndentationError: unindent does not match any outer indentation level`
- Trộn tab với dấu cách: thường là `TabError`. Hãy để editor đổi tab thành 4 dấu cách

**Khối rỗng** phải có `pass`, nghĩa là "không làm gì", tương đương `{}`:

```python
def todo() -> None:
    pass
```

**Ngoại lệ: bên trong ngoặc.** Khi `(`, `[` hoặc `{` chưa đóng, xuống dòng và thụt lề thế nào cũng được, không tạo khối mới. Vì vậy code thật hay có dạng:

```python
prefixes = (
    "user-",
    "file-",
)
```

**Mẹo đọc code thật:** muốn biết một dòng thuộc khối nào, nhìn ngược lên tới dòng gần nhất thụt **ít hơn** nó. Dòng đó chính là chủ của khối.

### 1.2. Hàm không cần class

Mỗi file `.py` là một **module**. Hàm, hằng số và class nằm thẳng trong file. Những gì Java gom vào class `IdUtils` toàn hàm `static` thì Python để ngay trong `id_utils.py`, nơi khác gọi bằng:

```python
from id_utils import new_id

new_id("vs", 1)  # "vs-1", không có từ khóa new
```

Khi đọc hai repo, đừng tìm class trước: nhiều file như `rag/fusion.py` chỉ có hàm. Class chỉ dùng khi cần giữ trạng thái hoặc mô tả dữ liệu.

### 1.3. Khai báo biến và type hint

Khai báo biến không cần ghi kiểu, cũng không có `final`: `count = 0`. Type hint là phần ghi thêm:

- `prefix: str` là tham số kiểu `str`
- `-> str` là kiểu trả về; `-> None` giống `void`
- `counts: dict[str, int] = {}` giống `Map<String, Integer>`

Python **không kiểm tra** type hint lúc chạy. `new_id(123, 1)` vẫn chạy và trả `"123-1"`, trong khi Java không compile được. Muốn bắt lỗi này thì chạy `mypy`; xem nó như bước compile phải tự gọi.

Ngoại lệ sẽ gặp ở Bước 8: Pydantic đọc type hint để kiểm tra dữ liệu lúc chạy.

### 1.4. Quy ước đặt tên

- Hàm, biến, tên file: `snake_case` (`new_id`), thay cho `camelCase`
- Class: `PascalCase` (`RetrievalResult`), giống Java
- Hằng số: `UPPER_CASE`. Đây chỉ là lời hứa "đừng gán lại", Python không cấm
- Bắt đầu bằng `_`: "chỉ dùng nội bộ" (`_normalize`), gần với `private`. Nơi khác vẫn gọi được, nhưng không nên

Mẹo khi đọc code thật: xem các hàm không có `_` trước vì đó là phần cho bên ngoài dùng, rồi mới đọc các hàm có `_`.

## 2. Bốn cấu trúc dữ liệu dùng hằng ngày

Cả bốn đều có sẵn cú pháp riêng, không cần import hay `new`.

### 2.1. `list`: như `ArrayList`

```python
items = ["a", "b"]
items.append("c")  # Java: items.add("c")
items[0]  # "a"
len(items)  # 3
"b" in items  # True
```

`len(x)` dùng chung cho list, dict, set, tuple và chuỗi, thay cho `.size()` và `.length()`. Tương tự, `in` thay cho `.contains()`.

### 2.2. `dict`: như `LinkedHashMap`

```python
scores = {"doc-1": 0.9, "doc-2": 0.4}
scores["doc-3"] = 0.7  # Java: scores.put("doc-3", 0.7)
scores["doc-1"]  # 0.9
scores.get("missing")  # None
scores.get("missing", 0.0)  # 0.0
"doc-1" in scores  # True
```

`dict` giữ thứ tự thêm vào. `in` kiểm tra **key**, không kiểm tra value.

Bẫy: `scores["missing"]` ném `KeyError`, còn `map.get("missing")` của Java trả `null`. Khi đọc code, `d["x"]` ngầm nói "key này chắc chắn có", còn `d.get("x")` nói "có thể thiếu".

`dict` xuất hiện khắp hai repo vì JSON đọc vào chính là dict và list lồng nhau.

### 2.3. `set`: như `HashSet`

```python
dense = {"doc-1", "doc-2"}
sparse = {"doc-2", "doc-3"}
dense | sparse == {"doc-1", "doc-2", "doc-3"}  # True
dense & sparse  # {"doc-2"}
dense - sparse  # {"doc-1"}
```

`|` là hợp, `&` là giao, `-` là hiệu. `rag/fusion.py` dùng `|` để gộp id từ hai nguồn tìm kiếm.

Bẫy: set rỗng là `set()`, vì `{}` là dict rỗng. Set cũng không giữ thứ tự.

### 2.4. `tuple`: nhóm giá trị cố định

```python
message = ("u1", "hello")
message[0]  # "u1"
user, text = message  # unpack into two variables
text  # "hello"
```

Tuple không thêm, bớt hay gán lại phần tử được. Hai chỗ dùng chính:

- Hằng số dạng danh sách, như `_KNOWN_PREFIXES`
- Trả về nhiều giá trị: `return payload, collection`, chỗ mà Java phải tạo thêm một record

Type hint `tuple[str, str]` là đúng hai chuỗi, còn `tuple[str, ...]` là bao nhiêu chuỗi cũng được.

Bẫy: tuple một phần tử cần dấu phẩy, `("a",)`. Viết `("a")` thì chỉ là chuỗi `"a"`.

## 3. Slicing

`s[start:end]` lấy từ `start` đến **trước** `end`, giống `substring(start, end)`, nhưng dùng được cho cả chuỗi, list và tuple.

```python
items = ["a", "b", "c", "d"]
items[1:3]  # ["b", "c"]
items[:2]  # ["a", "b"]
items[2:]  # ["c", "d"]
items[-1]  # "d"
items[-2:]  # ["c", "d"]
```

- Bỏ trống `start` là từ đầu, bỏ trống `end` là đến hết.
- Số âm đếm từ cuối: `-1` là phần tử cuối, thay cho `items.get(items.size() - 1)`.
- Kết quả là bản sao mới, khác `subList()` của Java vốn là view lên list gốc.

Slice vượt giới hạn không lỗi, nhưng lấy một phần tử thì có:

```python
items[:100]  # ["a", "b", "c", "d"]
items[100:]  # []
```

`items[100]` ném `IndexError`. Vì vậy slice sai chỉ số thường im lặng trả thiếu dữ liệu.

Bẫy: `-0` chính là `0`, nên `items[-0:]` trả **toàn bộ** list, không phải list rỗng. Lỗi này lộ ra khi chỉ số là biến: `items[-n:]` với `n = 0`.

## 4. So sánh: ngược với Java

```python
a = [1, 2]
b = [1, 2]
a == b  # True
a is b  # False
```

- `==` so sánh **giá trị**, như `a.equals(b)`. Dùng được cho chuỗi, list, dict lồng nhau, và không sợ `NullPointerException` khi `a` là `None`.
- `is` so sánh **có phải cùng một object**, như `==` của Java.

Quy tắc thực tế: luôn dùng `==`, trừ khi so với `None` thì viết `x is None` hoặc `x is not None`. `None` tương đương `null`, và cả chương trình chỉ có một object `None`.

Bẫy: `is` với chuỗi hoặc số nhỏ đôi khi vẫn ra `True` do Python dùng lại object, giống string pool của Java. Đừng dựa vào điều đó.

Toán tử logic viết bằng chữ: `and`, `or`, `not` thay cho `&&`, `||`, `!`.

## 5. Truthiness

Trong Java, `if` chỉ nhận `boolean`. Trong Python, `if` nhận mọi giá trị. Những giá trị sau được coi là `False`:

- `None` và `False`
- Số `0` và `0.0`
- Mọi thứ rỗng: `""`, `[]`, `{}`, `set()`, `()`

Hầu hết giá trị khác là `True`, kể cả chuỗi `"false"` và `" "` (có dấu cách).

### 5.1. `if not x`

```python
if not results:
    return {}
```

Tương đương `if (results == null || results.isEmpty())`. Đây là mẫu gặp nhiều nhất khi đọc hai repo.

### 5.2. `or` để lấy giá trị mặc định

`a or b` trả về chính `a` nếu `a` truthy, ngược lại trả `b`. Kết quả là **giá trị**, không phải boolean:

```python
"An" or "guest"  # "An"
"" or "guest"  # "guest"
None or [] or ["x"]  # ["x"]
```

Dòng `dense_meta.get(id_) or sparse_meta.get(id_) or ({}, "")` trong `rag/fusion.py` nghĩa là: tìm ở dense, không có thì tìm ở sparse, vẫn không có thì dùng giá trị mặc định.

### 5.3. Bẫy với số 0

```python
score = 0.0
score or 1.0  # 1.0
1.0 if score is None else score  # 0.0
```

Dòng thứ hai làm mất điểm `0` hợp lệ. Khi `0`, `""` hoặc list rỗng là giá trị có nghĩa, phải so thẳng với `None` như dòng thứ ba.

Dòng thứ ba cũng là toán tử ba ngôi của Python: `giá_trị_nếu_đúng if điều_kiện else giá_trị_nếu_sai`, tức điều kiện nằm **giữa**, khác `điều_kiện ? a : b`.

## 6. Chuỗi và vòng lặp

### 6.1. Chuỗi

`"abc"` và `'abc'` như nhau, Python không có kiểu `char`. Chuỗi bất biến giống Java, nên các hàm đều trả về chuỗi mới.

```python
prefix = "vs"
f"{prefix}-{1 + 1}"  # "vs-2"
"  Hi  ".strip()  # "Hi"
"a b  c".split()  # ["a", "b", "c"]
"-".join(["a", "b"])  # "a-b"
"user-1".startswith("user-")  # True
```

- Chữ `f` trước dấu nháy cho phép nhúng biểu thức trong `{}`. Quên `f` thì in ra nguyên văn `{prefix}`.
- `split()` không tham số tách theo mọi khoảng trắng và bỏ phần rỗng.
- `join` gọi trên **dấu nối**, giống `String.join("-", list)`.
- `"""..."""` là chuỗi nhiều dòng. Đặt ngay đầu hàm thì gọi là docstring, tương đương Javadoc.

### 6.2. Vòng lặp

Python chỉ có for-each, không có `for (int i = 0; i < n; i++)`.

```python
for item in items:
    print(item)

for i, item in enumerate(items):  # index and value
    print(i, item)

for doc_id, score in scores.items():  # Java: map.entrySet()
    print(doc_id, score)

for i in range(3):  # 0, 1, 2
    print(i)
```

- Duyệt thẳng `for x in scores:` chỉ cho ra **key**.
- `for user, text in messages:` tách từng tuple thành hai biến ngay trong vòng lặp.
- `break` và `continue` giống Java.

Bẫy: biến tạo trong `if` hoặc `for` vẫn dùng được sau khối đó, vì phạm vi của biến là cả hàm, không phải khối `{}` như Java.

## 7. Đọc code thật

Mở `chatbot-v2/src/app/core/utils.py`, chỉ đọc `_KNOWN_PREFIXES` và `with_prefix`. Tự trả lời:

1. `id_value[len(prefix):]` làm gì?
2. Vì sao dùng `tuple` mà không dùng `list`?
3. Nếu không prefix nào khớp thì hàm trả về gì?

Sau đó mở `chatbot-v2/src/app/rag/fusion.py`, tìm dòng `if not results:` và dòng có hai chữ `or`. Các phần còn lại của file chưa cần hiểu; Bước 2 sẽ học comprehension.

## 8. Bài tập

Làm lần lượt các hàm trong `exercises.py`, rồi chạy `pytest step01_basics`.
Muốn chạy riêng một bài: `pytest step01_basics -k count_words`.
