---
layout: thtt_article
title: "Bàn thêm về: Dùng phương pháp ẩn phụ để giải một dạng phương trình vô tỷ đặc biệt"
slug: 12-ban-them-ve-dung-phuong-phap-an-phu-giai-phuong-trinh-vo-ty-dac-biet
section: "Diễn đàn dạy học Toán"
author: "Lê Lễ (THPT chuyên Lê Quý Đôn, Ninh Thuận)"
issue: 472
month: "10"
year: 2016
magazine_pages: "31–33"
pages: [33, 34, 35]
lang: vi
permalink: /thtt/472/12-ban-them-ve-dung-phuong-phap-an-phu-giai-phuong-trinh-vo-ty-dac-biet/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/photos/header-dien-dan-day-hoc.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học Toán">
</figure>

*Trong bài "Dùng phương pháp ẩn phụ để giải một dạng phương trình vô tỷ đặc biệt" (TH&amp;TT số 459, tháng 9/2015), tác giả Vũ Hồng Phong đưa ra một điều kiện đủ để áp dụng phương pháp $2$ ẩn phụ giải phương trình $u\sqrt[m]{P} + v\sqrt[n]{Q} = w$ là:*

Tồn tại $e, f \in \mathbb{R}$, $P_0, Q_0 \in \mathbb{R}[x]$ thỏa mãn

$$\begin{cases} uP_0 + vQ_0 = w \\ e \cdot P_0^m + f \cdot Q_0^n = e \cdot P + f \cdot Q \end{cases} \quad (*)$$

Khi đó $(a; b) = (\sqrt[m]{P}; \sqrt[n]{Q}) = (P_0; Q_0)$.

Khó khăn của học sinh khi dùng phương pháp này là phải tìm được $e, f \in \mathbb{R}, P_0, Q_0 \in \mathbb{R}[x]$ của hệ $(*)$. Trong bài viết này, chúng tôi nêu ra cách dùng máy tính cầm tay (MTCT) và suy luận để tìm $e, f \in \mathbb{R}, P_0, Q_0 \in \mathbb{R}[x]$. Lời giải chi tiết các bạn tham khảo Tạp chí TH&amp;TT số 459, tháng 9/2015.

---

### Thí dụ 1
Giải phương trình $\sqrt{2 + 4x - x^2} + \sqrt[3]{2x^2 - 6x + 7} = x + 1$.

**Cách tìm $e, f \in \mathbb{R}, P_0, Q_0 \in \mathbb{R}[x]$ trong $(*)$.**

- **Bước 1.** Nhập vào MTCT biểu thức $\sqrt{2 + 4x - x^2} + \sqrt[3]{2x^2 - 6x + 7} - x - 1$.
- **Bước 2.** Dùng `SOLVE`, suy ra $x_1 \approx 3{,}15\dots$ `SHIFT STO A` (gán kết quả $x_1$ vào tham số $A$).
- **Bước 3.** Tính $\sqrt[3]{2A^2 - 6A + 7} = 2$. Vậy $(P_0, Q_0) = (x - 1; 2)$.
- **Bước 4.** Lập $e(x - 1)^2 + 1 \cdot 2^3 = e(2 + 4x - x^2) + 1 \cdot (2x^2 - 6x + 7) \Rightarrow e + 8 = 2e + 7 \Rightarrow e = 1$.

Hệ $(*)$:

$$\begin{cases} (x - 1) + 2 = x + 1 \\ (x - 1)^2 + 2^3 = (2 + 4x - x^2) + (2x^2 - 6x + 7) \end{cases}$$

Phân tích như trên, ta có đủ cơ sở khoa học để đặt $a = \sqrt{2 + 4x - x^2} \ge 0$, $b = \sqrt[3]{2x^2 - 6x + 7}$. Dẫn đến hệ phương trình (chắc chắn tìm được $a, b$):

$$\begin{cases} a + b = x + 1 \\ a^2 + b^3 = x^2 - 2x + 9 \end{cases}$$

Bạn đọc có thể xem lời giải chi tiết ở Tạp chí TH&amp;TT số 459, tháng 9/2015.

---

### Thí dụ 2
Giải phương trình $\sqrt{7x^2 + 20x - 86} + x\sqrt{31 - 4x - x^2} = 3x + 2$.

**Cách tìm $e, f \in \mathbb{R}, P_0, Q_0 \in \mathbb{R}[x]$ trong $(*)$.**

