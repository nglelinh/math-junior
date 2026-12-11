---
layout: thtt_article
title: "Thiết lập bất đẳng thức mới từ bất đẳng thức gốc"
slug: "02-thiet-lap-bat-dang-thuc-moi-tu-bat-dang-thuc-goc"
section: "Dành cho Trung học cơ sở"
author: "Đặng Phúc Thanh (GV THPT BC Phan Bội Châu, Plei Ku, Gia Lai)"
issue: 327
month: "09"
year: 2004
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/327/02-thiet-lap-bat-dang-thuc-moi-tu-bat-dang-thuc-goc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/327/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Tìm lời giải cho một bài toán bằng nhiều cách khác nhau, khai thác sâu hơn các kết quả, chúng ta có thể tìm được thêm nhiều bài toán mới khá phong phú, đồng thời giúp cho học sinh phát triển tư duy toán học.

### Bài toán 1 (Bài toán gốc)

*Cho các số dương $a, b, c$ với $a \ge b \ge c$. Chứng minh rằng:*

$$\frac{a}{b} + \frac{b}{c} + \frac{c}{a} \le \frac{c}{b} + \frac{b}{a} + \frac{a}{c} \quad (1)$$

Viết cách khác:

$$\frac{a - b}{c} + \frac{b - c}{a} + \frac{c - a}{b} \ge 0 \quad (2)$$

**Giải.**

*Cách 1.* Quy đồng mẫu số của (1) ta có:

$$(1) \iff b^2c + c^2a + a^2b \ge b^2a + c^2b + a^2c$$
$$\iff c^2(a - b) + a^2(b - c) + b^2(c - b + b - a) \ge 0$$
$$\iff (a - b)(c^2 - b^2) + (b - c)(a^2 - b^2) \ge 0$$
$$\iff (a - b)(c - b)(c + b) + (b - c)(a - b)(a + b) \ge 0$$
$$\iff (a - b)(b - c)(a - c) \ge 0 \quad (3)$$

Với $a \ge b \ge c$ nên (3) đúng, do đó (1) đúng.

*Cách 2.* Quy đồng mẫu số của (2) ta có:

$$(2) \iff (a - b)ab + (b - c)bc + (c - b + b - a)ac \ge 0$$
$$\iff a(a - b)(b - c) + c(b - c)(b - a) \ge 0 \iff (3) \text{ đúng.}$$

*Cách 3.* Với $a \ge b \ge c > 0$, đặt $x = \dfrac{a}{b}$, $y = \dfrac{b}{c}$ thì $xy = \dfrac{a}{c}$, ta có $x \ge 1$ và $y \ge 1$. Biến đổi như sau:

$$(1) \iff \frac{1}{x} + \frac{1}{y} + xy \ge x + y + \frac{1}{xy}$$
$$\iff xy - x - y \ge \frac{1}{xy} - \frac{1}{x} - \frac{1}{y}$$
$$\iff (x - 1)(y - 1) \ge \left(1 - \frac{1}{x}\right)\left(1 - \frac{1}{y}\right) \quad (4)$$

Ta có: $x - 1 \ge 1 - \dfrac{1}{x} \iff x + \dfrac{1}{x} \ge 2\sqrt{x \cdot \dfrac{1}{x}}$ (BĐT Cô-si). Tương tự $y - 1 \ge 1 - \dfrac{1}{y}$.

Vậy (4) đúng nên BĐT (1) được chứng minh.

### Xây dựng bài toán mới

Dựa vào điều kiện của bài toán gốc, ta có thể xây dựng bài toán mới tương tự như sau:

**Bài toán 2.** *Với $a \ge b \ge c > 0$, chứng minh rằng:*

$$\frac{a - b}{a + b} + \frac{b - c}{b + c} + \frac{c - a}{c + a} \ge 0 \quad (5)$$

*Hướng dẫn giải.* Dễ dàng thấy rằng: $a \ge b \ge c > 0$ suy ra $a + b \ge a + c \ge b + c > 0$. Sử dụng (2) với ba tổng số này và biến đổi ta có ngay BĐT (5) cần chứng minh.

