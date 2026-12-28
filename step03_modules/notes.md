# Bước 3: Module, exception, file

Thời gian gợi ý: 3 buổi. Mỗi buổi đọc vài mục rồi làm bài tương ứng:

- **Buổi 1:** mục 1 và 2, bài 1 và 2
- **Buổi 2:** mục 3 và 4, bài 3 và 4
- **Buổi 3:** mục 5 và 6, bài 5 và 6

Chạy ví dụ: `python -m step03_modules.examples`.

## 1. Module và import

### 1.1. Mỗi file `.py` là một module

Java bắt buộc mọi thứ nằm trong class. Python thì hàm, hằng số, class nằm thẳng trong file, và file đó gọi là **module**. File `text_tools.py` trong thư mục này:

```python
MAX_LENGTH = 20


def clean(text: str) -> str:
    return text.strip().lower()[:MAX_LENGTH]
```

### 1.2. Cách dùng từ file khác

**Cách 1: lấy đúng tên cần dùng** (hay gặp nhất)

```python
from step03_modules.text_tools import clean

clean("  VIP ")  # "vip"
```

**Cách 2: import cả module, rồi gọi qua tên module**

```python
from step03_modules import text_tools

text_tools.clean("  VIP ")  # "vip"
text_tools.MAX_LENGTH  # 20
```

**Cách 3: đặt tên khác**, khi tên dài hoặc bị trùng

```python
from step03_modules.text_tools import clean as clean_text

clean_text("  VIP ")  # "vip"
```

Đường dẫn import là đường dẫn thư mục, thay `/` bằng `.` và bỏ đuôi `.py`:

| File | Import |
|---|---|
| `step03_modules/text_tools.py` | `from step03_modules.text_tools import clean` |
| `src/app/core/utils.py` (V2, tính từ `src`) | `from app.core.utils import new_id` |

**Khác Java:**
- Hàm được import thẳng, không cần class bao ngoài. Gần với `import static`.
- Hai file cùng thư mục **vẫn phải import**. Java thì cùng package là thấy nhau.
- Không có `public` hay `private`. Tên bắt đầu bằng `_` nghĩa là "nội bộ, đừng import", nhưng chỉ là quy ước.

### 1.3. Import là chạy file

Lần đầu import, Python **chạy toàn bộ file** từ trên xuống, rồi nhớ lại. Các lần import sau không chạy nữa.

Vì vậy, `print(...)` hay code kết nối database đặt ngoài hàm sẽ chạy ngay khi có ai đó import file. Hãy đặt chúng trong hàm.

### 1.4. `if __name__ == "__main__":`

```python
if __name__ == "__main__":
    print(clean("  HELLO  "))
```

`__name__` là biến Python tự đặt cho mỗi file:

- Chạy trực tiếp file: `__name__` là `"__main__"`, nên khối này chạy
- File bị import: `__name__` là tên module, nên khối này bị bỏ qua

Nó đóng vai trò `public static void main`. Thử: `python -m step03_modules.text_tools`.

### 1.5. `__init__.py`

File này đánh dấu thư mục là **package**, và chạy khi package được import. Nó thường để trống. Trong `chatbot-v2` bạn sẽ thấy nó ở hầu hết thư mục.

Thư mục bài học này không có file đó mà vẫn import được, vì Python 3 cho phép. Dự án thật thì nên có, để các công cụ nhận diện đúng.

### 1.6. Bẫy khi import

- **Đặt tên file trùng thư viện:** tạo file `json.py` thì `import json` có thể lấy nhầm file của bạn.
- **Import vòng:** `a.py` import `b.py`, `b.py` lại import `a.py`, dễ gây `ImportError: cannot import name ...`. Java không gặp lỗi này. Cách sửa thường là tách phần dùng chung sang file thứ ba.

## 2. Bắt exception

### 2.1. `try` / `except`

```python
try:
    number = int("abc")
except ValueError:
    number = 0
# number = 0
```

`except` là `catch`. Muốn lấy object lỗi thì thêm `as`:

```python
try:
    int("abc")
except ValueError as exc:
    print(exc)  # invalid literal for int() with base 10: 'abc'
```

`exc` là tên biến, như `e` trong `catch (ValueError e)`. In nó ra là được thông báo lỗi.

### 2.2. Nhiều loại lỗi

