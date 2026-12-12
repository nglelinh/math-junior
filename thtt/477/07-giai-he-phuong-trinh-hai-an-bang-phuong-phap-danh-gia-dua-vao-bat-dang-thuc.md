---
layout: thtt_article
title: "Giải hệ phương trình hai ẩn bằng phương pháp đánh giá dựa vào bất đẳng thức"
slug: 07-giai-he-phuong-trinh-hai-an-bang-phuong-phap-danh-gia-dua-vao-bat-dang-thuc
section: "Diễn đàn dạy học Toán"
author: "Phạm Trọng Thư (GV THPT chuyên Nguyễn Quang Diêu, Đồng Tháp)"
issue: 477
month: "03"
year: 2017
magazine_pages: "12–15, tiếp tr. 27"
pages: [14, 15, 16, 17, 29]
lang: vi
permalink: /thtt/477/07-giai-he-phuong-trinh-hai-an-bang-phuong-phap-danh-gia-dua-vao-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/477/photos/header-dien-dan-day-hoc.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học Toán">
</figure>

Bài viết trình bày một số dạng thường gặp về giải hệ phương trình (HPT) hai ẩn bằng phương pháp đánh giá dựa vào bất đẳng thức (BĐT) thông qua các thí dụ minh họa và bài tập tự luyện.

## 1. Giải HPT hai ẩn mà trong đó có một PT phải dựa vào BĐT

### Thí dụ 1
Giải hệ phương trình:
$$\begin{cases} (x - 1)\sqrt{14 - y} + \sqrt{(y - 2)(11 + 2x - x^2)} = 12 \\ x^3 - 3x^2 - 5x + 6 = 2\sqrt{y - 4} \end{cases}$$

**Lời giải.** Điều kiện: $\begin{cases} 1 - 2\sqrt{3} \le x \le 1 + 2\sqrt{3} \\ 4 \le y \le 14 \end{cases} \quad (*)$.

Ta có:
$$(x - 1)\sqrt{14 - y} \le \frac{(x - 1)^2 + 14 - y}{2}, \qquad \sqrt{(y - 2)(11 + 2x - x^2)} \le \frac{(y - 2) + (11 + 2x - x^2)}{2}.$$

Cộng hai BĐT trên theo vế ta được:
$$(x - 1)\sqrt{14 - y} + \sqrt{(y - 2)(11 + 2x - x^2)} \le 12 \quad (1)$$

Dấu đẳng thức trong $(1)$ xảy ra khi và chỉ khi:
$$\begin{cases} x - 1 \ge 0 \\ y - 2 = 11 + 2x - x^2 \end{cases} \quad (2)$$

Thay $(2)$ vào PT thứ hai của hệ ta được:
$$x^3 - 3x^2 - 5x + 4 + 2\left(1 - \sqrt{9 + 2x - x^2}\right) = 0 \Leftrightarrow (x - 4)\left(x^2 + x - 1 + \frac{2(x + 2)}{1 + \sqrt{9 + 2x - x^2}}\right) = 0 \quad (3)$$

Do $x \ge 1$ nên $x^2 + x - 1 + \dfrac{2(x + 2)}{1 + \sqrt{9 + 2x - x^2}} > 0$. Khi đó $(3) \Leftrightarrow x = 4 \Rightarrow y = 5$.

Đối chiếu với điều kiện $(*)$ ta được nghiệm của HPT là $(x; y) = (4; 5)$.

*Nhận xét.* Khi giải HPT, cần quan sát PT nào xử lí trước; ở đây PT thứ nhất có bóng dáng của hai BĐT cơ bản $ab \le \dfrac{a^2 + b^2}{2}$ và $\sqrt{ab} \le \dfrac{a + b}{2}$ ($a, b \ge 0$).

### Thí dụ 2 (VMO-2009)
Giải hệ phương trình:
$$\begin{cases} \dfrac{1}{\sqrt{1 + 2x^2}} + \dfrac{1}{\sqrt{1 + 2y^2}} = \dfrac{2}{\sqrt{1 + 2xy}} \\ \sqrt{x(1 - 2x)} + \sqrt{y(1 - 2y)} = \dfrac{2}{9} \end{cases}$$

**Lời giải.** Điều kiện: $x, y \in \left[0; \dfrac{1}{2}\right] \quad (*)$.

Áp dụng BĐT Bunyakovsky, ta có:
$$\left(\frac{1}{\sqrt{1 + 2x^2}} + \frac{1}{\sqrt{1 + 2y^2}}\right)^2 \le 2\left(\frac{1}{1 + 2x^2} + \frac{1}{1 + 2y^2}\right) \quad (1)$$
Đẳng thức trong $(1)$ xảy ra $\Leftrightarrow x = y$.

