---
layout: thtt_article
title: "Một phương pháp giải một số phương trình bậc bốn"
slug: "05-mot-phuong-phap-giai-mot-so-phuong-trinh-bac-bon"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Trần Xuân Bang (Trường PTTH Năng khiếu Quảng Bình)"
issue: 250
month: "04"
year: 1998
magazine_pages: "13–14"
pages: "13–14"
lang: vi
permalink: /thtt/250/05-mot-phuong-phap-giai-mot-so-phuong-trinh-bac-bon/
---

Ta quan tâm đến các phương trình đa thức bậc bốn (gọi tắt là phương trình bậc bốn) chuyển về được phương trình trùng phương. Không phải phương trình bậc bốn nào cũng có thể chuyển được về phương trình trùng phương.

## Mệnh đề 1 và áp dụng

**Mệnh đề 1.** *Phương trình bậc bốn $f(x) = 0$ có thể đưa được về phương trình trùng phương khi và chỉ khi đồ thị hàm số $y = f(x)$ có trục đối xứng cùng phương với trục tung.*

**Chứng minh.** Đồ thị hàm số $y = f(x)$ có trục đối xứng $x = x_0$ khi và chỉ khi qua phép biến đổi:
$$\begin{cases} x = x_0 + X \\ y = Y \end{cases}$$
hàm số $y = f(x)$ trở thành $Y = f(x_0 + X)$ là một hàm số chẵn, khi và chỉ khi phương trình $f(x_0 + X) = 0$ là phương trình trùng phương.

### Áp dụng

Mệnh đề 1 cùng với chứng minh mệnh đề 1 cho phép ta khẳng định một phương trình có thể chuyển được phương trình trùng phương hay không và phép đặt ẩn phụ để chuyển về phương trình trùng phương là gì.

#### Thí dụ 1
Giải phương trình:
$$x^4 - 4x^3 - 2x^2 + 12x - 1 = 0.$$

**Giải.** Đặt $y = x^4 - 4x^3 - 2x^2 + 12x - 1 \quad (1)$.

Giả sử $x = x_0$ là trục đối xứng của đồ thị hàm số $(1)$. Qua phép biến đổi $\begin{cases} x = x_0 + X \\ y = Y \end{cases}$, ta có:
$$Y = (x_0 + X)^4 - 4(x_0 + X)^3 - 2(x_0 + X)^2 + 12(x_0 + X) - 1$$
$$\Leftrightarrow Y = x_0^4 + 4x_0^3 X + 6x_0^2 X^2 + 4x_0 X^3 + X^4 - 4x_0^3 - 12x_0^2 X - 12x_0 X^2 - 4X^3 - 2x_0^2 - 4x_0 X - 2X^2 + 12x_0 + 12X - 1.$$

$Y$ là một hàm số chẵn của $X \Leftrightarrow \begin{cases} 4x_0 - 4 = 0 & (2) \\ 4x_0^3 - 12x_0^2 - 4x_0 + 12 = 0 & (3). \end{cases}$

Từ $(2)$ suy ra $x_0 = 1$ thỏa mãn $(3)$. Vậy hàm số $(1)$ có trục đối xứng $x = 1$.

Phép đặt ẩn phụ để đưa phương trình đã cho về phương trình trùng phương là: $x = 1 + X$. Phương trình đã cho tương đương với:
$$\begin{cases} X^4 - 8X^2 + 6 = 0 \\ x = 1 + X \end{cases} \Leftrightarrow \begin{cases} X^2 = 4 \pm \sqrt{10} \\ x = 1 + X \end{cases} \Leftrightarrow x = 1 \pm \sqrt{4 \pm \sqrt{10}}.$$

#### Thí dụ 2
Giải phương trình:
$$x^4 + 4x^3 + 4x^2 - 2 = 0.$$

**Giải.** Bằng cách đã làm ở thí dụ 1, ta thấy hàm số $y = x^4 + 4x^3 + 4x^2 - 2$ có trục đối xứng $x = -1$.

Vậy phương trình đã cho tương đương với:
$$\begin{cases} X^4 - 2X^2 - 1 = 0 \\ x = -1 + X \end{cases} \Leftrightarrow x = -1 \pm \sqrt{1 + \sqrt{2}}.$$

## Mệnh đề 2 và bài toán nghiệm lập thành cấp số cộng

**Mệnh đề 2.** *Nếu phương trình bậc bốn $f(x) = 0$ có bốn nghiệm dạng:*
$$x_0 - d,\; x_0 - b,\; x_0 + b,\; x_0 + d \qquad (4)$$
*thì đồ thị hàm số $y = f(x)$ có trục đối xứng là $x = x_0$.*

**Chứng minh.** Vì phương trình bậc bốn $f(x) = 0$ có bốn nghiệm dạng $(4)$ nên $f(x)$ phải có dạng:
$$f(x) = a\bigl[x - (x_0 - d)\bigr]\bigl[x - (x_0 - b)\bigr]\bigl[x - (x_0 + b)\bigr]\bigl[x - (x_0 + d)\bigr] \quad (a \ne 0).$$

