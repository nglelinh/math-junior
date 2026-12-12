---
layout: thtt_article
title: "Vài phương pháp giải phương trình nghiệm nguyên"
slug: "02-vai-phuong-phap-giai-phuong-trinh-nghiem-nguyen"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Công Sứ (GV ĐH Kĩ thuật mật mã Hà Nội)"
issue: 284
month: "02"
year: 2001
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/284/02-vai-phuong-phap-giai-phuong-trinh-nghiem-nguyen/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/284/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Giải phương trình vô định (tìm nghiệm nguyên của phương trình đại số hệ số nguyên) không có một thuật toán tổng quát mà đòi hỏi tư duy phân tích, đánh giá và đối chiếu hợp lí. Bài viết giới thiệu năm thủ pháp cơ bản thường gặp trong các bài toán tìm nghiệm nguyên ở bậc THCS.

## I. Hạn chế tập hợp chứa nghiệm dựa vào tính chia hết

Ý tưởng cốt lõi là đưa bài toán về xét một tập hữu hạn các ước số nguyên.

**Ví dụ 1.** *Tìm nghiệm nguyên dương của phương trình:*
$$xy - 2x - 3y + 1 = 0.$$

**Giải.** Biến đổi $xy - 3y = 2x - 1 \implies y(x - 3) = 2x - 1$. Thấy ngay $x = 3$ không thỏa mãn; với $x \ne 3$:
$$y = \frac{2x - 1}{x - 3} = 2 + \frac{5}{x - 3}.$$

Để $y \in \mathbb{Z}$ thì $x - 3$ phải là ước của $5$:
- $x - 3 = 1 \implies x = 4,\; y = 2 + 5 = 7$;
- $x - 3 = -1 \implies x = 2,\; y = 2 - 5 = -3$ (loại);
- $x - 3 = 5 \implies x = 8,\; y = 2 + 1 = 3$;
- $x - 3 = -5 \implies x = -2$ (loại).

Vậy phương trình có các nghiệm nguyên dương $(x, y) \in \{(4, 7),\; (8, 3)\}$.

**Ví dụ 2.** *Tìm nghiệm nguyên dương của phương trình:*
$$x^2 - y^2 = 1999.$$

**Giải.** Viết lại $(x - y)(x + y) = 1999$. Do $1999$ là số nguyên tố nên các ước nguyên của $1999$ chỉ là $\pm 1, \pm 1999$. Suy ra nghiệm nguyên dương duy nhất là $(x, y) = (1000, 999)$.

**Ví dụ 3.** *Giải phương trình nghiệm nguyên dương (với $p$ là số nguyên tố):*
$$\frac{1}{x} + \frac{1}{y} = \frac{1}{p}.$$

**Giải.** Quy đồng được $xy = px + py \implies (x - p)(y - p) = p^2$.

Vì $p$ nguyên tố nên các ước nguyên của $p^2$ là $\pm 1, \pm p, \pm p^2$. Kiểm tra từng trường hợp cho ta các nghiệm nguyên dương $(x, y)$ là $(p + 1, p + p^2)$, $(2p, 2p)$, và $(p + p^2, p + 1)$.

## II. Hạn chế tập hợp chứa nghiệm dựa vào điều kiện của các ẩn

**Ví dụ 4.** *Tìm nghiệm nguyên không âm của phương trình:*
$$\sqrt{x} + \sqrt{y} = \sqrt{50}.$$

**Giải.** Rõ ràng $0 \le x, y \le 50$. Từ $\sqrt{y} = \sqrt{50} - \sqrt{x}$, bình phương hai vế ta có:
$$y = 50 + x - 2\sqrt{50x} = 50 + x - 10\sqrt{2x}.$$

Vì $y$ nguyên nên $2x = 4k^2 \implies x = 2k^2$ ($k \in \mathbb{Z}$) với $2k^2 \le 50 \implies k^2 \le 25$, suy ra $k \in \{0, 1, 2, 3, 4, 5\}$. Thử lần lượt ta thu được các cặp nghiệm $(x, y)$ là: $(0, 50)$, $(2, 32)$, $(8, 18)$, $(18, 8)$, $(32, 2)$, $(50, 0)$.

**Ví dụ 5.** *Giải phương trình nghiệm nguyên dương:*
$$\frac{1}{x} + \frac{1}{y} = z.$$

**Giải.** Biến đổi thành $xyz = x + y$. Do vai trò đối xứng của $x$ và $y$, giả sử $x \le y$. Khi đó $xyz = x + y \le 2y \implies xz \le 2$.

Xét các khả năng $(x, z) \in \{(1, 1), (2, 1), (1, 2)\}$, suy ra nghiệm $(x, y, z)$ là $(2, 2, 1)$ và $(1, 1, 2)$.

## III. Hạn chế tập hợp chứa nghiệm bằng cách sắp thứ tự chúng

Khi vai trò các ẩn như nhau, ta sắp thứ tự chúng rồi đánh giá lần lượt từng ẩn.

**Ví dụ 6.** *Giải phương trình nghiệm nguyên dương:*
$$\frac{1}{x} + \frac{1}{y} + \frac{1}{z} = 1.$$