```python
def ratio(data: dict[str, int], key: str) -> float:
    try:
        return 100 / data[key]
    except KeyError:
        return -1.0
    except (ZeroDivisionError, TypeError):  # Java: catch (A | B e)
        return 0.0


ratio({"a": 4}, "a")  # 25.0
ratio({"a": 4}, "b")  # -1.0
ratio({"a": 0}, "a")  # 0.0
```

Python thử từng `except` **từ trên xuống** và chỉ chạy cái khớp đầu tiên. Vì vậy loại cụ thể đặt trước, `Exception` đặt cuối.

### 2.3. `else` và `finally`

```python
def parse(text: str) -> None:
    try:
        number = int(text)
    except ValueError:
        print("lỗi")
    else:
        print("không lỗi:", number)
    finally:
        print("luôn chạy")


parse("12")  # không lỗi: 12, rồi luôn chạy
parse("abc")  # lỗi, rồi luôn chạy
```

`finally` giống Java. `else` thì Java không có: nó chạy khi `try` **không** có lỗi.

### 2.4. Các lỗi hay gặp

| Lỗi | Khi nào | Java gần giống |
|---|---|---|
| `ValueError` | `int("abc")` | `NumberFormatException`, `IllegalArgumentException` |
| `KeyError` | `d["x"]` mà không có key | Java trả `null` |
| `IndexError` | `items[10]` khi list ngắn hơn | `IndexOutOfBoundsException` |
| `TypeError` | `"a" + 1`, gọi hàm thiếu tham số | thường là lỗi biên dịch |
| `AttributeError` | `None.strip()` | `NullPointerException` |
| `FileNotFoundError` | mở file không tồn tại | `FileNotFoundException` |

**Không có checked exception.** Không có `throws`, và không ai nhắc bạn phải bắt lỗi. Muốn biết hàm ném lỗi gì thì đọc docstring hoặc code.

### 2.5. Bẫy: bắt quá rộng

```python
try:
    number = int(txet)  # gõ nhầm tên biến text
except Exception:
    number = 0  # NameError bị nuốt mất, không ai biết
```

Hãy bắt đúng loại lỗi bạn dự đoán, và để càng ít dòng trong `try` càng tốt. `except:` không ghi loại nào còn tệ hơn, vì nó bắt cả `Ctrl+C`.

`except Exception` chỉ hợp lý ở lớp ngoài cùng, và phải ghi log.

## 3. Ném exception

### 3.1. `raise`

`raise` là `throw`, và không có `new`:

```python
def check_age(age: int) -> int:
    if age < 0:
        raise ValueError(f"age must not be negative: {age}")
    return age


check_age(5)  # 5
check_age(-1)  # ValueError: age must not be negative: -1
```

`raise` dừng hàm ngay như `return`, nên không cần `else` phía sau.

### 3.2. Tự tạo loại exception

```python
class ConfigError(Exception):
    """The configuration is missing, unreadable or incomplete."""
```

Chỉ vậy là đủ. `class ConfigError(Exception)` nghĩa là `class ConfigError extends Exception`. Thân class chỉ có docstring; nếu không viết docstring thì ghi `pass`. Class sẽ học kỹ ở Bước 4.

Cách dùng y như exception có sẵn:

```python
from step03_modules.errors import ConfigError

try:
    raise ConfigError("Missing key: port")
except ConfigError as exc:
    print(exc)  # Missing key: port
```

### 3.3. `raise ... from exc`: giữ lại lỗi gốc

Khi đổi lỗi kỹ thuật thành lỗi dễ hiểu hơn, đừng làm mất nguyên nhân:

```python
try:
    int("abc")
except ValueError as exc:
    raise ConfigError("port must be a number") from exc
```

Tương đương `throw new ConfigError("...", e)` bên Java. Lỗi gốc nằm ở `__cause__`, giống `getCause()`, và được in ra cùng traceback.

Muốn ghi log rồi ném lại đúng lỗi đó thì viết `raise` một mình trong `except`.

## 4. Đọc file

### 4.1. `Path`: đường dẫn file

```python
from pathlib import Path

path = Path("data") / "names.txt"  # dấu / dùng để nối đường dẫn
path.name  # "names.txt"
path.suffix  # ".txt"
path.exists()  # False nếu chưa có file
```

Giống `java.nio.file.Path`, với `/` thay cho `resolve(...)`.

### 4.2. `with`: tự đóng file

```python
with path.open(encoding="utf-8") as file:
    text = file.read()
# ra khỏi khối with là file đã đóng, kể cả khi có lỗi
```

Đây là try-with-resources:

```java
try (var file = Files.newBufferedReader(path)) { ... }
```

