# Bước 2: Hàm và comprehension

Thời gian gợi ý: 3 buổi. Mỗi buổi đọc vài mục rồi làm bài tương ứng:

- **Buổi 1:** mục 1, bài 1 và 2
- **Buổi 2:** mục 2 và 3, bài 3 và 4
- **Buổi 3:** mục 4 đến 6, bài 5 và 6

## 1. Comprehension: thay cho Stream API

### 1.1. List comprehension

Bắt đầu từ vòng lặp bạn đã biết:

```python
names = ["an", "binh", "chi"]

result = []
for name in names:
    result.append(name.upper())
```

Mẫu "tạo list rỗng, lặp, append" này viết gọn được thành một dòng:

```python
[name.upper() for name in names]  # ["AN", "BINH", "CHI"]
```

Đọc theo thứ tự: **`for name in names`** trước, rồi mới tới **`name.upper()`** ở đầu. Java: `names.stream().map(String::toUpperCase).toList()`.

### 1.2. Lọc bằng `if`

```python
[name for name in names if len(name) > 2]  # ["binh", "chi"]
[name.upper() for name in names if len(name) > 2]  # ["BINH", "CHI"]
```

Công thức: `[giá_trị for phần_tử in danh_sách if điều_kiện]`. Ba phần đó lần lượt là `map`, nguồn, và `filter` của Stream.

Bẫy: `if` ở **cuối** để lọc bớt phần tử. `if ... else ...` ở **đầu** là toán tử ba ngôi, không lọc gì:

```python
[1 if len(name) > 2 else 0 for name in names]  # [0, 1, 1]
```

### 1.3. Dict và set comprehension

Đổi ngoặc vuông thành ngoặc nhọn. Có `key: value` thì ra dict, không có thì ra set:

```python
{name: len(name) for name in names}  # {"an": 2, "binh": 4, "chi": 3}
{len(word) for word in ["a", "b", "cc"]}  # {1, 2}
```

Tách tuple ngay trong comprehension, giống trong vòng `for`:

```python
pairs = [("doc-1", 0.9), ("doc-2", 0.4)]
[doc_id for doc_id, score in pairs if score > 0.5]  # ["doc-1"]
{k: v for k, v in {"a": 1, "b": None}.items() if v is not None}  # {"a": 1}
```

### 1.4. Dùng với `sum`, `any`, `all`

Truyền thẳng vào hàm thì bỏ được ngoặc vuông. Khi đó nó là generator, tính từng phần tử một, học kỹ ở Bước 5:

```python
sum(score for _, score in [("a", 1), ("b", 2)])  # 3
any(name.startswith("b") for name in names)  # True
all(len(name) > 2 for name in names)  # False
```

`any` là `anyMatch`, `all` là `allMatch`. Tên `_` nghĩa là "có giá trị ở đây nhưng tôi không dùng".

Khi nào **không** dùng comprehension? Khi thân vòng lặp có nhiều bước, hoặc chỉ để in và ghi log. Lúc đó `for` thường dễ đọc hơn.

## 2. Tham số của hàm

### 2.1. Giá trị mặc định và gọi theo tên

```python
def search(query: str, limit: int = 3, lang: str = "vi") -> str:
    return f"{query}/{limit}/{lang}"


search("a")  # "a/3/vi"
search("a", 5)  # "a/5/vi"
search("a", lang="en")  # "a/3/en"
```

Python **không có overload**: hai hàm trùng tên thì hàm sau đè hàm trước. Tham số mặc định thay cho overload, còn gọi theo tên (`lang="en"`) thay cho builder.

### 2.2. Dấu `*`: bắt buộc gọi theo tên

```python
def top(items: list[str], *, limit: int = 2) -> list[str]:
    return items[:limit]


top(["a", "b", "c"], limit=1)  # ["a"]
```

Mọi tham số sau `*` phải ghi tên khi gọi. `top(items, 1)` ném `TypeError`.

**Vì sao cần nó?** Không có `*`, người gọi được phép bỏ tên, và sinh ra ba vấn đề.

**Lý do 1: lời gọi khó hiểu.** Thử đoán `True` và `False` ở đây là gì:

```python
def send(text: str, urgent: bool = False, silent: bool = False) -> str:
    return f"{text} urgent={urgent} silent={silent}"


send("hi", True, False)  # "hi urgent=True silent=False"
```

Phải mở khai báo hàm mới biết. Có `*` thì người gọi buộc phải viết `send("hi", urgent=True)`, đọc là hiểu ngay.

**Lý do 2: truyền nhầm thứ tự mà không ai báo.** Hai tham số cùng kiểu `bool`, nên viết nhầm `send("hi", False, True)` vẫn chạy, và `mypy` cũng không phát hiện được vì kiểu vẫn đúng. Khi phải ghi tên thì thứ tự không còn quan trọng.

**Lý do 3: sửa hàm về sau an toàn hơn.** Giả sử có người chèn thêm `retry` vào giữa:

```python
def send(text: str, retry: bool = False, urgent: bool = False, silent: bool = False) -> str:
    return f"{text} retry={retry} urgent={urgent}"


send("hi", True)  # "hi retry=True urgent=False"
```

Lời gọi cũ `send("hi", True)` vốn nghĩa là "gấp", giờ âm thầm thành "thử lại". Nếu ngay từ đầu có `*`, lời gọi cũ đã là `urgent=True` và vẫn đúng.

**So với Java:** Java không gọi theo tên được, nên khi có nhiều tham số người ta dùng builder: `Message.builder().urgent(true).build()`. Dấu `*` cho lợi ích tương tự mà không cần viết thêm class.