Thêm một điều kiện nữa vào giả thiết, ta có thể phát biểu bài toán 2 như sau:

**Bài toán 3.** *Với $a \ge b \ge c > 0$ và $a + b + c = s$, chứng minh rằng:*

$$\frac{a - b}{s - c} + \frac{b - c}{s - a} + \frac{c - a}{s - b} \ge 0$$

Nếu biến đổi điều kiện đã cho ở giả thiết bài toán trong dạng khác ta có bài toán mới nữa:

**Bài toán 4.** *Với $a, b \in (0; 1]$; chứng minh rằng:*

$$\frac{1 - ab}{a + b} + \frac{a + b - 2}{1 + ab} + \frac{(1 - a)(1 - b)}{2} \ge 0$$

*Hướng dẫn giải.* Trước hết xét các mẫu số của BĐT cần chứng minh ta thấy $2 \ge 1 + ab \ge a + b > 0$ (vì giả thiết $a, b \in (0; 1]$), sau đó áp dụng BĐT (2) ta có được BĐT cần chứng minh.

Dựa vào giả thiết là các số thực $a, b, c$ thỏa mãn điều kiện $a \ge b \ge c > 0$, nếu xét một tam giác $ABC$ có ba cạnh là $a, b, c$ thì ta có thể thiết lập một số bài toán tương tự dưới đây:

**Bài toán 5.** *Cho tam giác $ABC$ với ba cạnh $a = BC$, $b = CA$, $c = AB$ thỏa mãn $a \ge b \ge c$, chứng minh rằng:*

$$\frac{\sin A - \sin B}{\sin C} + \frac{\sin B - \sin C}{\sin A} + \frac{\sin C - \sin A}{\sin B} \ge 0$$

*Hướng dẫn giải.* Vì trong $\triangle ABC$ có tính chất $a \ge b \ge c$ thì $A \ge B \ge C$, và ta dễ dàng chứng minh được $\sin A \ge \sin B \ge \sin C$. Áp dụng BĐT (2) vào ba số $\sin A, \sin B, \sin C$ ta được BĐT cần chứng minh.

Trong một tam giác $ABC$, từ các mối liên hệ giữa các cạnh với độ dài đường cao, đường trung tuyến, đường phân giác và với các BĐT về cạnh trong tam giác ta tìm được các kết quả sau đây:

**Bài toán 6.** *Cho tam giác $ABC$ với ba cạnh $a = BC$, $b = CA$, $c = AB$ thỏa mãn $a \ge b \ge c$. Gọi $h_a, h_b, h_c$, $m_a, m_b, m_c$ lần lượt là chiều cao, độ dài các đường trung tuyến xuất phát từ các đỉnh $A, B, C$ của $\triangle ABC$. Chứng minh rằng:*

1) $\dfrac{a - b}{a + b - c} + \dfrac{b - c}{c + b - a} + \dfrac{c - a}{a + c - b} \ge 0 \quad (6)$

2) $\dfrac{h_c - h_b}{h_a} + \dfrac{h_b - h_a}{h_c} + \dfrac{h_a - h_c}{h_b} \ge 0 \quad (7)$ *(chú thích: nguyên bản in nhầm mẫu số $h_c$ ở phân thức đầu và tử số $h_a - h_b$ ở phân thức cuối, đúng theo thứ tự $h_c \ge h_b \ge h_a > 0$ là $\dfrac{h_c - h_b}{h_a} + \dfrac{h_b - h_a}{h_c} + \dfrac{h_a - h_c}{h_b} \ge 0$).*

3) $\dfrac{m_c - m_b}{m_a} + \dfrac{m_b - m_a}{m_c} + \dfrac{m_a - m_c}{m_b} \ge 0 \quad (8)$

*Hướng dẫn giải.*

