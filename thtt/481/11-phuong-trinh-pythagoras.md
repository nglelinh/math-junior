---
layout: thtt_article
title: "Phương trình Pythagoras"
slug: 11-phuong-trinh-pythagoras
section: "Chuyên đề Toán học"
author: "Nguyễn Ngọc Trung (Nguyên HS THPT chuyên ĐHSP Hà Nội)"
issue: 481
month: "07"
year: 2017
magazine_pages: "35–38"
pages: [37, 38, 39, 40]
lang: vi
permalink: /thtt/481/11-phuong-trinh-pythagoras/
---

Phương trình nghiệm nguyên dương $x^2 + y^2 = z^2$ (phương trình Pythagoras) là một trong những phương trình Diophantine kinh điển nhất của lý thuyết số. Một nghiệm $(x, y, z)$ thỏa mãn $(x, y, z) = 1$ được gọi là *bộ ba Pythagoras nguyên thủy*.

## Cơ sở lý thuyết

- **Bổ đề 1.** Nếu $(x, y, z)$ là bộ ba Pythagoras nguyên thủy thì $(x, y) = (y, z) = (z, x) = 1$.
- **Bổ đề 2.** Trong bộ ba Pythagoras nguyên thủy $(x, y, z)$, $x$ và $y$ khác tính chẵn lẻ (vì nếu cùng lẻ thì $z^2 \equiv 2 \pmod 4$, vô lí).
- **Bổ đề 3.** Nếu $r, s \in \mathbb{Z}^+$ thỏa mãn $(r, s) = 1$ và $rs = t^2$ thì tồn tại $h, l \in \mathbb{Z}^+$ sao cho $r = l^2, s = h^2$.

**Định lý 1.** Bộ ba $(x, y, z)$ là bộ ba Pythagoras nguyên thủy với $x$ chẵn, $y$ lẻ khi và chỉ khi tồn tại $m > n > 0$ nguyên, $(m, n) = 1$, $m, n$ khác tính chẵn lẻ sao cho
$$x = 2mn, \quad y = m^2 - n^2, \quad z = m^2 + n^2.$$

**Hệ quả.** Mọi nghiệm nguyên dương của $x^2 + y^2 = z^2$ đều có dạng $x = 2kmn$, $y = k(m^2 - n^2)$, $z = k(m^2 + n^2)$ (hoặc hoán vị $x, y$) với $k, m, n \in \mathbb{Z}^+$, $m > n$, $(m, n) = 1$, $m, n$ khác tính chẵn lẻ.

## Các thí dụ và ứng dụng

**Thí dụ 1.** Chứng minh không tồn tại $x, y \in \mathbb{Z}^+$ sao cho $x^2 + y^2$ và $x^2 - y^2$ đều là số chính phương.

**Lời giải.** Giả sử tồn tại, chọn cặp $(x_0, y_0)$ có $x_0^2 + y_0^2$ nhỏ nhất với $x_0^2 + y_0^2 = z_0^2$ và $x_0^2 - y_0^2 = t_0^2$. Dễ thấy $(x_0, y_0) = 1$. Đặt $u = \dfrac{z_0 + t_0}{2}$, $v = \dfrac{z_0 - t_0}{2}$, ta có $(u, v) = 1$ và $u^2 + v^2 = x_0^2$. Theo Định lý 1, tồn tại $m > n > 0$ nguyên tố cùng nhau, khác tính chẵn lẻ sao cho $\{u, v\} = \{2mn, m^2 - n^2\}$. Từ $2y_0^2 = 4uv = 8mn(m^2 - n^2) \Rightarrow mn(m^2 - n^2) = k^2$. Theo Bổ đề 3, tồn tại $a, b, r, s$ sao cho $m = a^2, n = b^2, m - n = r^2, m + n = s^2$, tức $(a, b)$ cũng thỏa đề bài nhưng $a^2 + b^2 = m + n < x_0^2 + y_0^2$, mâu thuẫn (phương pháp lùi vô hạn của Fermat). *(Tương tự chứng minh $x^4 - y^4 = z^2$ vô nghiệm nguyên dương).*

**Thí dụ 2.** Chứng minh $x^4 + y^4 = z^2$ vô nghiệm nguyên dương.

