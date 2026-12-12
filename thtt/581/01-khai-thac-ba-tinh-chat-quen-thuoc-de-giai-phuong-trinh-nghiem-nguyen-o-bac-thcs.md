---
layout: thtt_article
title: "Khai thác ba tính chất quen thuộc để giải phương trình nghiệm nguyên ở bậc THCS"
slug: "khai-thac-ba-tinh-chat-quen-thuoc-de-giai-phuong-trinh-nghiem-nguyen-o-bac-thcs"
section: "Dành cho Trung học Cơ sở"
author: "Bùi Minh Trung (GV THCS Nguyễn Văn Công, Vĩnh Long)"
issue: 581
month: 11
year: 2025
magazine_pages: "1–5"
pages: "1–5"
lang: vi
permalink: /thtt/581/khai-thac-ba-tinh-chat-quen-thuoc-de-giai-phuong-trinh-nghiem-nguyen-o-bac-thcs/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Phương trình nghiệm nguyên là bài toán số học hay và thường xuyên xuất hiện trong các đề thi HSG Toán THCS và đề thi vào chuyên Toán các tỉnh. Sau đây tác giả xin giới thiệu ba tính chất quen thuộc dùng để giải các phương trình nghiệm nguyên xuất hiện trong các đề thi HSG cấp THCS một số tỉnh trước khi sáp nhập.

- **Sử dụng tính chất bất đẳng thức:** dùng để đánh giá miền nghiệm của các biến, nếu số giá trị mà biến số có thể nhận không nhiều thì có thể dùng phương pháp thử trực tiếp để kiểm tra kết quả.
- **Sử dụng tính chất phương trình tích:** biến đổi phương trình nghiệm nguyên về dạng $$f(x,y,z)\cdot g(x,y,z)\cdot h(x,y,z) = a$$ với $$f, g, h$$ là các biểu thức chứa biến và $$a$$ là hằng số.
- **Sử dụng tính chất số học:** khi giải phương trình nghiệm nguyên cần vận dụng linh hoạt các tính chất số học như: chia hết, đồng dư, số chính phương, số nguyên tố, ...

**Thí dụ 1 (Đề HSG Toán tỉnh Bến Tre, năm học 2024 – 2025).** *Tìm các số nguyên dương $$x, y, z$$ thoả mãn:*

$$x^3 - (x+y+z)^2 = (y+z)^3 + 34.$$

**Lời giải.** Đặt $$t = y + z$$ (với $$t \in \mathbb{Z}, t \ge 2$$). Phương trình có thể viết lại thành:

$$\begin{aligned}
x^3 - t^3 &= 34 + (x+t)^2 \\
\Leftrightarrow (x-t)(x^2+xt+t^2) &= 34 + (x^2+2xt+t^2) \quad (*) \\
\Leftrightarrow (x^2+xt+t^2)(x-t-1) &= 34 + xt \quad (1).
\end{aligned}$$

Vì $$x^2+xt+t^2 > 0$$ và $$34+xt > 0$$ nên $$x-t-1 > 0$$ hay $$x-t \ge 2$$. Từ $$(*)$$ suy ra:

$$2(x^2+xt+t^2) \le 34 + (x^2+2xt+t^2) \quad \text{hay} \quad x^2+t^2 \le 34.$$

Khi đó $$x^2 \le 34$$, mà $$x-t \ge 2$$ nên $$x \ge 2+t \ge 4$$, suy ra $$x \in \{4; 5\}$$.

- Với $$x=4$$ thì $$t=2$$ (vì $$t \le x-2 = 2$$), thay vào $$(1)$$ không thoả mãn phương trình.
- Với $$x=5$$ thì $$t=3$$ (vì $$t \le x-2 = 3$$ và $$x-t-1 > 0$$), thay vào $$(1)$$ thoả mãn phương trình. Khi $$t=3$$ thì $$y+z=3$$ suy ra $$(y;z) \in \{(1;2); (2;1)\}$$.

Vậy $$(x;y;z) \in \{(5;1;2); (5;2;1)\}$$.

**Thí dụ 2 (Đề HSG Toán tỉnh Bình Dương, năm học 2024 – 2025).** *Tìm nghiệm nguyên của phương trình:* $$x^2 + 2y^2 + 2xy + 3y - 4 = 0$$.

**Lời giải.** Phương trình đã cho có thể viết lại thành:

$$(x+y)^2 + (y+4)(y-1) = 0.$$

