---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán – Giải bài toán 98 và Đề bài toán 100"
slug: "nhieu-cach-giai-cho-mot-bai-toan-98-100"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Anh Vũ, Như Hoàng, Trần Văn Hạnh"
issue: 578
month: 8
year: 2025
magazine_pages: "42–45"
pages: "42–45"
lang: vi
permalink: /thtt/578/nhieu-cach-giai-cho-mot-bai-toan-98-100/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/photos/sec-nhieucachgiai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải Bài toán 98

**Bài toán 98.** Cho tam giác $$ABC$$ với $$BC = a, CA = b, AB = c$$, thỏa mãn

$$
\frac{\cos B}{c} = \frac{\cos C}{b} = \frac{\sin A}{a}.
$$

Tính số đo của góc $$A$$.

**Lời giải.** *(Nguyễn Anh Vũ, GV THPT chuyên Chu Văn An, Bình Định)*

Từ giả thiết $$\frac{\cos B}{c} = \frac{\cos C}{b} = \frac{\sin A}{a} > 0$$, ta suy ra $$\cos B > 0, \cos C > 0$$, nên $$B, C$$ là các góc nhọn.

### Cách 1 (Định lý côsin và định lý sin)

Từ $$\frac{\cos B}{c} = \frac{\cos C}{b}$$, áp dụng định lý côsin:

$$
\frac{c^2 + a^2 - b^2}{2c^2 a} = \frac{a^2 + b^2 - c^2}{2b^2 a} \Leftrightarrow (b^2 - c^2)(a^2 - b^2 - c^2) = 0 \Leftrightarrow \left[\begin{array}{l} b = c \\ a^2 = b^2 + c^2. \end{array}\right.
$$

- **TH1:** $$b = c$$. Theo định lý sin, $$\frac{\cos B}{c} = \frac{\cos B}{2R\sin B}$$ và $$\frac{\sin A}{a} = \frac{1}{2R}$$, suy ra $$\cos B = \sin B = \sin C$$. Vì $$B, C$$ nhọn nên $$\widehat{B} + \widehat{C} = 90^\circ \Rightarrow \widehat{A} = 90^\circ$$.
- **TH2:** $$a^2 = b^2 + c^2$$, suy ra $$\triangle ABC$$ vuông tại $$A$$. Kiểm tra lại: $$\frac{\cos B}{c} = \frac{c^2 + a^2 - b^2}{2ac^2} = \frac{1}{a} = \frac{\sin A}{a}$$ (thỏa mãn).

Vậy $$\widehat{A} = 90^\circ$$.

### Cách 2 (Trực tiếp từ định lý sin)

Theo định lý sin $$\frac{\sin A}{a} = \frac{\sin B}{b} = \frac{\sin C}{c}$$, kết hợp giả thiết $$\frac{\cos B}{c} = \frac{\cos C}{b} = \frac{\sin A}{a}$$ thu được ngay:

$$
\begin{cases}
\cos B = \sin C \\
\cos C = \sin B
\end{cases}
\Leftrightarrow \widehat{B} + \widehat{C} = 90^\circ \Rightarrow \widehat{A} = 90^\circ.
$$

### Cách 3 (Biến đổi theo bán kính ngoại tiếp $$R$$)

Do $$\frac{\sin A}{a} = \frac{1}{2R}$$, hệ điều kiện trở thành:

$$
\begin{cases}
c^2 + a^2 - b^2 = \dfrac{c^2 a}{R} \\
a^2 + b^2 - c^2 = \dfrac{b^2 a}{R}
\end{cases}
\Leftrightarrow
\begin{cases}
2a^2 = \dfrac{a}{R}(b^2 + c^2) & (1) \\
2(b^2 - c^2) = \dfrac{a}{R}(b^2 - c^2). & (2)
\end{cases}
$$

Từ $$(2)$$ suy ra $$b = c$$ hoặc $$\frac{a}{R} = 2$$:
- Nếu $$b = c$$: $$(1) \Rightarrow b^2 = aR$$, nên $$\cos A = \frac{2b^2 - a^2}{2b^2} = 1 - \frac{a}{2R} = 1 - \sin A \Leftrightarrow \cos A = 0 \Leftrightarrow \widehat{A} = 90^\circ$$.
- Nếu $$\frac{a}{R} = 2$$: $$(1) \Rightarrow a^2 = b^2 + c^2 \Rightarrow \widehat{A} = 90^\circ$$.

### Cách 4 (Tính chất dãy tỉ số bằng nhau)

- Nếu $$b = c$$: $$\frac{\cos B}{c} = \frac{a}{2c^2} = \frac{\sin A}{a} \Rightarrow \sin A = \frac{a^2}{2c^2}$$. Dùng $$1 - \cos^2 A = \sin^2 A$$ rút gọn được $$a^2 = 2c^2 = b^2 + c^2 \Rightarrow \widehat{A} = 90^\circ$$.
- Nếu $$b \neq c$$: áp dụng tính chất dãy tỉ số bằng nhau:

$$
\frac{\cos B}{c} = \frac{c^2 + a^2 - b^2}{2c^2 a} = \frac{a^2 + b^2 - c^2}{2b^2 a} = \frac{2c^2 - 2b^2}{2ac^2 - 2ab^2} = \frac{1}{a},
$$

suy ra $$\frac{\sin A}{a} = \frac{1}{a} \Leftrightarrow \sin A = 1 \Leftrightarrow \widehat{A} = 90^\circ$$.

### Cách 5 (Tính $$\cos(B + C)$$)

Từ giả thiết có $$\cos B = \frac{c}{a}\sin A$$, $$\cos C = \frac{b}{a}\sin A$$; từ định lý sin có $$\sin B = \frac{b}{a}\sin A$$, $$\sin C = \frac{c}{a}\sin A$$. Do đó:

$$
\cos(B + C) = \cos B \cos C - \sin B \sin C = \frac{bc}{a^2}\sin^2 A - \frac{bc}{a^2}\sin^2 A = 0 \Leftrightarrow \widehat{B} + \widehat{C} = 90^\circ \Rightarrow \widehat{A} = 90^\circ.
$$

### Cách 6 (Đặt ẩn phụ tỉ số $$t$$)

Đặt $$\frac{\cos B}{c} = \frac{\cos C}{b} = \frac{\sin A}{a} = t > 0$$. Ta có:

$$
t^2(b^2 + c^2) = \cos^2 B + \cos^2 C = 2 - (\sin^2 B + \sin^2 C) = 2 - \frac{1}{4R^2}(b^2 + c^2).
$$

Suy ra $$\left(t^2 + \frac{1}{4R^2}\right)(b^2 + c^2) = 2 \Leftrightarrow \frac{2\sin^2 A}{a^2}(b^2 + c^2) = 2 \Leftrightarrow \sin^2 A = \frac{a^2}{b^2 + c^2} = \frac{\sin^2 A}{\cos^2 B + \cos^2 C}$$. Do $$\sin A > 0$$ nên $$\cos^2 B + \cos^2 C = 1 \Leftrightarrow \cos B = \sin C \Leftrightarrow \widehat{A} = 90^\circ$$.

### Cách 7 (Tổng công thức biến đổi tổng thành tích)

Từ định lý sin và tính chất dãy tỉ số bằng nhau:

$$
\frac{1}{2R} = \frac{\sin A}{a} = \frac{\cos B + \cos C + \sin A}{b + c + a} = \frac{\cos B + \cos C + \sin A}{2R(\sin B + \sin C + \sin A)} \Leftrightarrow \sin B + \sin C = \cos B + \cos C.
$$

Biến đổi tổng thành tích và giản ước $$2\cos\frac{B - C}{2} > 0$$ thu được $$\tan\frac{B + C}{2} = 1 \Leftrightarrow \widehat{B} + \widehat{C} = 90^\circ \Leftrightarrow \widehat{A} = 90^\circ$$. *(Tương tự có thể dùng tỉ số $$\frac{\cos B + \cos C}{b + c} = \frac{1}{2R}$$ suy ra $$\tan\frac{A}{2} = 1$$.)*

### Cách 8 (Phương trình $$\sin 2B = \sin 2C$$)

Từ $$\frac{\cos B}{c} = \frac{\cos C}{b}$$ kết hợp định lý sin ta có $$\cos B \sin B = \cos C \sin C \Leftrightarrow \sin 2B = \sin 2C$$, suy ra $$\widehat{B} = \widehat{C}$$ hoặc $$\widehat{B} + \widehat{C} = 90^\circ$$.
- Nếu $$\widehat{B} = \widehat{C}$$ thì $$b = c$$ và $$\sin A = \frac{a^2}{2b^2}$$, giải như Cách 4 được $$\widehat{A} = 90^\circ$$.
- Nếu $$\widehat{B} + \widehat{C} = 90^\circ$$ thì $$\widehat{A} = 90^\circ$$ (kiểm tra lại thỏa mãn).

---

### Khai thác và mở rộng

Từ hệ thức $$\sin A = \frac{a^2}{b^2 + c^2}$$, đặt $$x = \frac{b^2}{a^2}, y = \frac{c^2}{a^2}$$, ta biến đổi $$\cos^2 A = 1 - \sin^2 A$$ thành:

$$
\left[\begin{array}{l} x + y = 1 \\ \dfrac{x + y - 1}{x + y + 1} = \dfrac{4xy}{(x + y)^2}. \end{array}\right.
$$

Từ đó đặt bài toán cực trị: *Cho $$\triangle ABC$$ thỏa mãn $$\sin A = \frac{a^2}{b^2 + c^2}$$, đặt $$x = \frac{b^2}{a^2}, y = \frac{c^2}{a^2}$$. Tìm GTNN của*

$$
P = (x + y)^3 - 2x^2 - 2y^2 - 2x - 2y - 8xy - \frac{2}{x + y + 1}.
$$

- Khi $$x + y = 1$$: $$P = -4 - 4xy \ge -4 - (x + y)^2 = -5$$.
- Khi $$\frac{x + y - 1}{x + y + 1} = \frac{4xy}{(x + y)^2}$$: thay $$4xy = (x + y)^2 - 2(x + y) + 2 - \frac{2}{x + y + 1}$$ vào $$P$$, rút gọn được $$P = t^3 - 3t^2 - 2$$ với $$t = x + y > 0$$. Khảo sát hàm $$f(t) = t^3 - 3t^2 - 2$$ trên $$(0; +\infty)$$ có $$f(t) \ge f(2) = -6$$.

Vậy $$\min P = -6$$, đạt được khi $$x + y = 2 \Leftrightarrow b^2 + c^2 = 2a^2 \Leftrightarrow \sin A = \frac{1}{2}$$ ($$\widehat{A} = 30^\circ$$ hoặc $$\widehat{A} = 150^\circ$$).

*Nhận xét (Như Hoàng, Hà Nội):* Ghi nhận lời giải tốt của các bạn Nguyễn Hùng Cường (Bình Định), Lương Sĩ An, Nguyễn Chí Đại (TP. Hồ Chí Minh), Huỳnh Phúc Vĩnh Nguyên (Đồng Tháp), Vũ Đức Duy (PwC Việt Nam).

---

## Đề Bài toán 100

**Bài toán 100.** *(Đề thi tuyển sinh lớp 10 THPT chuyên Lê Khiết, năm học 2025 – 2026)*

Giải phương trình

$$
\sqrt{x^2 + 2x + 6} = 2x^2 + 4x - 3.
$$

*(Trần Văn Hạnh, GV Đại học Phạm Văn Đồng, Quảng Ngãi)*