- **Bước 1.** Nhập vào MTCT biểu thức $\sqrt{7x^2 + 20x - 86} + x\sqrt{31 - 4x - x^2} - 3x - 2$.
- **Bước 2.** Dùng `SOLVE`, suy ra $x_1 \approx 3{,}83\dots$ `SHIFT STO A` (gán kết quả $x_1$ vào tham số $A$).
- **Bước 3.** Tính $\sqrt{31 - 4A - A^2} = 1$. Vậy $(P_0, Q_0) = (2x + 2; 1)$.
- **Bước 4.** Lập $e(2x + 2)^2 + 1 \cdot 1^2 = e(7x^2 + 20x - 86) + 1 \cdot (31 - 4x - x^2) \Rightarrow 4e + 1 = -86e + 31 \Rightarrow e = \dfrac{1}{3}$.

Hệ $(*)$:

$$\begin{cases} (2x + 2) + x \cdot 1 = 3x + 2 \\ 1 \cdot (2x + 2)^2 + 3 \cdot 1^2 = 1 \cdot (7x^2 + 20x - 86) + 3 \cdot (31 - 4x - x^2) \end{cases}$$

**Lời giải.** Đặt $a = \sqrt{7x^2 + 20x - 86} \ge 0$, $b = \sqrt{31 - 4x - x^2} \ge 0$. Dẫn đến hệ phương trình (chắc chắn tìm được $a, b$):

$$\begin{cases} a + xb = 3x + 2 \\ a^2 + 3b^2 = 4x^2 + 8x + 7 \end{cases}$$

Thí dụ này cho thấy sự thú vị khi dùng số hạng $3b^2$ ở phương trình thứ hai. Bạn đọc có thể xem lời giải chi tiết ở Tạp chí TH&amp;TT số 459, tháng 9/2015.

---

### Thí dụ 3
Giải phương trình $\sqrt[3]{\dfrac{12x^2 + 12x + 9}{4}} = x + \sqrt[4]{\dfrac{4x^3 - 2}{3}}$.

**Cách tìm $e, f \in \mathbb{R}, P_0, Q_0 \in \mathbb{R}[x]$ trong $(*)$.**

- **Bước 1.** Nhập vào MTCT biểu thức $\sqrt[3]{\dfrac{12x^2 + 12x + 9}{4}} - \sqrt[4]{\dfrac{4x^3 - 2}{3}} - x$.
- **Bước 2.** Dùng `SOLVE`, suy ra $x_1 \approx 1{,}07\dots$ `SHIFT STO A`.
- **Bước 3.** Tính $\sqrt[4]{\dfrac{4A^3 - 2}{3}} = 1$. Vậy $(P_0, Q_0) = (x + 1; 1)$.
- **Bước 4.** Lập $e(x + 1)^3 + 1 \cdot 1^4 = e\left(\dfrac{12x^2 + 12x + 9}{4}\right) + 1 \cdot \left(\dfrac{4x^3 - 2}{3}\right) \Rightarrow e + 1 = \dfrac{9}{4}e - \dfrac{2}{3} \Rightarrow e = \dfrac{4}{3}$.

Hệ $(*)$:

$$\begin{cases} (x + 1) - 1 \cdot 1 = x \\ 4 \cdot (x + 1)^3 + 3 \cdot 1^4 = 4 \cdot \dfrac{12x^2 + 12x + 9}{4} + 3 \cdot \dfrac{4x^3 - 2}{3} \end{cases}$$

**Lời giải.** Đặt $a = \sqrt[3]{\dfrac{12x^2 + 12x + 9}{4}}$, $b = \sqrt[4]{\dfrac{4x^3 - 2}{3}} \ge 0$. Dẫn đến hệ phương trình:

$$\begin{cases} a - b = x \\ 4a^3 + 3b^4 = 4x^3 + 12x^2 + 12x + 7 \end{cases}$$

Thí dụ này cho thấy tại sao phải dùng hệ số $(4; 3)$ ở phương trình thứ hai. Lời giải chi tiết xin dành cho bạn đọc.

---

### Thí dụ 4
Giải hệ phương trình:

$$\begin{cases} 20x^3 - 11x = 4y^2 & (1) \\ \sqrt{1 - 2xy} + y\sqrt[3]{x^2 + y^2} = x & (2) \end{cases}$$