Vì $$(x+y)^2 \ge 0$$ nên cần có $$(y+4)(y-1) \le 0$$. Suy ra $$-4 \le y \le 1$$ hay $$y \in \{-4; -3; -2; -1; 0; 1\}$$. Thay các giá trị của $$y$$ vào phương trình ta được:

| $$y$$ | $$-4$$ | $$-3$$ | $$-2$$ | $$-1$$ | $$0$$ | $$1$$ |
|---|---|---|---|---|---|---|
| $$x$$ | $$4$$ | $$5$$ và $$1$$ | Loại | Loại | $$2$$ và $$-2$$ | $$-1$$ |

Vậy $$(x;y) \in \{(4;-4); (5;-3); (1;-3); (2;0); (-2;0); (-1;1)\}$$.

**Thí dụ 3 (Đề HSG Toán tỉnh Bình Phước, năm học 2024 – 2025).** *Giải phương trình nghiệm nguyên:* $$4x^2 + 8x - 2 = 6xy + 9y$$.

**Lời giải.** Phương trình đã cho có thể viết lại thành:

$$(4x^2+12x+9) - (4x+6) - 5 = 3y(2x+3) \Leftrightarrow (2x-3y+1)(2x+3) = 5.$$

- Trường hợp 1: $$\begin{cases} 2x-3y+1=1 \\ 2x+3=5 \end{cases}$$, suy ra $$(x;y) = \left(1; \dfrac{2}{3}\right)$$ (loại).
- Trường hợp 2: $$\begin{cases} 2x-3y+1=5 \\ 2x+3=1 \end{cases}$$, suy ra $$(x;y) = (-1; -2)$$.
- Trường hợp 3: $$\begin{cases} 2x-3y+1=-5 \\ 2x+3=-1 \end{cases}$$, suy ra $$(x;y) = \left(-2; \dfrac{2}{3}\right)$$ (loại).
- Trường hợp 4: $$\begin{cases} 2x-3y+1=-1 \\ 2x+3=-5 \end{cases}$$, suy ra $$(x;y) = (-4; -2)$$.

Vậy $$(x;y) \in \{(-1;-2); (-4;-2)\}$$.

**Thí dụ 4 (Đề HSG Toán tỉnh Gia Lai, năm học 2024 – 2025).** *Giải phương trình nghiệm nguyên:* $$3y^2 - 3^{x+1} = 513$$.

**Lời giải.** Phương trình đã cho có thể viết lại thành:

$$y^2 = 171 + 3^x = 9(3^{x-2} + 19) \quad \text{với } x \ge 2.$$

Ta có $$y^2, 9$$ là số chính phương nên $$3^{x-2} + 19$$ phải là số chính phương.

- Nếu $$x-2 = 2k+1$$ là số lẻ thì $$3^{x-2}+19 = (3^{2k+1}+1) + 18$$ chia hết cho $$2$$ nhưng không chia hết cho $$4$$ nên không là số chính phương.
- Nếu $$x-2 = 2k$$ là số chẵn thì $$3^{x-2}+19 = 3^{2k}+19 = t^2$$. Suy ra $$(t - 3^k)(t + 3^k) = 19$$. Mà $$19$$ là số nguyên tố, $$t - 3^k < t + 3^k$$ nên $$\begin{cases} t - 3^k = 1 \\ t + 3^k = 19 \end{cases}$$, suy ra $$\begin{cases} t = 10 \\ k = 2 \end{cases}$$.

Vậy $$(x;y) = (6; 30)$$ (hoặc $$(6; -30)$$).

**Thí dụ 5 (Đề HSG Toán tỉnh Hà Giang, năm học 2024 – 2025).** *Tìm nghiệm nguyên của phương trình* $$2x^3 + x^2 + 4xy - 4x + 2y - 6 = 0$$.

**Lời giải.** Phương trình đã cho có thể viết thành:

$$(2x^3+x^2) + (4xy+2y) - (4x+2) - 4 = 0 \Leftrightarrow (2x+1)(x^2+2y-2) = 4.$$

Vì $$2x+1$$ là số lẻ nên ta chỉ xét một số trường hợp sau:

- Trường hợp 1: $$\begin{cases} 2x+1 = 1 \\ x^2+2y-2 = 4 \end{cases}$$, suy ra $$(x;y) = (0; 3)$$ (thoả mãn).
- Trường hợp 2: $$\begin{cases} 2x+1 = -1 \\ x^2+2y-2 = -4 \end{cases}$$, suy ra $$(x;y) = \left(-1; \dfrac{-3}{2}\right)$$ (loại).