**Lời giải.** Chọn nghiệm $(x_0, y_0, z_0)$ với $x_0^4 + y_0^4$ nhỏ nhất, suy ra $(x_0, y_0) = 1$. Với $y_0$ lẻ, theo Định lý 1: $x_0^2 = 2mn$, $y_0^2 = m^2 - n^2$, $z_0 = m^2 + n^2$. Khi đó $(m, n, y_0)$ lại là bộ ba nguyên thủy nên $n = 2ab, y_0 = a^2 - b^2, m = a^2 + b^2$, dẫn tới $x_0^2 = 4abm$. Do $a, b, m$ đôi một nguyên tố cùng nhau, suy ra $a = c^2, b = d^2, m = e^2$, tức $c^4 + d^4 = e^2$ với $c^4 + d^4 = m < x_0^4 + y_0^4$, mâu thuẫn.

**Thí dụ 3.** Không tồn tại tam giác vuông cạnh nguyên có diện tích là số chính phương.

**Lời giải.** Nếu $a^2 + b^2 = c^2$ và $ab = 2d^2$ thì $c^2 + (2d)^2 = (a + b)^2$ và $c^2 - (2d)^2 = (a - b)^2$, trái với Thí dụ 1.

**Thí dụ 4.** Giải phương trình nghiệm nguyên dương $x^{-2} + y^{-2} = z^{-2}$.

**Lời giải.** Viết lại $x^2 + y^2 = (xy/z)^2 = t^2$. Đặt $d = (x, y, t)$, $x = ad, y = bd, t = cd$ với $a^2 + b^2 = c^2$, $(a, b, c) = 1$. Từ $z = \dfrac{abd}{c} \in \mathbb{Z}^+ \Rightarrow c \mid d \Rightarrow d = kc$. Theo Định lý 1: $x = k(m^4 - n^4)$, $y = 2kmn(m^2 + n^2)$, $z = 2kmn(m^2 - n^2)$ (hoặc hoán vị $x, y$). *(Nhận xét: với nghiệm này thì $x^4 + y^4 + z^4 = (x^2 + y^2 - z^2)^2$ là số chính phương).*

**Thí dụ 5.** Tìm nghiệm nguyên dương của $x(x + 1) = 2y^4$.

**Lời giải.** Có nghiệm $(1, 1)$. Với $x > 1$, vì $(x, x + 1) = 1$ nên hoặc $(x = a^4, x + 1 = 2b^4) \Rightarrow b^8 - a^4 = (b^4 - 1)^2$ (vô nghiệm theo Thí dụ 1), hoặc $(x = 2a^4, x + 1 = b^4) \Rightarrow a^8 + b^4 = (a^4 + 1)^2$ (vô nghiệm theo Thí dụ 2). Đáp số: $(x, y) = (1, 1)$.

**Thí dụ 6.** Tìm nghiệm nguyên dương của $x(x^2 + 4) = y^2$.

**Lời giải.** Nếu $x$ lẻ thì $(x, x^2 + 4) = 1 \Rightarrow b^2 - x^2 = 4$ (vô nghiệm nguyên dương). Nếu $x = 2k$ ($k > 0$) thì $k(k^2 + 1) = 2y_1^2$. Chỉ có nhánh $k = a^2, k^2 + 1 = 2b^2 \Rightarrow b^4 - a^4 = (b^2 - 1)^2$ có nghiệm duy nhất $b = 1 \Rightarrow k = 1$, cho $(x, y) = (2, 4)$.

**Thí dụ 7 (Bulgaria 1998).** Tìm nghiệm nguyên dương của $x^2 + y^2 = 1997(x - y)$.

**Lời giải.** Nhân $2$ hai vế và biến đổi thành $(x + y)^2 + (1997 - x + y)^2 = 1997^2$. Vì $1997$ là số nguyên tố, quy về $a^2 + b^2 = 1997^2$ với $1997 = m^2 + n^2 \Rightarrow (m, n) = (34, 29)$, suy ra $\{a, b\} = \{1972, 315\}$, từ đó giải ra $(x, y)$.

**Thí dụ 8.** Chứng minh $x^2 + y^2 = (a^2 + b^2)z^2$ luôn có vô hạn nghiệm nguyên dương với mọi $a, b \in \mathbb{Z}^+$.

