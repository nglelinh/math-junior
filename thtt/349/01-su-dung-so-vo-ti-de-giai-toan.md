---
layout: thtt_article
title: "Sử dụng số vô tỉ để giải toán"
slug: "01-su-dung-so-vo-ti-de-giai-toan"
section: "Dành cho Trung học cơ sở"
author: "Hoàng Hải Dương (GV THCS Chu Mạnh Trinh, Văn Giang, Hưng Yên)"
issue: 349
month: "07"
year: 2006
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/349/01-su-dung-so-vo-ti-de-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/349/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Học sinh THCS làm quen với số vô tỉ từ lớp 7, nhưng vận dụng tính vô tỉ để giải toán vẫn còn mới mẻ. Nắm vững tính chất cơ bản sau sẽ giúp giải gọn nhiều bài toán khó:

**Tính chất nền tảng:** Với $a$ là số nguyên dương không chính phương thì $\sqrt{a}$ là số vô tỉ.

### Bài toán 1

*Cho các số hữu tỉ $a, b, c, m, n$ với $a \neq 0$. Chứng minh rằng nếu $x = m + n\sqrt{2}$ là nghiệm của phương trình $ax^2 + bx + c = 0 \quad (1)$ thì $x = m - n\sqrt{2}$ cũng là nghiệm của $(1)$.*

**Lời giải.** Thay $x = m + n\sqrt{2}$ vào $(1)$:

$$a(m + n\sqrt{2})^2 + b(m + n\sqrt{2}) + c = 0 \Leftrightarrow (am^2 + 2an^2 + bm + c) + (2amn + bn)\sqrt{2} = 0 \qquad (1')$$

Nếu $2amn + bn \neq 0$, từ $(1')$ rút ra $\sqrt{2} = -\dfrac{am^2 + 2an^2 + bm + c}{2amn + bn} \in \mathbb{Q}$, vô lí vì $\sqrt{2}$ vô tỉ.

Suy ra $2amn + bn = 0$, và do đó $am^2 + 2an^2 + bm + c = 0$. Khi ấy:

$$a(m - n\sqrt{2})^2 + b(m - n\sqrt{2}) + c = (am^2 + 2an^2 + bm + c) - (2amn + bn)\sqrt{2} = 0.$$

Vậy $x = m - n\sqrt{2}$ cũng là nghiệm của $(1)$. $\square$

### Bài toán 2

*Tìm các số hữu tỉ $x, y$ thỏa mãn phương trình*

$$\sqrt{2\sqrt{3} - 3} = \sqrt{x\sqrt{3}} - \sqrt{y\sqrt{3}} \qquad (2)$$

**Lời giải.** Vì $\sqrt{2\sqrt{3} - 3} > 0$ nên $x > y \ge 0$. Bình phương hai vế của $(2)$:

$$2\sqrt{3} - 3 = x\sqrt{3} + y\sqrt{3} - 2\sqrt{3xy} \Leftrightarrow (x + y - 2)\sqrt{3} = 2\sqrt{3xy} - 3 \qquad (2')$$

Bình phương hai vế của $(2')$ rồi rút $\sqrt{3xy}$:

$$3(x + y - 2)^2 = 12xy - 12\sqrt{3xy} + 9 \Rightarrow \sqrt{3xy} = \frac{-(x + y - 2)^2 + 4xy + 3}{4} \in \mathbb{Q}.$$

Nếu $x + y - 2 \neq 0$ thì từ $(2')$ có $\sqrt{3} = \dfrac{2\sqrt{3xy} - 3}{x + y - 2} \in \mathbb{Q}$, vô lí.

Suy ra $x + y - 2 = 0$, và $(2')$ cho hệ:

$$\begin{cases} x + y = 2 \\ 2\sqrt{3xy} - 3 = 0 \end{cases} \Leftrightarrow \begin{cases} x + y = 2 \\ xy = \dfrac{3}{4}. \end{cases}$$

Với $x > y \ge 0$, ta thu được $x = \dfrac{3}{2}$, $y = \dfrac{1}{2}$. $\square$

### Bài toán 3

*Cho bát giác lồi có tất cả các góc bằng nhau và độ dài các cạnh là các số nguyên dương. Chứng minh các cặp cạnh đối của bát giác bằng nhau.*

**Lời giải.** Kí hiệu bát giác là $ABCDEFGH$. Kéo dài $AB$ cắt $HG, CD$ lần lượt tại $M, N$; kéo dài $EF$ cắt $HG, CD$ lần lượt tại $Q, P$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/349/figures/thcs-hinh-1.svg' | relative_url }}" alt="Bát giác lồi ABCDEFGH nội tiếp hình chữ nhật MNPQ">
</figure>

Mỗi góc trong của bát giác bằng $\dfrac{(8 - 2) \cdot 180^\circ}{8} = 135^\circ$, nên mỗi góc ngoài bằng $45^\circ$. Do đó $\triangle MAH, \triangle NBC, \triangle PDE, \triangle QGF$ là các tam giác vuông cân và $MNPQ$ là hình chữ nhật.

Đặt độ dài các cạnh $AB, BC, CD, DE, EF, FG, GH, HA$ lần lượt là $a, b, c, d, e, f, g, h \in \mathbb{N}^*$. Ta có:

$$MA = MH = \frac{h}{\sqrt{2}}, \quad NB = NC = \frac{b}{\sqrt{2}}, \quad PD = PE = \frac{d}{\sqrt{2}}, \quad QG = QF = \frac{f}{\sqrt{2}}.$$

Từ $MN = PQ$ suy ra:

$$\frac{h}{\sqrt{2}} + a + \frac{b}{\sqrt{2}} = \frac{f}{\sqrt{2}} + e + \frac{d}{\sqrt{2}} \Leftrightarrow (e - a)\sqrt{2} = h + b - f - d.$$

Nếu $e - a \neq 0$ thì $\sqrt{2} = \dfrac{h + b - f - d}{e - a} \in \mathbb{Q}$, mâu thuẫn. Vậy $e = a$. Tương tự chứng minh được $c = g$, $b = f$, $d = h$. $\square$

### Bài toán 4

*Có hai thùng $A, B$ đựng nước dung tích tùy ý và hai gáo dung tích $\sqrt{2}$ lít và $2 - \sqrt{2}$ lít. Có thể dùng hai gáo đó chuyển đúng $1$ lít nước từ thùng này sang thùng kia không? Vì sao?* *(Đề thi vào lớp 10, ĐHSP Hà Nội năm 1995)*

**Lời giải.** Giả sử có thể chuyển $1$ lít nước từ $A$ sang $B$ bằng $m$ lần đong gáo $\sqrt{2}$ lít và $n$ lần đong gáo $2 - \sqrt{2}$ lít ($m, n \in \mathbb{Z}$, quy ước dương khi múc từ $A$ sang $B$ và âm khi múc ngược lại). Khi đó:

$$m\sqrt{2} + n(2 - \sqrt{2}) = 1 \Leftrightarrow (n - m)\sqrt{2} = 2n - 1.$$

- Nếu $m \neq n$ thì $\sqrt{2} = \dfrac{2n - 1}{n - m} \in \mathbb{Q}$ (vô lí).
- Nếu $m = n$ thì $2n - 1 = 0 \Rightarrow m = n = \dfrac{1}{2} \notin \mathbb{Z}$ (vô lí).

Vậy không thể thực hiện được việc chuyển $1$ lít nước như trên. $\square$

### Bài tập tự luyện

**Bài 1.** Tìm nghiệm nguyên của phương trình $\dfrac{11x}{5} - \sqrt{2x + 1} = 3y - \sqrt{4y - 1} + 2$.

**Bài 2.** Chứng minh rằng $99999 + 111111\sqrt{3}$ không thể viết dưới dạng $(A + B\sqrt{3})^2$ với $A, B \in \mathbb{Z}$.

**Bài 3.** Chứng minh rằng các số $\{10^n \cdot \sqrt{2}\}$ với $n = 0, 1, 2, 3, \dots$ đôi một khác nhau (trong đó $\{a\}$ kí hiệu phần thập phân của số thực $a$).