Vậy $$(x;y) = (0; 3)$$.

**Thí dụ 6 (Đề HSG Toán Thành phố Hà Nội, năm học 2024 – 2025).** *Tìm các số nguyên dương $$x; y$$ thoả mãn* $$4x^3 = y^3(x+y+2)$$.

**Lời giải.** Phương trình đã cho có thể viết thành:

$$\left(\frac{2x}{y}\right)^3 = 2(x+y+2).$$

Đặt $$\dfrac{2x}{y} = k \in \mathbb{N}^*$$, suy ra $$2x = ky$$ và $$k^3 = yk + 2y + 4$$. Khi đó:

$$\begin{aligned}
y(k+2) &= k^3 - 4 = k^3 + 8 - 12 = (k+2)(k^2-2k+4) - 12 \\
\Rightarrow (k+2)(k^2-2k+4-y) &= 12.
\end{aligned}$$

Mà $$k+2 \ge 3$$ nên $$k+2 \in \{3; 4; 6; 12\}$$. Thay các giá trị $$k$$ vào phương trình ta tìm được:

$$(x;y) \in \{(1;1); (20;10); (415;83)\}.$$

**Thí dụ 7 (Đề HSG Toán tỉnh Hải Dương, năm học 2024 – 2025).** *Tìm tất cả các cặp số nguyên $$(x;y)$$ thoả mãn* $$x^4 + y^4 = 20y + 2x^2y^2 + 1$$.

**Lời giải.** Phương trình đã cho có thể viết thành:

$$20y + 1 = (x^2 - y^2)^2 \ge 0.$$

Suy ra $$y \ge 0$$ và $$20y+1$$ là số chính phương lẻ. Xét $$x, y > 0$$ (vì phương trình có số mũ chẵn của $$x$$ nên $$x$$ và $$-x$$ đều là nghiệm), khi đó ta có:

$$(2xy)^2 < (x^2+y^2)^2 = 4x^2y^2 + 20y + 1 < 4x^2y^2 + 20xy + 25 = (2xy+5)^2.$$

- Xét $$4x^2y^2 + 20y + 1 = (2xy+1)^2$$, suy ra $$20y = 4xy$$ hay $$y = 0$$ hoặc $$x = 5$$.
  - Với $$y=0$$ ta được $$x=1; x=-1$$.
  - Với $$x=5$$ ta được $$y^4 - 50y^2 - 20y + 624 = 0$$, suy ra $$y=4; y=6$$.
- Xét $$4x^2y^2 + 20y + 1 = (2xy+3)^2$$, suy ra $$20y+1 = 12xy+9$$ hay $$y(5-3x) = 2$$. Suy ra $$y \in \{1; 2\}$$ ($$y$$ thuộc tập hợp các ước của $$2$$ và $$y>0$$). Thay $$y=1; y=2$$ vào phương trình đều không thoả mãn.

Vậy $$(x;y) \in \{(1;0); (-1;0); (5;4); (5;6); (-5;4); (-5;6)\}$$.

**Thí dụ 8 (Đề HSG Toán tỉnh Hưng Yên, năm học 2024 – 2025).** *Tìm tất cả các cặp số nguyên $$(x;y)$$ thoả mãn phương trình:*

$$x^2y^2 - 4xy^2 - 2x^3 + 5x^2 + 4y^2 + 4x - 32 = 0.$$

**Lời giải.** Phương trình đã cho có thể viết thành:

$$y^2(x^2 - 4x + 4) = 2x^3 - 5x^2 - 4x + 32.$$

Xét $$x = 2$$, thì $$2\cdot 2^3 - 5\cdot 2^2 - 4\cdot 2 + 32 = 0$$ hay $$20 = 0$$ (vô lí) nên $$x=2$$ không thoả mãn phương trình.

Xét $$x \ne 2$$, ta có:

$$y^2 = \frac{2x^3 - 5x^2 - 4x + 32}{x^2 - 4x + 4} = 2x + 3 + \frac{20}{(x-2)^2} \quad (1).$$

Khi đó $$(x-2)^2$$ là số chính phương và là ước của $$20$$.