**Lời giải.** Đặt $x = au + bv$, $y = bu - av$, phương trình thành $u^2 + v^2 = z^2$. Chọn $u = k(m^2 - n^2)$, $v = 2kmn$, $z = k(m^2 + n^2)$ với $m/n$ đủ lớn để $x, y > 0$.

**Thí dụ 9 (Mathematical Excalibur).** Chứng minh $(xy)^2 = z^2(z^2 - x^2 - y^2)$ vô nghiệm nguyên dương.

**Lời giải.** Xem như phương trình trùng phương ẩn $z$, biệt thức phải là số chính phương: $(x^2 + y^2)^2 + 4x^2 y^2 = t^2$, trong khi $(x^2 + y^2)^2 - 4x^2 y^2 = (x^2 - y^2)^2$, mâu thuẫn Thí dụ 1.

**Thí dụ 10.** Giải phương trình nghiệm tự nhiên $x^4 + y^4 = 2z^2$.

**Lời giải.** Nghiệm hiển nhiên $x = y, z = x^2$. Nếu $x > y$, đặt $a = \dfrac{x^2 + y^2}{2}$, $b = \dfrac{x^2 - y^2}{2}$ thì $a^2 + b^2 = z^2$ và $a^2 - b^2 = (xy)^2$, mâu thuẫn Thí dụ 1.

**Thí dụ 11.** Tìm mọi số hữu tỉ $r$ để $r^2 + 2$ và $r^2 - 2$ đều là bình phương số hữu tỉ.

**Lời giải.** Viết $r = p/q$ với $(p, q) = 1$, được $p^2 + 2q^2 = x^2$, $p^2 - 2q^2 = y^2$. Suy ra $(2p)^2 = (x + y)^2 + (x - y)^2$ và $[2p(x - y)]^2 = (2q)^4 + (x - y)^4$, mâu thuẫn Thí dụ 2.

**Thí dụ 12.** Chứng minh tương đương giữa: (i) tồn tại $a, b, c, d, e, f, g \in \mathbb{Z}^+$ thỏa $a^2 + b^2 = e^2, b^2 + c^2 = f^2, a^2 + c^2 = g^2, a^2 + b^2 + c^2 = d^2$ (khối hộp Euler hoàn hảo); và (ii) tồn tại $x, y, z \in \mathbb{Q}, > 1$ thỏa $\left(\dfrac{x}{x^2 + 1}\right)^2 + \left(\dfrac{y}{y^2 + 1}\right)^2 = \left(\dfrac{z}{z^2 + 1}\right)^2$. *(Tham số hóa $a, b, c, d$ theo Định lý 1 rồi chia hai vế cho $d^2$, đặt $x = m_2/n_2, y = m_3/n_3, z = m_1/n_1$).*

**Thí dụ 13.** Giải phương trình nghiệm nguyên dương $x^4 - x^2 y^2 + y^4 = z^2$.

**Lời giải.** Nghiệm duy nhất là $x = y, z = x^2$. Nếu tồn tại nghiệm $x \neq y$, chọn nghiệm có tích $xy$ nhỏ nhất với $(x, y) = 1$:
- Nếu $xy$ chẵn (giả sử $y = 2y_0$): viết $(x^2 - y^2)^2 + (xy)^2 = z^2$, theo Định lý 1 và phân tích ước chung suy ra tồn tại nghiệm nhỏ hơn $x_1^4 - x_1^2 y_1^2 + y_1^4 = d^2$ với $x_1 y_1 < xy$, vô lí.
- Nếu $xy$ lẻ: dẫn về $m^4 - m^2 n^2 + n^4 = \left(\dfrac{x^2 + y^2}{2}\right)^2$ với $mn$ chẵn, mâu thuẫn trường hợp trên.

**Thí dụ 14 (Định lý Fermat).** Không tồn tại bốn số chính phương khác nhau lập thành cấp số cộng.

**Lời giải.** Giả sử $x^2 < y^2 < z^2 < w^2$ lập thành cấp số cộng. Đặt $u = xz, v = yw, r = \dfrac{xy + zw}{2}, s = \dfrac{xy - zw}{2}$, ta có $u^4 - u^2 v^2 + v^4 = (r^2 + s^2)^2$. Theo Thí dụ 13 suy ra $xz = yw$, vô lí vì $x^2 < y^2 < z^2 < w^2$ kéo theo $xz < yw$.