Ta chứng minh BĐT phụ:
$$\frac{1}{1 + 2x^2} + \frac{1}{1 + 2y^2} \le \frac{2}{1 + 2xy} \quad (2)$$
Thật vậy, $(2) \Leftrightarrow 2(1 + 2x^2)(1 + 2y^2) \ge (2 + 2x^2 + 2y^2)(1 + 2xy) \Leftrightarrow (x - y)^2(1 - 2xy) \ge 0$, luôn đúng với mọi $x, y \in \left[0; \dfrac{1}{2}\right]$. Dấu bằng xảy ra $\Leftrightarrow x = y$.

Từ $(1)$ và $(2)$ suy ra:
$$\frac{1}{\sqrt{1 + 2x^2}} + \frac{1}{\sqrt{1 + 2y^2}} \le \frac{2}{\sqrt{1 + 2xy}} \quad (3)$$
Đẳng thức trong $(3)$ xảy ra $\Leftrightarrow x = y$. Thay $x = y$ vào PT còn lại:
$$x(1 - 2x) = \frac{1}{81} \Leftrightarrow 162x^2 - 81x + 1 = 0 \Leftrightarrow x = \frac{9 \pm \sqrt{73}}{36}.$$

Đối chiếu với $(*)$, HPT có hai nghiệm:
$$\left(\frac{9 + \sqrt{73}}{36}; \frac{9 + \sqrt{73}}{36}\right);\qquad \left(\frac{9 - \sqrt{73}}{36}; \frac{9 - \sqrt{73}}{36}\right).$$

### Thí dụ 3
Giải hệ phương trình:
$$\begin{cases} (x + 4y)(x^2 + 16y^2) = 32xy(x + 4y - 3\sqrt{xy}) \\ \sqrt{3x - 1} + 6x = \sqrt{8y + 3} + 8(2y + 1) \end{cases}$$

**Lời giải.** Điều kiện: $x \ge \dfrac{1}{3},\ y \ge 0 \ (*)$. Ta chứng minh $(x + 4y)(x^2 + 16y^2) \ge 32xy(x + 4y - 3\sqrt{xy})$.