**Cách tìm $e, f \in \mathbb{R}, P_0, Q_0 \in \mathbb{R}[x]$ của $(2)$.**

- **Bước 1.** Biểu thức $\sqrt{1 - 2xy}$ và vế phải $(2)$ không có căn thức, cho ta hướng dự đoán $1 = x^2 + y^2 \Rightarrow \sqrt[3]{x^2 + y^2} = 1 \Rightarrow (P_0; Q_0) = (x - y; 1)$.
- **Bước 2.** Lập $e(x - y)^2 + 1 \cdot 1^3 = e(1 - 2xy) + 1 \cdot (x^2 + y^2) \Rightarrow 1 = e$.

Hệ $(*)$ cho phương trình $(2)$ là:

$$\begin{cases} (x - y) + y \cdot 1 = x \\ (x - y)^2 + 1^2 = (1 - 2xy) + (x^2 + y^2) \end{cases}$$

**Lời giải.** Đặt $a = \sqrt{1 - 2xy} \ge 0$, $b = \sqrt[3]{x^2 + y^2} \ge 0$. Ta có:

$$\begin{cases} a + yb = x \\ a^2 + b^3 = (x - y)^2 + 1 \end{cases}$$

Bạn đọc có thể xem lời giải chi tiết ở Tạp chí TH&amp;TT số 459, tháng 9/2015.

---

### Thí dụ 5
Giải hệ phương trình:

$$\begin{cases} x^3 + y^3 = \dfrac{65}{8} & (1) \\ \sqrt{x^2 + y^2 + 2} - y\sqrt{2xy - 1} = x & (2) \end{cases}$$

**Cách tìm $e, f \in \mathbb{R}, P_0, Q_0 \in \mathbb{R}[x]$ của $(2)$.**

- **Bước 1.** Biểu thức $\sqrt{x^2 + y^2 + 2}$ và vế phải $(2)$ không có căn thức, cho ta hướng dự đoán $2 = 2xy \Rightarrow xy = 1 \Rightarrow \sqrt{2xy - 1} = 1 \Rightarrow (P_0; Q_0) = (x + y; 1)$.
- **Bước 2.** Lập $e(x + y)^2 + 1^2 = e(x^2 + y^2 + 2) + (2xy - 1) \Rightarrow 1 = 2e - 1 \Rightarrow e = 1$.

Hệ $(*)$:

$$\begin{cases} (x + y) - y \cdot 1 = x \\ (x + y)^2 + 1^2 = (x^2 + y^2 + 2) + (2xy - 1) \end{cases}$$

**Lời giải.** Đặt $a = \sqrt{x^2 + y^2 + 2} \ge 0$, $b = \sqrt{2xy - 1} \ge 0$. Ta có:

$$\begin{cases} a - yb = x \\ a^2 + b^2 = (x + y)^2 + 1 \end{cases}$$

Lời giải chi tiết xin dành cho bạn đọc.

---

### Thí dụ 6
Giải hệ phương trình:

$$\begin{cases} 3x^3 + 3y^3 + x^3 y^3 = 35 & (1) \\ \sqrt{x^2 + y^2 - 4} = \sqrt{x^2 - 2xy + 4} - y & (2) \end{cases}$$

**Cách tìm $e, f \in \mathbb{R}, P_0, Q_0 \in \mathbb{R}[x]$ của $(2)$.**

- **Bước 1.** Biểu thức $\sqrt{x^2 - 2xy + 4}$ cho ta hướng dự đoán $4 = y^2 \Rightarrow (P_0; Q_0) = (-x; y - x)$.
- **Bước 2.** Lập $e(-x)^2 + (y - x)^2 = e(x^2 + y^2 - 4) + (x^2 - 2xy + 4) \Rightarrow 0 = -4e + 4 \Rightarrow e = 1$.

Hệ $(*)$ cho phương trình $(2)$ là:

$$\begin{cases} -x - (y - x) = -y \\ (-x)^2 + (y - x)^2 = (x^2 + y^2 - 4) + (x^2 - 2xy + 4) \end{cases}$$

**Lời giải.** Đặt $a = \sqrt{x^2 + y^2 - 4} \ge 0$, $b = \sqrt{x^2 - 2xy + 4} \ge 0$. Ta có:

$$\begin{cases} a - b = -y \\ a^2 + b^2 = 2x^2 + y^2 - 2xy \end{cases}$$

Lời giải chi tiết xin dành cho bạn đọc.