`as file` đặt tên cho file đang mở. Biến `text` tạo bên trong vẫn dùng được sau khối `with`.

### 4.3. Các cách đọc

Giả sử file có nội dung `"an\nbinh\n"`:

```python
with path.open(encoding="utf-8") as file:
    for line in file:  # đọc từng dòng, hợp với file lớn
        print(line.strip())  # an, rồi binh
```

| Cách viết | Kết quả |
|---|---|
| `file.read()` | `"an\nbinh\n"`, cả file là một chuỗi |
| `file.readline()` | `"an\n"`, một dòng |
| `for line in file` | `"an\n"`, rồi `"binh\n"` |
| `path.read_text(encoding="utf-8")` | như `read()`, không cần `with` |

**Bẫy 1:** mỗi `line` vẫn còn `\n` ở cuối. Dòng trống là `"\n"`, không phải `""`, nên `if line` không loại được nó. Hãy `strip()` trước, như bài `clean_tags` ở Bước 2.

**Bẫy 2:** luôn ghi `encoding="utf-8"`. Nếu bỏ, Python 3.12 trên Windows dùng bảng mã của máy, nên tiếng Việt dễ bị lỗi, trong khi chạy trên Linux lại bình thường.

## 5. Ghi file

```python
with path.open("w", encoding="utf-8") as file:
    file.write("an\n")
    file.write("binh\n")
```

| Chế độ | Ý nghĩa |
|---|---|
| `"r"` | đọc, là mặc định |
| `"w"` | ghi, **xóa hết nội dung cũ** ngay khi mở |
| `"a"` | ghi nối vào cuối |

- `write` **không** tự xuống dòng, bạn phải tự thêm `"\n"`.
- `write` chỉ nhận chuỗi. Có số thì đổi trước: `file.write(f"{number}\n")`.
- Mở file một lần rồi lặp **bên trong** `with`. Nếu mở `"w"` trong vòng lặp thì mỗi vòng lại xóa nội dung cũ.

## 6. JSON

Có sẵn trong Python, không cần Jackson:

```python
import json

json.loads('{"name": "An", "age": 20}')  # {"name": "An", "age": 20}, là dict
json.dumps({"name": "An", "city": None})  # '{"name": "An", "city": null}', là chuỗi
```

Nhớ chữ `s` là *string*: `loads` đọc **từ chuỗi**, `dumps` ghi **ra chuỗi**. Bản không có `s` làm việc với file đang mở: `json.load(file)` và `json.dump(data, file)`.

| JSON | Python |
|---|---|
| object | `dict` |
| array | `list` |
| `null` | `None` |
| `true`, `false` | `True`, `False` |

Tiếng Việt mặc định bị đổi thành mã `\u...`. Thêm `ensure_ascii=False` để giữ nguyên:

```python
json.dumps({"city": "Huế"})  # '{"city": "Hu\\u1ebf"}'
json.dumps({"city": "Huế"}, ensure_ascii=False)  # '{"city": "Huế"}'
```

Chuỗi sai cú pháp thì `json.loads` ném `json.JSONDecodeError`. Đây là một loại `ValueError`, nên `except ValueError` cũng bắt được.

## 7. Đọc code thật

**V2, `chatbot-v2/src/app/api/errors.py`.** Chỉ đọc hai class đầu file, `AppError` và `AssistantNotFoundError`:

1. `AssistantNotFoundError` kế thừa class nào? `status_code` của nó bằng bao nhiêu?
2. Trong `AppError`, dòng có `message or ...` để làm gì? (Bước 1, mục 5.2)

**V2, `chatbot-v2/src/app/graph/tools/api_calling.py`.** Tìm ba dòng `except` liền nhau, bắt đầu bằng `except httpx.HTTPStatusError as e`:

3. Vì sao `except Exception` phải đứng cuối?
4. Cả ba nhánh đều trả về kết quả rỗng chứ không `raise`. Theo bạn, vì sao một tool của chatbot lại làm vậy?

**V2, `chatbot-v2/src/app/api/files/schemas.py`.** Tìm `with suppress(`:

5. `suppress(A, B)` nghĩa là bỏ qua lỗi A và B. Bạn viết lại đoạn đó bằng `try` / `except` thế nào?

## 8. Bài tập

Bài 0 trong `exercises.py` đã giải sẵn để làm mẫu. Bài 1, 3 và 6 cần thêm dòng `import` ở đầu file.

Chạy từng bài: `pytest step03_modules -k clean_all`.