1) Với $a \ge b \ge c$ trong $\triangle ABC$ ta có BĐT $a + b - c \ge a + c - b \ge b + c - a > 0$, áp dụng (2) vào ba số $a + b - c$, $a + c - b$, $b + c - a$ ta có ngay BĐT (6) cần chứng minh.
2) Với $a \ge b \ge c$ mà ta có $2S_{\triangle ABC} = a \cdot h_a = b \cdot h_b = c \cdot h_c$ nên $h_c \ge h_b \ge h_a > 0$. Do đó áp dụng BĐT (2) cho ba số $h_c, h_b, h_a$ ta có kết quả.
3) Áp dụng công thức đường trung tuyến trong tam giác $ABC$:

$$m_a = \frac{1}{2}\sqrt{2b^2 + 2c^2 - a^2}, \quad m_b = \frac{1}{2}\sqrt{2a^2 + 2c^2 - b^2}, \quad m_c = \frac{1}{2}\sqrt{2b^2 + 2a^2 - c^2}.$$

Theo giả thiết ta có $a \ge b \ge c$ suy ra $m_c \ge m_b \ge m_a > 0$, do đó áp dụng BĐT (2) cho ba số $m_c, m_b, m_a$ ta có kết quả.

Dựa vào tính đơn điệu của hàm số, ta có thể thiết lập nhiều bài toán tương tự, sau đây là một trong các bài toán có dạng đó:

**Bài toán 7.** *Cho $a \ge b \ge c > 0$. Chứng minh rằng:*

$$\frac{\sqrt{a} - \sqrt{b}}{\sqrt{c}} + \frac{\sqrt{b} - \sqrt{c}}{\sqrt{a}} + \frac{\sqrt{c} - \sqrt{a}}{\sqrt{b}} \ge 0.$$

*Hướng dẫn giải.* $\sqrt{x}$ là hàm số tăng trên $(0; +\infty)$, nên khi cho $a \ge b \ge c > 0$ thì ta có $\sqrt{a} \ge \sqrt{b} \ge \sqrt{c}$. Áp dụng BĐT (2) cho ba số $\sqrt{a}, \sqrt{b}, \sqrt{c}$ ta có BĐT cần tìm.

### Các bài tập để luyện tập

**Bài 1.** Cho $\triangle ABC$ với ba cạnh $a = BC$, $b = CA$, $c = AB$ thỏa mãn $a \ge b \ge c$. Gọi $l_a, l_b, l_c$ lần lượt là độ dài các đường phân giác xuất phát từ các đỉnh $A, B, C$ của $\triangle ABC$. Chứng minh rằng:

$$\frac{l_c - l_b}{l_a} + \frac{l_a - l_c}{l_b} + \frac{l_b - l_a}{l_c} \ge 0$$

**Bài 2.** Với $a, b \in (0; 1]$, chứng minh rằng:

$$\frac{ab}{a + b} + \frac{1}{1 + ab} - \frac{ab + 2}{1 + a + b} \le 0$$

**Bài 3.** Cho $\triangle ABC$ có ba góc nhọn, ba cạnh $a = BC$, $b = CA$, $c = AB$ thỏa mãn $a \ge b \ge c$. Chứng minh rằng:

$$\frac{B\operatorname{tg}A}{A\operatorname{tg}B} + \frac{C\operatorname{tg}B}{B\operatorname{tg}C} + \frac{A\operatorname{tg}C}{C\operatorname{tg}A} \le \frac{A\operatorname{tg}B}{B\operatorname{tg}A} + \frac{C\operatorname{tg}A}{A\operatorname{tg}C} + \frac{B\operatorname{tg}C}{C\operatorname{tg}B}$$

Như vậy từ một bài toán thật đơn giản về BĐT, chỉ cần chịu khó khai thác giả thiết và kết luận thì chúng ta có thể rút ra được một số bài toán mới thật thú vị.

Mặt khác lưu ý rằng khá nhiều bất đẳng thức có cùng một dạng, nếu khéo léo đặt ẩn phụ đưa được về một BĐT gốc quen biết thì ta không phải chứng minh BĐT đó bằng cách trực tiếp dài dòng mà chỉ cần áp dụng BĐT gốc là chứng minh được một cách nhanh gọn.