- Trường hợp 1: $$(x-2)^2 = 1$$, suy ra $$x=3$$ hoặc $$x=1$$. Với $$x=3$$ thì $$y^2=29$$ (loại). Với $$x=1$$ thì $$y=5$$ hoặc $$y=-5$$.
- Trường hợp 2: $$(x-2)^2 = 4$$, suy ra $$x=4$$ hoặc $$x=0$$. Với $$x=0$$ thì $$y^2=8$$ (loại). Với $$x=4$$ thì $$y=4$$ hoặc $$y=-4$$.

Vậy $$(x;y) \in \{(1;5); (1;-5); (4;4); (4;-4)\}$$.

**Thí dụ 9 (Đề HSG Toán tỉnh Lai Châu, năm học 2024 – 2025).** *Tìm nghiệm nguyên của phương trình* $$(x^2+y)(y^2+x) = (x-y)^3$$.

**Lời giải.** Phương trình đã cho có thể viết lại thành:

$$x^2y^2 + 2y^3 + xy + 3xy(x-y) = 0 \Leftrightarrow y\left[2y^2 + (x^2-3x)y + (x+3x^2)\right] = 0.$$

Xét $$y=0$$ suy ra $$x \in \mathbb{Z}$$ tuỳ ý. Xét $$y \ne 0$$ suy ra:

$$2y^2 + (x^2-3x)y + (x+3x^2) = 0 \quad (1).$$

Xem đây là phương trình bậc hai ẩn $$y$$, khi đó ta có $$\Delta = (x+1)^2 x(x-8)$$. Để $$(1)$$ có nghiệm thì $$\Delta$$ phải là số chính phương hay $$x(x-8) = a^2$$ ($$a \in \mathbb{Z}$$). Suy ra:

$$(x-4-a)(x-4+a) = 16$$

và $$(x-4-a); (x-4+a)$$ cùng tính chẵn, lẻ:

| $$x-4+a$$ | $$-8$$ | $$-4$$ | $$2$$ | $$4$$ |
|---|---|---|---|---|
| $$x-4-a$$ | $$-2$$ | $$-4$$ | $$8$$ | $$4$$ |
| $$x-4$$ | $$-5$$ | $$-4$$ | $$5$$ | $$4$$ |
| $$x$$ | $$-1$$ | $$0$$ | $$9$$ | $$8$$ |

Thay lần lượt $$x$$ vào phương trình ta tìm được các giá trị $$y$$. Vậy:

$$(x;y) \in \{(9;-6); (9;-21); (8;-10); (-1;-1); (t;0)\} \quad \text{với } t \in \mathbb{Z}.$$

**Thí dụ 10 (Đề HSG Toán tỉnh Long An, năm học 2024 – 2025).** *Tìm tất cả các cặp số nguyên $$(x;y)$$ thoả mãn* $$2y^2x + x + y + 1 = x^2 + 2y^2 + xy$$.

**Lời giải.** Phương trình đã cho có thể viết lại thành:

$$(2y^2x - 2y^2) + (x - x^2) + (y - xy) + 1 = 0 \Leftrightarrow (x-1)(2y^2 - x - y) = -1.$$

- Trường hợp 1: $$\begin{cases} x-1 = 1 \\ 2y^2-x-y = -1 \end{cases}$$, suy ra $$(x;y) = (2;1)$$.
- Trường hợp 2: $$\begin{cases} x-1 = -1 \\ 2y^2-x-y = 1 \end{cases}$$, suy ra $$(x;y) = (0;1)$$.

Vậy $$(x;y) \in \{(2;1); (0;1)\}$$.

**Thí dụ 11 (Trích đề HSG Toán 9 tỉnh Phú Thọ, năm học 2024 – 2025).** *Tìm tất cả các cặp số nguyên $$(x;y)$$ thoả mãn* $$x^3 - y^3 + y^2 + y = 2$$.

**Lời giải.** Phương trình có thể viết lại thành:

$$x^3 = y^3 - (y^2 + y - 2).$$

- Với $$y^2+y-2 > 0$$, khi đó $$x^3 = y^3 - (y^2+y-2) < y^3$$, đồng thời:

$$x^3 - (y-1)^3 = 2y^2 - 4y + 3 = 2(y-1)^2 + 1 > 0 \Rightarrow x^3 > (y-1)^3.$$

Do đó $$(y-1)^3 < x^3 < y^3$$ (vô lí).

- Với $$y^2+y-2 \le 0$$, khi đó $$(y+2)(y-1) \le 0$$ hay $$-2 \le y \le 1$$:

| $$y$$ | $$-2$$ | $$-1$$ | $$0$$ | $$1$$ |
|---|---|---|---|---|
| $$x$$ | $$-2$$ | $$1$$ | $$\sqrt[3]{2}$$ (loại) | $$1$$ |

Vậy $$(x;y) \in \{(1;1); (1;-1); (-2;-2)\}$$.

**Thí dụ 12 (Trích đề HSG Toán 9 tỉnh Quảng Nam, năm học 2024 – 2025).** *Tìm hai số nguyên $$x; y$$ khác $$0$$, có ước chung lớn nhất bằng $$1$$ và thoả mãn* $$x^2 + x = y^3 + y^2$$.

**Lời giải.** Phương trình có thể viết lại thành:

$$x(x+1) = y^2(y+1) \quad (1).$$

Ta có $$x(x+1) \vdots y^2$$, suy ra $$x+1 \vdots y^2$$ (vì $$(x;y) = 1$$ nên $$(x;y^2) = 1$$). Do đó $$x+1 = ky^2$$ ($$k \in \mathbb{Z}$$). Thay vào $$(1)$$:

$$k^2y^2 = k + y + 1 \quad (2).$$

- Với $$k = 0$$, suy ra $$x = -1; y = -1$$ (thoả mãn $$(1)$$).
- Với $$k \ne 0$$, từ $$(2)$$ suy ra:

$$1 = \frac{1}{ky^2} + \frac{1}{k^2y} + \frac{1}{k^2y^2}.$$

  - Với $$\lvert ky\rvert  = 1$$, từ $$(2)$$ ta được $$k+y = 0$$. Suy ra $$\begin{cases} k=-1 \\ y=1 \end{cases}$$ hoặc $$\begin{cases} k=1 \\ y=-1 \end{cases}$$. Ta được $$\begin{cases} x=-2 \\ y=1 \end{cases}$$ (thoả mãn) hoặc $$\begin{cases} x=0 \\ y=-1 \end{cases}$$ (loại).
  - Với $$\lvert ky\rvert  = 2$$, từ $$(2)$$ ta được $$k+y = 3$$. Suy ra $$\begin{cases} k=1 \\ y=2 \end{cases}$$ hoặc $$\begin{cases} k=2 \\ y=1 \end{cases}$$. Ta được $$\begin{cases} x=3 \\ y=2 \end{cases}$$ (thoả mãn) hoặc $$\begin{cases} x=1 \\ y=1 \end{cases}$$ (thoả mãn).
  - Với $$\lvert ky\rvert  \ge 3$$, ta được $$1 = \dfrac{1}{ky^2} + \dfrac{1}{k^2y} + \dfrac{1}{k^2y^2} \le \dfrac{1}{3} + \dfrac{1}{3} + \dfrac{1}{9} < 1$$ (vô lí).

Vậy $$(x;y) \in \{(-2;1); (-1;-1); (1;1); (3;2)\}$$.

**Thí dụ 13 (Trích đề HSG Toán 9 tỉnh Sóc Trăng, năm học 2024 – 2025).** *Tìm tất cả các số nguyên $$x; y$$ thoả mãn:*

$$x(x+2)(2x+1)(2x+5) = y^2.$$

**Lời giải.** Phương trình đã cho có thể viết lại thành $$(2x^2+5x)(2x^2+5x+2) = y^2$$. Đặt $$t = 2x^2+5x$$ ta được $$t(t+2) = y^2$$ hay $$(t+1)^2 - y^2 = 1$$, suy ra $$(t+1+y)(t+1-y) = 1$$.

| $$t+1+y$$ | $$t+1-y$$ | $$y$$ | $$t$$ | $$x$$ |
|---|---|---|---|---|
| $$1$$ | $$1$$ | $$0$$ | $$0$$ | $$x=0;\; x=\dfrac{-5}{2}$$ |
| $$-1$$ | $$-1$$ | $$0$$ | $$-2$$ | $$x=-2;\; x=\dfrac{-1}{2}$$ |

Vậy $$(x;y) \in \{(0;0); (-2;0)\}$$.

**Thí dụ 14 (Trích đề HSG Toán 9 tỉnh Sơn La, năm học 2024 – 2025).** *Tìm tất cả các cặp số nguyên $$(x;y)$$ thoả mãn phương trình:* $$8x^2 - 3xy - 5y = 25$$.

**Lời giải.** Phương trình đã cho có thể viết lại thành $$y(3x+5) = 8x^2 - 25$$. Vì $$x \in \mathbb{Z}$$ nên $$3x+5 \ne 0$$, khi đó:

$$y = \frac{8x^2 - 25}{3x+5} \Rightarrow 9y = \frac{72x^2 - 225}{3x+5} = 24x - 40 - \frac{25}{3x+5}.$$

Để $$x, y$$ nguyên thì $$3x+5 \in \text{Ư}(25) = \{-25; -5; -1; 1; 5; 25\}$$. Suy ra $$x \in \{-10; -2; 0\}$$, thay vào phương trình ta tìm được $$y$$ tương ứng.

Vậy $$(x;y) \in \{(-10;-31); (-2;-7); (0;-5)\}$$.

**Thí dụ 15 (Trích đề HSG Toán 9 tỉnh Tây Ninh, năm học 2024 – 2025).** *Tìm tất cả các cặp nghiệm nguyên thoả mãn phương trình sau:* $$2x^2 - yx + 3x + y - 4 = 0$$.

**Lời giải.** Phương trình đã cho có thể viết lại thành $$(x-1)y = 2x^2 + 3x - 4$$. Với $$x=1$$ ta được $$0 = -4$$ (vô lí). Với $$x \ne 1$$ ta được:

$$y = \frac{2x^2+3x-4}{x-1} = 2x + 5 + \frac{1}{x-1}.$$

Để phương trình có nghiệm nguyên thì $$x-1 \in \{-1; 1\}$$, suy ra $$x \in \{0; 2\}$$. Khi $$x=0$$ thì $$y=4$$; khi $$x=2$$ thì $$y=10$$.

Vậy $$(x;y) \in \{(0;4); (2;10)\}$$.

**Thí dụ 16 (Trích đề HSG Toán 9 tỉnh Thanh Hóa, năm học 2024 – 2025).** *Tìm các nghiệm nguyên của phương trình:* $$(2x-y-2)^2 = 7(x - 2y - y^2 - 1)$$.

**Lời giải.** Phương trình đã cho có thể viết lại thành:

$$2(2x-y-2)^2 = 7(2x-y-2 - 2y^2 - 3y) \Leftrightarrow 2(2x-y-2)^2 = 7(2x-y-2) - 7(2y^2+3y).$$

Đặt $$t = 2x - y - 2$$ ($$t \in \mathbb{Z}$$), ta được:

$$\begin{aligned}
2t^2 - 7t + 7(2y^2+3y) &= 0 \\
\Leftrightarrow 16t^2 - 56t + 49 + 7(16y^2+24y+9) &= 112 \\
\Leftrightarrow (4t-7)^2 + 7(4y+3)^2 &= 112.
\end{aligned}$$

Vì $$(4t-7)^2 > 0$$ với mọi $$t \in \mathbb{Z}$$ nên $$7(4y+3)^2 < 112$$, suy ra $$-\dfrac{7}{4} < y < \dfrac{1}{4}$$. Khi đó $$y \in \{-1; 0\}$$.

- Với $$y=-1$$ thì $$(4t-7)^2 = 105$$ (loại).
- Với $$y=0$$ thì $$(4t-7)^2 = 49$$, suy ra $$t = \dfrac{7}{2}$$ (loại) hoặc $$t=0$$ (nhận), khi đó $$x=1$$.

Vậy $$(x;y) = (1;0)$$.

**Thí dụ 17 (Trích đề HSG Toán 9 tỉnh Vĩnh Phúc, năm học 2024 – 2025).** *Tìm các số nguyên dương $$x, y, z$$ thoả mãn:*

$$3x^2 - 18y^2 + 2z^2 + 3y^2z^2 - 18x = 27.$$

**Lời giải.** Phương trình có thể viết lại thành:

$$3(x-3)^2 + 2z^2 + 3(yz)^2 - 18y^2 = 54.$$

Vì $$54 \vdots 3$$ nên $$\begin{cases} 2z^2 \vdots 3 \\ 0 < 2z^2 < 54 \end{cases}$$, suy ra $$z^2 = 9$$ hay $$z = 3$$. Khi đó $$3(x-3)^2 + 18 + 27y^2 - 18y^2 = 54$$, suy ra:

$$(x-3)^2 + 3y^2 = 12.$$

Ta có $$0 < 3y^2 \le 12$$, suy ra $$y=1, x=6$$ hoặc $$y=2, x=3$$.

Vậy $$(x;y;z) \in \{(6;1;3); (3;2;3)\}$$.