**Giải.** Giả sử $1 \le x \le y \le z$. Xét các giá trị của $x$:
- Nếu $x = 1 \implies \dfrac{1}{y} + \dfrac{1}{z} = 0$: vô nghiệm.
- Nếu $x = 2 \implies \dfrac{1}{y} + \dfrac{1}{z} = \dfrac{1}{2} \implies (y - 2)(z - 2) = 4$. Vì $0 \le y - 2 \le z - 2$ và các ước dương của $4$ là $1, 2, 4$ nên được $(x, y, z) = (2, 3, 6)$ và $(2, 4, 4)$.
- Nếu $x = 3 \implies \dfrac{1}{y} + \dfrac{1}{z} = \dfrac{2}{3}$. Khi $y = 3$ thì $z = 3$; nếu $y \ge 4$ thì $\dfrac{1}{y} + \dfrac{1}{z} \le \dfrac{1}{4} + \dfrac{1}{4} = \dfrac{1}{2} < \dfrac{2}{3}$ (vô nghiệm).
- Nếu $x \ge 4 \implies \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} \le \dfrac{3}{4} < 1$ (vô nghiệm).

Hoán vị các ẩn, tập nghiệm $(x, y, z)$ gồm: $(2, 3, 6)$, $(2, 6, 3)$, $(3, 2, 6)$, $(3, 6, 2)$, $(6, 2, 3)$, $(6, 3, 2)$, $(2, 4, 4)$, $(4, 2, 4)$, $(4, 4, 2)$, và $(3, 3, 3)$.

**Ví dụ 7.** *Tìm nghiệm nguyên dương của phương trình:*
$$x^2 + y^2 + z^2 + xyz = 20.$$

**Giải.** Giả sử $1 \le x \le y \le z$. Ta có $20 = x^2 + y^2 + z^2 + xyz \ge 3x^2 + x^3 \ge 4x^2 \implies x^2 \le 5 \implies x \in \{1, 2\}$.
- Với $x = 1 \implies y^2 + z^2 + yz = 19 \implies 3y^2 \le 19 \implies y \le 2$. Nếu $y = 1$ thì $z(z + 1) = 18$ (vô nghiệm); nếu $y = 2$ thì $z^2 + 2z - 15 = 0 \implies z = 3$, được nghiệm $(1, 2, 3)$.
- Với $x = 2 \implies y^2 + z^2 + 2yz = 16 \implies 4y^2 \le 16 \implies y \le 2$. Với $y = 2$ có $z^2 + 4z = 12 \implies z = 2$, được nghiệm $(2, 2, 2)$.

Hoán vị $x, y, z$ cho ta $7$ nghiệm: $(1, 2, 3)$, $(1, 3, 2)$, $(2, 1, 3)$, $(2, 3, 1)$, $(3, 2, 1)$, $(3, 1, 2)$, và $(2, 2, 2)$.

## IV. Giản ước cho ước số chung

**Ví dụ 8.** *Tìm nghiệm nguyên dương của phương trình:*
$$x^4 + 4y^4 = 2(z^4 + 4t^4).$$

**Giải.** Giả sử $(x_0, y_0, z_0, t_0)$ là một nghiệm nguyên dương và $d = \gcd(x_0, y_0, z_0, t_0)$. Đặt $x_0 = d x_1$, $y_0 = d y_1$, $z_0 = d z_1$, $t_0 = d t_1$ với $\gcd(x_1, y_1, z_1, t_1) = 1$. Phương trình trở thành:
$$x_1^4 + 4y_1^4 = 2(z_1^4 + 4t_1^4).$$

Vì vế phải chẵn và $4y_1^4$ chẵn nên $x_1$ chẵn; đặt $x_1 = 2x_2$, thay vào rút gọn cho $2$ được $2(4x_2^4 + y_1^4) = z_1^4 + 4t_1^4$.

Lập luận tương tự ta suy ra $z_1 = 2z_2$, rồi tiếp tục hai bước nữa thu được $y_1 = 2y_2$, $t_1 = 2t_2$. Như vậy $x_1, y_1, z_1, t_1$ cùng chia hết cho $2$, mâu thuẫn với giả thiết nguyên tố cùng nhau. Phương trình vô nghiệm nguyên dương.

**Ví dụ 8b.** *Tìm nghiệm nguyên của hệ phương trình:*
$$\begin{cases}
2x^3 - 7x^2 + 8x - 2 = y \\
2y^3 - 7y^2 + 8y - 2 = z \\
2z^3 - 7z^2 + 8z - 2 = x.
\end{cases}$$
*(Xem lời giải bài T1/266 trên THTT số 270, 12/1999.)*

## V. Đưa về trường hợp riêng

**Ví dụ 9.** *Tìm nghiệm nguyên không âm của phương trình:*
$$\underbrace{\sqrt{x + \sqrt{x + \dots + \sqrt{x}}}}_{n \text{ dấu căn}} = y.$$

**Giải.** Dễ thấy $(x, y) = (0, 0)$ là nghiệm. Xét các trường hợp:
- Nếu $n = 1$: $\sqrt{x} = y \implies x = y^2$, nghiệm là $(t^2, t)$ với $t \in \mathbb{N}$.
- Nếu $n = 2$: $\sqrt{x + \sqrt{x}} = y \implies \sqrt{x} = y^2 - x \in \mathbb{N}$. Đặt $\sqrt{x} = t \in \mathbb{N}$, ta có $t(t + 1) = y^2$. Với $t > 0$ thì $t^2 < t(t + 1) < (t + 1)^2$, vô lí. Vậy chỉ có nghiệm $(0, 0)$.
- Nếu $n \ge 3$: bình phương hai vế được $\sqrt{x + \dots + \sqrt{x}} = y^2 - x$ ($n - 1$ dấu căn). Đặt $y_1 = y^2 - x \in \mathbb{N}$ và lặp lại $n - 2$ lần dẫn về $\sqrt{x + \sqrt{x}} = y_{n-2}^2 - x$, tức trường hợp $n = 2$. Do đó phương trình chỉ có nghiệm duy nhất $(0, 0)$.
