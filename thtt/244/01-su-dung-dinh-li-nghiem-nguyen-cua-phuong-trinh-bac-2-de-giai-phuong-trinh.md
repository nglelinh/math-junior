---
layout: thtt_article
title: "Sử dụng định lí nghiệm nguyên của phương trình bậc 2 để giải phương trình"
slug: "01-su-dung-dinh-li-nghiem-nguyen-cua-phuong-trinh-bac-2-de-giai-phuong-trinh"
section: "Dành cho các bạn Trung học cơ sở"
author: "Nguyễn Ngọc Khoa (Quảng Ngãi)"
issue: 244
month: "10"
year: 1997
magazine_pages: "1, 8"
pages: "1, 8"
lang: vi
permalink: /thtt/244/01-su-dung-dinh-li-nghiem-nguyen-cua-phuong-trinh-bac-2-de-giai-phuong-trinh/
---

## Nhắc lại các định lí

1. **Định lí 1:** Phương trình $x^2 + bx + c = 0$ ($c \ne 0,\; b, c \in \mathbb{Z}$) có nghiệm nguyên $x_0$ thì $c \;\vdots\; x_0$.
2. **Định lí 2:** Phương trình $x^2 + bx + c = 0$ ($b, c \in \mathbb{Z}$) có nghiệm nguyên khi và chỉ khi $\Delta = b^2 - 4c$ là số chính phương.

Áp dụng hai định lí trên ta giải một số phương trình nguyên dạng
$$AX^2 + BY^2 + CXY + DX + EY + F = 0.$$

## Các bài toán minh họa

### Bài toán 1
Tìm $X \in \mathbb{N}$ sao cho $X^2 - 8$ là số chính phương.

**Giải:** $X^2 - 8$ là số chính phương khi và chỉ khi phương trình
$$Z^2 + XZ + 2 = 0 \qquad (1)$$
có nghiệm nguyên.

Theo định lí 1, nghiệm nguyên của $(1)$ chỉ có thể là $\pm 1,\; \pm 2$.

Ta có:
- $(\pm 1)^2 \pm X + 2 = 0 \Rightarrow X = \pm 3$;
- $(\pm 2)^2 \pm 2X + 2 = 0 \Rightarrow X = \pm 3$.

Vậy $X = \pm 3$ *(với điều kiện $X \in \mathbb{N}$ của đề bài thì $X = 3$)*.

### Bài toán 2
Giải phương trình nguyên:
$$X^2 - Y^2 + 6 = 0 \qquad (1)$$

**Giải:**
$$(1) \Leftrightarrow X^2 + 6 = Y^2 \Leftrightarrow \text{phương trình } Z^2 + 2XZ - 6 = 0 \quad (2) \text{ có nghiệm nguyên.}$$

Nghiệm nguyên của $(2)$ chỉ có thể là $\pm 1,\; \pm 2,\; \pm 3,\; \pm 6$. Ta có:
- $(\pm 1)^2 \pm 2X - 6 = 0$ (loại) $(*)$
- $(\pm 2)^2 \pm 4X - 6 = 0$ (loại) *(bản in gốc in nhầm $(\pm 3)^2 \pm 4X - 6 = 0$)*
- $(\pm 3)^2 \pm 6X - 6 = 0$ (loại)
- $(\pm 6)^2 \pm 12X - 6 = 0$ (loại) $(**)$

Suy ra phương trình $(2)$ không có nghiệm nguyên, suy ra $(1)$ không có nghiệm nguyên.

Dễ thấy rằng $(*)$ và $(**)$ là tương đương nên ta lược bớt một phương trình.

### Bài toán 3
Giải phương trình nguyên:
$$X^2 + 3Y^2 + 4YX + 2X + 4Y - 9 = 0 \qquad (1)$$

**Giải:**
$$(1) \Leftrightarrow X^2 + 2(2Y + 1)X + 3Y^2 + 4Y - 9 = 0.$$

$(1)$ có nghiệm nguyên khi và chỉ khi
$$\Delta' = (2Y + 1)^2 - (3Y^2 + 4Y - 9) = 4Y^2 + 4Y + 1 - 3Y^2 - 4Y + 9 = Y^2 + 10$$
là số chính phương $\Leftrightarrow$ phương trình
$$Z^2 + 2YZ - 10 = 0 \qquad (2)$$
có nghiệm nguyên. Nghiệm nguyên của $(2)$ chỉ có thể là $\pm 1,\; \pm 2,\; \pm 5,\; \pm 10$.

Ta có:
- $1 \pm 2Y - 10 = 0$ (loại),
- $4 \pm 4Y - 10 = 0$ (loại),
- $25 \pm 10Y - 10 = 0$ (loại).

Vậy phương trình $(1)$ không có nghiệm nguyên.

### Bài toán 4
Giải phương trình nguyên:
$$X^2 - 2(3Y + 1)X + 8Y^2 + 6Y + 6 = 0 \qquad (1)$$