Do $x + 4y \ge 4\sqrt{xy}$ nên ta cần chứng minh:
$$x^2 + 16y^2 \ge 8\sqrt{xy}(x + 4y - 3\sqrt{xy}) \quad (1)$$
Đặt $a = \sqrt{x},\ b = 2\sqrt{y}$, BĐT $(1)$ trở thành:
$$a^4 + b^4 \ge 2ab(2a^2 + 2b^2 - 3ab) \Leftrightarrow (a^2 - b^2)^2 \ge 4ab(a - b)^2 \Leftrightarrow (a - b)^4 \ge 0 \quad (\text{luôn đúng}).$$
Đẳng thức xảy ra $\Leftrightarrow x = 4y$. Thay $x = 4y$ vào PT thứ hai của hệ:
$$\sqrt{3x - 1} + 6x = \sqrt{2x + 3} + 4x + 8 \Leftrightarrow 2(3x - 1) + \sqrt{3x - 1} = 2(2x + 3) + \sqrt{2x + 3} \quad (2)$$
Xét $f(t) = 2t^2 + t$ đồng biến trên $[0; +\infty)$ (do $f'(t) = 4t + 1 > 0$). Từ $(2)$ suy ra $\sqrt{3x - 1} = \sqrt{2x + 3} \Leftrightarrow x = 4 \Rightarrow y = 1$.

Vậy HPT có nghiệm $(x; y) = (4; 1)$.

### Thí dụ 4
Giải hệ phương trình:
$$\begin{cases} 9x(x^2 + 1) - y(y^2 + 3) = 3xy(x - y) \\ \sqrt[4]{(x - 2)(4 - x)} + \sqrt[4]{x - 2} + \sqrt[4]{4 - x} + 2y\sqrt{y} = x^3 + 30 \end{cases}$$

**Lời giải.** PT thứ nhất tương đương:
$$(2x)^3 + 3(2x) = (y - x)^3 + 3(y - x) \quad (1)$$
Xét $f(t) = t^3 + 3t$ đồng biến trên $\mathbb{R}$ ($f'(t) = 3t^2 + 3 > 0$), nên $(1) \Leftrightarrow 2x = y - x \Leftrightarrow y = 3x$.

Thay $y = 3x$ vào PT thứ hai:
$$\sqrt[4]{(x - 2)(4 - x)} + \sqrt[4]{x - 2} + \sqrt[4]{4 - x} + 6x\sqrt{3x} = x^3 + 30 \quad (2)$$
Điều kiện: $2 \le x \le 4 \ (*)$. Theo BĐT Cauchy:
$$\sqrt[4]{(x - 2)(4 - x)} \le \sqrt{\frac{(x - 2) + (4 - x)}{2}} = 1, \qquad 6x\sqrt{3x} = 2\sqrt{27x^3} \le x^3 + 27.$$
Theo BĐT Bunyakovsky:
$$\sqrt[4]{x - 2} + \sqrt[4]{4 - x} \le \sqrt{2(\sqrt{x - 2} + \sqrt{4 - x})} \le \sqrt{2\sqrt{2(x - 2 + 4 - x)}} = 2.$$
Cộng ba BĐT lại suy ra $\text{VT}(2) \le \text{VP}(2)$. Đẳng thức xảy ra khi $x = 3$ (thoả mãn $(*)$). Vậy nghiệm của HPT là $(x; y) = (3; 9)$.

## 2. Giải HPT hai ẩn mà trong đó có hai PT đều phải dựa vào BĐT

### Thí dụ 5
Giải hệ phương trình:
$$\begin{cases} x + 6\sqrt{xy} - y = 3 \\ x + \dfrac{6(x^3 + y^3)}{x^2 + xy + y^2} - \sqrt{2(x^2 + y^2)} = \dfrac{3}{2} \end{cases}$$

**Lời giải.** Điều kiện: $xy \ge 0,\ x^2 + xy + y^2 \neq 0 \ (*)$. Nếu $x \le 0, y \le 0$ thì PT thứ hai vô nghiệm, nên chỉ xét $x > 0, y > 0$. Đặt $a = 2x,\ b = 2y$, hệ trở thành:
$$\begin{cases} a + 6\sqrt{ab} - b = 6 & (1) \\ a + \dfrac{6(a^3 + b^3)}{a^2 + ab + b^2} - \sqrt{2(a^2 + b^2)} = 3 & (2) \end{cases}$$

Từ $(1) \Rightarrow a + 2\sqrt{ab} = 3 + \dfrac{1}{2}(\sqrt{a} - \sqrt{b})^2 \ge 3 \ (3)$, dấu bằng khi $a = b = 1$.

Mặt khác, vì $\dfrac{6(a^3 + b^3)}{a^2 + ab + b^2} \ge 2(a + b)$ nên:
$$\text{VT}(2) \ge a + 2(a + b) - \sqrt{2(a^2 + b^2)} = a + 2\sqrt{\frac{ab}{2}(1^2 + 1^2)\left(\frac{a^2 + b^2}{ab} + 2\right)} - \sqrt{2(a^2 + b^2)} \quad (4)$$
Áp dụng BĐT Bunyakovsky:
$$\text{VP}(4) \ge a + 2\sqrt{\frac{ab}{2}}\left(\sqrt{\frac{a^2 + b^2}{ab}} + \sqrt{2}\right) - \sqrt{2(a^2 + b^2)} = a + 2\sqrt{ab} \ge 3 \quad (5)$$
Đẳng thức trong $(5)$ xảy ra $\Leftrightarrow a = b = 1$. Vậy HPT có nghiệm $(x; y) = \left(\dfrac{1}{2}; \dfrac{1}{2}\right)$.

## 3. Giải HPT hai ẩn bằng cách kết hợp hai PT rồi đánh giá dựa vào BĐT

### Thí dụ 6
Giải hệ phương trình:
$$\begin{cases} x + \dfrac{4xy}{\sqrt{4x^2 - 12x + 25}} = x^2 + y \\ y + \dfrac{4xy}{\sqrt{4y^2 - 12y + 25}} = y^2 + x \end{cases}$$

**Lời giải.** Hiển nhiên $(x; y) = (0; 0)$ là một nghiệm. Xét $x \neq 0, y \neq 0$. Cộng hai PT theo vế được $A = B \ (*)$, với:
$$A = 2xy\left(\frac{1}{\sqrt{\left(x - \frac{3}{2}\right)^2 + 4}} + \frac{1}{\sqrt{\left(y - \frac{3}{2}\right)^2 + 4}}\right), \qquad B = x^2 + y^2.$$
- Với $xy > 0$: $A \le 2xy\left(\dfrac{1}{2} + \dfrac{1}{2}\right) = 2xy \le B$. Đẳng thức xảy ra $\Leftrightarrow x = y = \dfrac{3}{2}$.
- Với $xy < 0$: không xảy ra vì $A < 0 < B$.

Vậy HPT có hai nghiệm: $(0; 0)$ và $\left(\dfrac{3}{2}; \dfrac{3}{2}\right)$.

### Thí dụ 7
Giải hệ phương trình:
$$\begin{cases} y^2 + (8x - 1)^2 = 2\sqrt[3]{x(16x + 1)} \\ 2x(80x + 1) = y\sqrt{28x - 1} \end{cases}$$

**Lời giải.** Điều kiện: $x \ge \dfrac{1}{28}$. Hệ tương đương với:
$$\begin{cases} y^2 + 64x^2 - 16x + 1 = \sqrt[3]{8x(16x + 1)} & (1) \\ 4x(80x + 1) - 2y\sqrt{28x - 1} = 0 & (2) \end{cases}$$
Cộng $(1)$ và $(2)$ theo vế ta được:
$$\left(y - \sqrt{28x - 1}\right)^2 + 384x^2 - 40x + 2 = \sqrt[3]{8x(16x + 1)} \quad (3)$$
Gọi $A = \text{VT}(3)$. Ta có:
$$A \ge 384x^2 - 40x + 2 = \frac{1}{2}\left(3(16x - 1)^2 + 16x + 1\right) \ge \frac{1}{2}(16x + 1) \quad (4)$$
Áp dụng BĐT Cauchy cho ba số dương:
$$\frac{1}{2}(16x + 1) = \frac{1}{6}\left(32x + (16x + 1) + 2\right) \ge \frac{1}{2}\sqrt[3]{32x(16x + 1)\cdot 2} = \sqrt[3]{8x(16x + 1)} \quad (5)$$
Từ $(4)$ và $(5)$ suy ra $\text{VT}(3) \ge \text{VP}(3) \ (6)$. Đẳng thức xảy ra khi và chỉ khi $x = \dfrac{1}{16}$ và $y = \sqrt{28x - 1} = \dfrac{\sqrt{3}}{2}$.

Vậy nghiệm của HPT là $(x; y) = \left(\dfrac{1}{16}; \dfrac{\sqrt{3}}{2}\right)$.

## Bài tập tự luyện

Giải các hệ phương trình sau:

1. $\begin{cases} x + y = 2017 \\ (\sqrt{x} + \sqrt{y})\left(\dfrac{1}{\sqrt{x + 3y}} + \dfrac{1}{\sqrt{y + 3x}}\right) = 2 \end{cases}$
2. $\begin{cases} \sqrt{x} + \sqrt[4]{32 - x} - y^2 = -10 \\ \sqrt[4]{x} + \sqrt{32 - x} + 8y = 38 \end{cases}$
3. $\begin{cases} \sqrt{\dfrac{1}{x} - 16x} + 2\sqrt{1 - 4x} = \dfrac{y}{2x} + \dfrac{1}{8xy} \\ x^3 + 2x + 1 = 2\sqrt{y} \end{cases}$
4. $\begin{cases} x^3 + y^3 + 7(x + y)xy = 8xy\sqrt{2(x^2 + y^2)} \\ \sqrt{2x - 2} - \sqrt{6y - 9} = 16x^2 - 48y + 35 \end{cases}$
5. $\begin{cases} x^3(1 - x) + y^3(1 - y) = 16xy + 32 \\ |4x - 3y + 2014| + |3x - 4y| = 2017 \end{cases}$
6. $\begin{cases} \sqrt{\dfrac{x^2 + y^2}{2}} + \sqrt{\dfrac{x^2 + xy + y^2}{3}} = x + y \\ x\sqrt{2xy + 3x + 2} = 4xy - 3x - 2 \end{cases}$
7. $\begin{cases} (2x - 1)^2 + y^2 = \sqrt[3]{2x(4x + 1)} \\ 12x^2 - 2x + \dfrac{1}{2} = y\sqrt{2x(2x + 1)} \end{cases}$
8. $\begin{cases} y^6 + y^3 + 2x^2 = \sqrt{xy(1 - xy)} \\ 8xy^3 + 2y^3 + 1 \ge 4x^2 + 2\sqrt{1 + (2x - y)^2} \end{cases}$

*(Đọc lại cho đúng — TH&TT, tr. 27: Trong đề Bài toán 8, tr. 14, TH&TT số 476 (2/2017), các kích thước hình chóp cụt $ABCD.EFGH$ ghi là $30 \times 80$ và $28 \times 78$ là chưa tỉ lệ vì $\frac{30}{28} \neq \frac{80}{78}$; cần sửa cho tương ứng tỉ lệ, chẳng hạn $30 \times 80$ và $27 \times 72$.)*
