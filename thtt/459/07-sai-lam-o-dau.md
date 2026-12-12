---
layout: thtt_article
title: "Giải đáp «Lời giải mang đậm chất kỹ thuật?» & «Kết quả đã đúng chưa?»"
slug: "07-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Hoàng Chi, Vũ Nguyên Duy"
issue: 459
month: "09"
year: 2015
magazine_pages: "14"
pages: "14"
lang: vi
permalink: /thtt/459/07-sai-lam-o-dau/
---

## GIẢI ĐÁP: LỜI GIẢI MANG ĐẬM CHẤT KỸ THUẬT?

*(Đề đăng trên TH&amp;TT số 455, tháng 5 năm 2015)*

Lời giải của Long đã sai ở chỗ: Với BĐT $d(A; (\alpha)) \le 9\sqrt{3}$, dấu "$=$" xảy ra khi $a = b = c$. Kết hợp với đẳng thức $2a + b + 2c = 0$ suy ra $a = b = c = 0$, mâu thuẫn với giả thiết $a^2 + b^2 + c^2 > 0$.

**Lời giải đúng là:**

Ta có vectơ chỉ phương của $d$ là $\vec{u} = (2; 1; 2)$.

Lấy $M(1; 0; 2) \in d$ và gọi $\vec{n} = (a; b; c)$ ($a^2 + b^2 + c^2 > 0$) là vectơ pháp tuyến của $(\alpha)$.

Do mp $(\alpha)$ chứa đường thẳng $d$, nên ta có $M(1; 0; 2) \in (\alpha)$ và $\vec{n} \perp \vec{u}$. Do đó phương trình mp $(\alpha)$ là:

$$ax + by + cz - a - 2c = 0 \tag{1}$$

và $2a + b + 2c = 0$.

Từ $2a + b + 2c = 0 \Rightarrow b = -2(a + c)$, khi đó

$$d(A; (\alpha)) = \frac{|a + 5b + c|}{\sqrt{a^2 + b^2 + c^2}} = \frac{9|a + c|}{\sqrt{a^2 + 4(a + c)^2 + c^2}} = \frac{9|a + c|}{\sqrt{5(a + c)^2 - 2ac}}.$$

Ta có $(a + c)^2 \ge 4ac,\; \forall a, c \Rightarrow$

$$d(A; (\alpha)) \le \frac{9|a + c|}{\sqrt{5(a + c)^2 - \dfrac{(a + c)^2}{2}}} \le 3\sqrt{2}.$$

Dấu "$=$" xảy ra khi $a = c$, mà $a^2 + b^2 + c^2 > 0$ nên $a = c = -\dfrac{b}{4} \ne 0$. Khi đó chia hai vế PT (1) cho $-\dfrac{b}{4}$ ta được phương trình mp $(\alpha)$ là:

$$x - 4y + z - 3 = 0. \quad \blacksquare$$

*Nhận xét:* Có hai bạn có đáp án đúng là: **Hà Nội:** Đinh Vân Anh (12A1, THPT Hồ Xuân Hương); **Nghệ An:** Hồ Thanh Tùng (12C1, THPT Kim Liên, Nam Đàn).

*HOÀNG CHI (Hà Nội)*

## KẾT QUẢ ĐÃ ĐÚNG CHƯA?

Trong một giờ học, Thầy giáo ra một bài toán:

*Cho các số thực $x, y$ thỏa mãn: $x^2 + y^2 - xy = 1$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $A = x^4 + y^4 - x^2y^2$.*

Một học sinh đã giải bài toán trên như sau:

Ta có:

$$A = (x^2 + y^2)^2 - 3x^2y^2 = (1 + xy)^2 - 3x^2y^2 = -2x^2y^2 + 2xy + 1, \quad \text{với } -1 \le xy \le 1.$$

Xét hàm số $f(t) = -2t^2 + 2t + 1,\; t \in [-1; 1]$. Hàm $f(t)$ liên tục trên đoạn $[-1; 1]$ nên đạt giá trị lớn nhất, giá trị nhỏ nhất trên đoạn này. Đồ thị của hàm $f(t)$ là parabol quay bề lõm xuống phía dưới, có hoành độ đỉnh

$$x = -\frac{2}{2 \cdot (-2)} = \frac{1}{2} \in [-1; 1].$$

Do đó: $\max A = \max_{t \in [-1; 1]} f(t) = f\left(\dfrac{1}{2}\right) = \dfrac{3}{2}$ và $\min A = \min_{t \in [-1; 1]} f(t) = \min\{f(-1); f(1)\} = \min\{-3; 1\} = -3$.

Bạn học sinh trên đã làm đúng chưa? Cách giải của bạn như thế nào?

*VŨ NGUYÊN DUY (GV THPT chuyên Huỳnh Mẫn Đạt, Kiên Giang)*