**Giải:** $(1)$ có nghiệm nguyên khi và chỉ khi
$$\Delta' = (3Y + 1)^2 - 8Y^2 - 6Y - 6 = Y^2 - 5 \qquad (*)$$
là số chính phương $\Leftrightarrow$ phương trình
$$Z^2 + 2YZ + 5 = 0 \qquad (2)$$
có nghiệm nguyên. Nghiệm nguyên của $(2)$ chỉ có thể là $\pm 1,\; \pm 5$.

Ta có $(\pm 1)^2 \pm 2Y + 5 = 0 \Leftrightarrow Y = \pm 3$. Thế $Y = \pm 3$ vào $(*)$ ta có $\Delta' = 4$, nên $\sqrt{\Delta'} = 2$.

Giải $(1)$ với $Y = \pm 3$ ta có:
- Ứng với $Y = 3$: $X_1 = 10 + 2 = 12,\quad X_2 = 10 - 2 = 8$;
- Ứng với $Y = -3$: $X_3 = -8 + 2 = -6,\quad X_4 = -8 - 2 = -10$.

Nghiệm nguyên của $(1)$ viết theo thứ tự $(X, Y)$ là: $(12, 3),\; (8, 3),\; (-6, -3),\; (-10, -3)$.

## Định hướng về mặt phương pháp

Vấn đề đặt ra là: với điều kiện nào, phương trình nguyên
$$AX^2 + BY^2 + CXY + DX + EY + F = 0 \qquad (1)$$
giải được bằng phương pháp trên ($A \ne 0$)?

Ta có:
$$AX^2 + BY^2 + CXY + DX + EY + F = 0 \Leftrightarrow AX^2 + (CY + D)X + BY^2 + EY + F = 0.$$

$(1)$ có nghiệm nguyên khi
$$\Delta = (CY + D)^2 - 4A(BY^2 + EY + F) = (C^2 - 4AB)Y^2 + 2(CD - 2AE)Y + D^2 - 4AF$$
là số chính phương.

Vậy $(1)$ giải được bằng phương pháp áp dụng định lí nghiệm nguyên của phương trình bậc hai khi $C^2 - 4AB$ là số chính phương và $(CD - 2AE) \;\vdots\; (C^2 - 4AB)$.

### Ví dụ
Giải phương trình nguyên:
$$3X^2 + Y^2 + 4XY + 4X + 2Y + 5 = 0 \qquad (1)$$

**Giải:** Ta thấy:
- $C^2 - 4AB = 16 - 4\cdot 3\cdot 1 = 2^2$;
- $CD - 2AE = 4\cdot 4 - 2\cdot 3\cdot 2 = 4 \;\vdots\; (C^2 - 4AB)$.

Ta có:
$$(1) \Leftrightarrow 3X^2 + (4Y + 4)X + Y^2 + 2Y + 5 = 0 \Leftrightarrow 3X^2 + 2(2Y + 2)X + Y^2 + 2Y + 5 = 0 \qquad (*)$$

$(1)$ có nghiệm nguyên khi
$$\Delta' = (2Y + 2)^2 - 3(Y^2 + 2Y + 5) = 4Y^2 + 8Y + 4 - 3Y^2 - 6Y - 15 = Y^2 + 2Y - 11 = (Y + 1)^2 - 12$$
là số chính phương *(bản in gốc in nhầm $(Y + 2)^2 - 12$)* $\Leftrightarrow$ phương trình
$$Z^2 + (Y + 1)Z + 3 = 0 \qquad (2)$$
có nghiệm nguyên. Nghiệm nguyên của $(2)$ chỉ có thể là $\pm 1,\; \pm 3$.

Ta có $1 \mp (Y + 1) + 3 = 0 \Leftrightarrow Y + 1 = \pm 4 \Leftrightarrow Y = 3$ hoặc $Y = -5$.

1. Với $Y = 3 \Rightarrow \Delta' = 4$ ($\sqrt{\Delta'} = 2$). $(*)$ có nghiệm:
   $$X_1 = \frac{-8 + 2}{3} = -2, \qquad X_2 = \frac{-8 - 2}{3} \text{ (loại)}.$$
2. Với $Y = -5 \Rightarrow \Delta' = 4$ ($\sqrt{\Delta'} = 2$). $(*)$ có nghiệm:
   $$X_1 = \frac{8 + 2}{3} \text{ (loại)}, \qquad X_2 = \frac{8 - 2}{3} = 2.$$

Vậy nghiệm nguyên của $(1)$ viết theo thứ tự $(X, Y)$ là: $(-2, 3)$ và $(2, -5)$.

## Bài tập áp dụng

1. Tìm $X \in \mathbb{Z}$ sao cho $X^2 \pm p$ là số chính phương ($p$ là số nguyên tố).
2. Giải phương trình nguyên $X^2 - Y^2 = p^k$ ($p$: số nguyên tố, $k \in \mathbb{N}^*$).
3. Giải các phương trình nguyên:
   a) $X^2 + 3Y^2 + 4YX - 2X - 6Y - 24 = 0$;
   b) $X^2 + 8Y^2 + 6YX + 4X + 8Y - 17 = 0$.
