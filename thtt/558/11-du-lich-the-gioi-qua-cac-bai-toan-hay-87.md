---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài toán 87 (IMO 1983) & Đề bài toán 89"
slug: "11-du-lich-the-gioi-qua-cac-bai-toan-hay-87"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu"
issue: 558
month: 12
year: 2023
magazine_pages: "46"
lang: vi
permalink: /thtt/558/11-du-lich-the-gioi-qua-cac-bai-toan-hay-87/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

### Bài toán 87 (IMO 1983)

*Cho $a, b, c$ là độ dài các cạnh của một tam giác. Chứng minh rằng*
$$a^2 b(a - b) + b^2 c(b - c) + c^2 a(c - a) \ge 0.$$

**Lời giải.**

**Cách 1.** Đặt $a = y + z$, $b = z + x$, $c = x + y$ ($x, y, z$ là các đoạn tạo nên do các tiếp điểm của đường tròn nội tiếp tam giác chia các cạnh của tam giác). Sau khi biến đổi bất đẳng thức có dạng:
$$x y^3 + y z^3 + z x^3 \ge xyz(x + y + z).$$

Bất đẳng thức này tương đương với:
$$(x y^3 + y z^3 + z x^3)(x + y + z) \ge \left[\sqrt{xyz}(x + y + z)\right]^2 \quad (*).$$

Sử dụng bất đẳng thức Bunyakovsky ta có:
$$\left[\sqrt{xyz}(x + y + z)\right]^2 = \left(\sqrt{y}\cdot x\sqrt{xz} + \sqrt{z}\cdot y\sqrt{yx} + \sqrt{x}\cdot z\sqrt{zy}\right)^2 \le (x + y + z)(x^3 z + y^3 x + z^3 y).$$

Vậy bất đẳng thức $(*)$ đúng. Dấu "=" xảy ra khi
$$\frac{x\sqrt{xz}}{\sqrt{y}} = \frac{y\sqrt{yx}}{\sqrt{z}} = \frac{z\sqrt{zy}}{\sqrt{x}} \Leftrightarrow x = y = z,$$
hay khi tam giác là đều.

**Cách 2.** Ta có thể giải bài toán này một cách trực tiếp như sau:

Giả sử $c$ là cạnh nhỏ nhất của tam giác, khi đó $a = c + m$, $b = c + n$ với $m, n \ge 0$. Thay các giá trị này vào vế trái bất đẳng thức cần chứng minh rồi biến đổi ta được:
$$S = (m - n)^2 c^2 + mnc^2 + \left[m^3 + n(m - n)^2\right]c + m^2 n(m - n).$$

Để chứng minh biểu thức này không âm ta xét hai trường hợp:

- **TH1:** Nếu $m \ge n$ thì kết quả là rõ ràng, tất cả các số hạng của tổng $S$ đều không âm ($m \ge 0, n \ge 0, m - n \ge 0$); $S = 0$ khi $m^3 + n(m - n)^2 = 0$, từ đó $m = 0, n = 0$ và $a = b = c$.
- **TH2:** Nếu $m < n$ thì dựa vào bất đẳng thức tam giác $b < a + c$, tức là $n < c + m$ ta có $m - n > -c \Leftrightarrow c > n - m$. Suy ra:
$$\begin{aligned}
S &= (m - n)^2 c^2 + mnc \cdot c + (m^3 + n^3 + m^2 n - 2mn^2)c + m^2 n(m - n) \\
&\ge (m - n)^2 c^2 + mn(n - m)c + (m^3 + n^3 + m^2 n - 2mn^2)c - m^2 nc \\
&= (m - n)^2 c^2 + (m^3 + n^3 - m^2 n - mn^2)c \\
&= (m - n)^2 c^2 + (n^2 - m^2)(n - m)c > 0 \quad (\text{vì } n > m).
\end{aligned}$$

Bài toán được chứng minh.

**Cách 3.** Sau khi biến đổi đại số, bất đẳng thức có dạng:
$$a(b - c)^2(b + c - a) + b(a - b)(a - c)(a + b - c) \ge 0 \quad (**).$$
Do bất đẳng thức không đổi khi hoán vị vòng quanh $(a; b; c)$ nên ta có thể giả sử $a \ge b, a \ge c$. Bất đẳng thức $(**)$ đúng vì $b + c - a > 0$ và $a + b - c > 0$. Đẳng thức xảy ra khi $a = b = c$.

*Nhận xét.* Hai bạn Phan Đại Hoàng (Nghệ An) và Nguyễn Hùng Cường (Bình Định) đã gửi lời giải đúng.

*Như Hoàng*

### Bài tập đề nghị — Bài toán 89

*Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 31/1/2024.*

**Bài toán 89.** *Cho $O, A, B, C$ là các điểm di động trong mặt phẳng sao cho $OA = 4, OB = 2\sqrt{3}, OC = \sqrt{22}$. Tìm diện tích lớn nhất có thể có của tam giác $ABC$.*

*Khánh Hữu (Hà Nội)*