**Khi nào dùng?** Tham số chính, nhìn là hiểu, thì đặt trước `*`. Tham số tùy chọn, cờ `bool`, hoặc nhiều tham số cùng kiểu thì đặt sau. V2 làm đúng như vậy, ví dụ trong `api/files/service.py` (đã lược kiểu cho gọn):

`attach_vector_store(file_id, user_id, vector_store_id, *, publisher=None)`

## 3. Bẫy: giá trị mặc định là list hoặc dict

Giá trị mặc định chỉ được tạo **một lần**, lúc Python đọc dòng `def`, rồi dùng chung cho mọi lần gọi:

```python
def add_wrong(item: str, items: list[str] = []) -> list[str]:
    items.append(item)
    return items


add_wrong("a")  # ["a"]
add_wrong("b")  # ["a", "b"]
```

`ruff` bắt được lỗi này với mã `B006`. Lần gọi thứ hai vẫn còn `"a"` của lần đầu. Trong chatbot, lỗi kiểu này có thể làm dữ liệu của khách này lẫn sang khách khác.

Cách đúng: mặc định là `None`, rồi tạo list mới bên trong hàm:

```python
def add_right(item: str, items: list[str] | None = None) -> list[str]:
    if items is None:
        items = []
    items.append(item)
    return items


add_right("a")  # ["a"]
add_right("b")  # ["b"]
```

`list[str] | None` nghĩa là "list hoặc None", gần với `@Nullable List<String>`. Số, chuỗi, `None` và tuple làm mặc định thì an toàn, vì chúng bất biến.

## 4. `*args` và `**kwargs`

### 4.1. Khi khai báo hàm: gom lại

```python
def show(*args: int, **kwargs: str) -> tuple[tuple[int, ...], dict[str, str]]:
    return args, kwargs


show(1, 2, lang="vi")  # ((1, 2), {"lang": "vi"})
```

- `*args` gom các tham số không tên vào một **tuple**, như `int... args` của Java.
- `**kwargs` gom các tham số có tên vào một **dict**. Java không có thứ tương đương.

Tên `args` và `kwargs` chỉ là quy ước. Dấu `*` và `**` mới có ý nghĩa.

### 4.2. Khi gọi hàm: bung ra

```python
options = {"limit": 5, "lang": "en"}
search("a", **options)  # "a/5/en"
```

`**options` tương đương viết `limit=5, lang="en"`. Tương tự, `*items` bung list thành từng tham số.

Hai dấu này cũng dùng để gộp. Trùng key thì cái sau thắng:

```python
{**{"a": 1, "b": 2}, "b": 3}  # {"a": 1, "b": 3}
[*["a"], "b"]  # ["a", "b"]
```

Mẹo đọc V1: gặp `**kwargs` nghĩa là hàm nhận thêm tham số rồi thường chuyển tiếp cho hàm khác. Muốn biết có những gì, phải tìm nơi gọi.

## 5. `lambda` và `sorted`

`lambda` là hàm một dòng, không tên. `lambda x: x[1]` chính là `x -> x[1]` của Java.

```python
pairs = [("doc-1", 0.4), ("doc-2", 0.9)]
sorted(pairs, key=lambda pair: pair[1], reverse=True)  # [("doc-2", 0.9), ("doc-1", 0.4)]
max(pairs, key=lambda pair: pair[1])  # ("doc-2", 0.9)
```

- `key` là hàm lấy ra giá trị dùng để so sánh, như `Comparator.comparing(...)`.
- `reverse=True` là giảm dần.
- `sorted(items)` trả list **mới**. `items.sort()` sửa tại chỗ và trả `None`, nên `x = items.sort()` là lỗi hay gặp.

V1 hay viết `list(map(lambda doc: doc.page_content, result))`. Nó giống hệt `[doc.page_content for doc in result]`, chỉ khó đọc hơn.

## 6. Hàm là giá trị

Hàm gán được vào biến, truyền được làm tham số, và trả về được từ hàm khác:

```python
def make_prefixer(prefix: str):
    def add(text: str) -> str:
        return f"{prefix}-{text}"

    return add


vs = make_prefixer("vs")
vs("1")  # "vs-1"
```

`add` vẫn nhớ `prefix` dù `make_prefixer` đã chạy xong. Đó gọi là **closure**, giống lambda của Java giữ biến bên ngoài.

Phân biệt: `add` là bản thân hàm, `add("1")` là gọi hàm. Quên cặp ngoặc thì không có lỗi, bạn chỉ nhận về một object hàm.

Phần này chỉ cần hiểu ý, chưa có bài tập. Bước 5 dùng nó để giải thích decorator.

## 7. Đọc code thật

**V2, `chatbot-v2/src/app/rag/segments.py`.** Bỏ qua `async`, `await` và phần Mongo. Tìm dòng `score_map = ...` và dòng `return sorted(...)`, rồi trả lời:

1. `score_map` là list, dict hay set? Key và value là gì?
2. Dòng `return sorted(...)` sắp xếp theo cái gì, tăng hay giảm dần?
3. Đoạn `if id_ in fetched` để làm gì?

**V1, `ai-chatbot/app/src/chains.py`.** Tìm `known_api_ids =` và `_result for _result in result if _result`:

4. `known_api_ids` có kiểu gì, và khi `api_calling` là `None` thì bằng gì?
5. Đoạn `if _result` loại bỏ những giá trị nào?

## 8. Bài tập

Bài 0 trong `exercises.py` đã giải sẵn để làm mẫu. Từ bài 1 trở đi, cứ viết bằng vòng `for` trước nếu thấy quen hơn, test xanh rồi đổi sang comprehension.

Chạy từng bài: `pytest step02_functions -k clean_tags`.
