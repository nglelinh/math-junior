---
layout: thtt_article
title: "Sai lầm ở đâu?: Đường tiệm cận!"
slug: 14-sai-lam-o-dau-duong-tiem-can
section: "Sai lầm ở đâu?"
author: "KIHIVI & Thân Văn Dự"
issue: 509
month: "11"
year: 2019
magazine_pages: "47"
pages: [49]
lang: vi
permalink: /thtt/509/14-sai-lam-o-dau-duong-tiem-can/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/509/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Mục Sai lầm ở đâu?">
</figure>

## GIẢI ĐÁP: MỘT CÁCH CHỨNG MINH BẤT ĐẲNG THỨC! *(Đề đăng trên TH&TT số 505, tháng 7 năm 2019)*

**Phân tích.** Từ $\dfrac{xy}{z} + \dfrac{yz}{x} + \dfrac{zx}{y} \ge x + y + z$, suy ra:

$$\frac{xy}{z}\sqrt{zx} + \frac{yz}{x}\sqrt{xy} + \frac{zx}{y}\sqrt{yz} \ge x\sqrt{zx} + y\sqrt{xy} + z\sqrt{yz}$$

là sai, ví dụ: $1 + 4 + 6 > 5 + 3 + 2$ nhưng $1 \cdot 7 + 4 \cdot 8 + 6 \cdot 3 < 5 \cdot 7 + 3 \cdot 8 + 2 \cdot 3$.

**Lời giải đúng.** Ta có: $x^3 + y^3 = (x + y)(x^2 + y^2 - xy) \ge xy(x + y) \Rightarrow \dfrac{x^3}{y} + y^2 \ge x^2 + xy$.

Tương tự: $\dfrac{y^3}{z} + z^2 \ge y^2 + yz;\; \dfrac{z^3}{x} + x^2 \ge z^2 + zx$. Do đó: $\dfrac{x^3}{y} + \dfrac{y^3}{z} + \dfrac{z^3}{x} \ge xy + yz + zx\; (1)$.

Theo bất đẳng thức Bunyakovsky, ta có:

$$\left(x\sqrt{zx} + y\sqrt{xy} + z\sqrt{yz}\right)^2 = \left(x\sqrt{\frac{zx}{yz}}\cdot\sqrt{yz} + y\sqrt{\frac{xy}{zx}}\cdot\sqrt{zx} + z\sqrt{\frac{yz}{xy}}\cdot\sqrt{xy}\right)^2$$

$$\le \left(\frac{x^3}{y} + \frac{y^3}{z} + \frac{z^3}{x}\right)(yz + zx + xy) \overset{\text{do (1)}}{\le} \left(\frac{x^3}{y} + \frac{y^3}{z} + \frac{z^3}{x}\right)^2.$$

Từ đây suy ra bất đẳng thức cần chứng minh.

*Nhận xét.* Rất tiếc là không có bạn nào phát hiện được sai lầm trong lời giải bài toán. (*KIHIVI*)

## ĐỀ RA KỲ NÀY: ĐƯỜNG TIỆM CẬN!

Trong giờ học ở lớp 12A về đường tiệm cận, Thầy giáo đưa bài toán.

**Bài toán.** *Tìm tất cả các giá trị của tham số $m$ để đồ thị hàm số $y = \dfrac{mx^3 - 2}{x^3 - 3x + 2}$ có hai đường tiệm cận đứng.*

Sau một hồi suy nghĩ, bạn *Ngọc Anh* giơ tay lên bảng làm.

**Đây là lời giải của bạn Ngọc Anh:**

Ta thấy số đường tiệm cận đứng của đồ thị hàm số $y = \dfrac{mx^3 - 2}{x^3 - 3x + 2}$ là số các số $x_0$ là nghiệm của phương trình $x^3 - 3x + 2 = 0$ nhưng không là nghiệm của phương trình $mx^3 - 2 = 0$. Ta có: $x^3 - 3x + 2 = 0 \Leftrightarrow \left[\begin{array}{l} x = 1 \\ x = -2. \end{array}\right.$

Đồ thị hàm số có hai đường tiệm cận đứng khi và chỉ khi $1$ và $-2$ không là nghiệm của phương trình $mx^3 - 2 = 0 \Leftrightarrow \begin{cases} m \cdot 1^3 - 2 \ne 0 \\ m \cdot (-2)^3 - 2 \ne 0 \end{cases} \Leftrightarrow \begin{cases} m \ne 2 \\ m \ne -\dfrac{1}{4}. \end{cases}$

Vậy với $m \ne 2$ và $m \ne -\dfrac{1}{4}$ đồ thị hàm số đã cho có hai đường tiệm cận đứng.

*Bạn có nhận xét gì về lời giải của bạn Ngọc Anh? Lời giải của bạn thế nào?*

*Thân Văn Dự (GV THPT Lạng Giang số 1, Yên Mỹ, Lạng Giang, Bắc Giang)*