Đặt $x = x_0 + X$, $f(x)$ trở thành:
$$f(x_0 + X) = a(X^2 - d^2)(X^2 - b^2)$$
là một hàm số chẵn của $X$. Suy ra đồ thị hàm số $y = f(x)$ có trục đối xứng $x = x_0$.

### Áp dụng

Cấp số cộng là một trường hợp đặc biệt của dãy $(4)$. Vì vậy, có thể dùng điều kiện cần "có trục đối xứng" của mệnh đề 2 để tìm điều kiện một phương trình bậc bốn có nghiệm lập thành một cấp số cộng.

#### Thí dụ 1
Tìm $a$ để phương trình:
$$x^4 + 4ax^3 - 2x^2 - 12ax = 0 \qquad (5)$$
có $4$ nghiệm lập thành một cấp số cộng.

**Giải.**

*Điều kiện cần:* Đặt $y = x^4 + 4ax^3 - 2x^2 - 12ax \quad (6)$. Theo mệnh đề 2, điều kiện cần để phương trình $(5)$ có $4$ nghiệm lập thành một cấp số cộng là đồ thị hàm số $(6)$ phải có trục đối xứng.

Giả sử $x = x_0$ là trục đối xứng của đồ thị hàm số $(6)$. Qua phép biến đổi $\begin{cases} x = x_0 + X \\ y = Y \end{cases}$, hàm số $(6)$ trở thành:
$$Y = (x_0^4 + 4ax_0^3 - 2x_0^2 - 12ax_0) + (4x_0^3 + 12ax_0^2 - 4x_0 - 12a)X + (6x_0^2 + 12ax_0 - 2)X^2 + 4(x_0 + a)X^3 + X^4.$$

$Y$ là hàm số chẵn của $X \Leftrightarrow \begin{cases} 4x_0 + 4a = 0 \\ 4x_0^3 + 12ax_0^2 - 4x_0 - 12a = 0 \end{cases} \Leftrightarrow \begin{cases} x_0 = -a \\ a = 0,\; a = -1,\; a = 1 \end{cases} \Rightarrow \left[\begin{aligned} & a = 0 \\ & a = \pm 1. \end{aligned}\right.$

*Điều kiện đủ:*
- i) $a = 0 \Rightarrow x_0 = 0 \Rightarrow Y = X^4 - 2X^2$; $y = 0 \Leftrightarrow X^4 - 2X^2 = 0 \Leftrightarrow X = 0,\; X = \pm\sqrt{2} \Leftrightarrow x = 0,\; x = \pm\sqrt{2}$. Không thỏa.
- ii) $a = -1 \Rightarrow x_0 = 1 \Rightarrow Y = X^4 - 8X^2 + 7 \Leftrightarrow x = 0,\; x = 2,\; x = 1 \pm \sqrt{7}$. Không thỏa.
- iii) $a = 1 \Rightarrow x_0 = -1 \Rightarrow Y = X^4 - 8X^2 + 7$; $y = 0 \Leftrightarrow x = 0;\; x = -2;\; x = -1 \pm \sqrt{7}$. Không thỏa.

**Vậy:** Không có $a$ thỏa điều kiện bài toán.

#### Thí dụ 2
Tìm $m$ để phương trình:
$$x^4 - 2x^3 - x^2 + 2mx = 0 \qquad (7)$$
có $4$ nghiệm lập thành một cấp số cộng.

**Giải.**

*Điều kiện cần:* Đặt $y = x^4 - 2x^3 - x^2 + 2mx \quad (8)$. Phương trình có $4$ nghiệm lập thành cấp số cộng thì đồ thị $(8)$ có trục đối xứng $x = x_0$. Qua phép biến đổi $\begin{cases} x = x_0 + X \\ y = Y \end{cases}$, hàm số $(8)$ trở thành:
$$Y = (x_0^4 - 2x_0^3 - x_0^2 + 2mx_0) + (4x_0^3 - 6x_0^2 - 2x_0 + 2m)X + (6x_0^2 - 6x_0 - 1)X^2 + (4x_0 - 2)X^3 + X^4.$$

Ta phải có:
$$\begin{cases} 4x_0 - 2 = 0 \\ 4x_0^3 - 6x_0^2 - 2x_0 + 2m = 0 \end{cases} \Leftrightarrow \begin{cases} x_0 = \dfrac{1}{2} \\ m = 1. \end{cases}$$

*Điều kiện đủ:* Với $m = 1$ thì phương trình $(7)$ trở thành $x^4 - 2x^3 - x^2 + 2x = 0$. Dễ dàng thấy bốn nghiệm $-1, 0, 1, 2$ lập thành một cấp số cộng.

**Vậy:** $m = 1$ thỏa điều kiện bài toán.
