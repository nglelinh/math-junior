---
layout: thtt_article
title: "Dùng tính chất của số nguyên tố để giải toán"
slug: "06-dung-tinh-chat-so-nguyen-to"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Đỗ Đức Thái"
issue: 153
month: "1–2"
year: 1987
magazine_pages: "13–14"
lang: vi
permalink: /thtt/153/06-dung-tinh-chat-so-nguyen-to/
---

Các bài toán về giải phương trình Điôphăng thường hay gặp trong chương trình toán học phổ thông, nhất là trong các kỳ thi mang tính chất tuyển chọn.

Nói chung các cách giải phương trình Điôphăng là rất phong phú, mỗi bài mỗi kiểu, không có phương pháp tổng quát. Thường thường, khi giải các bài toán loại này người ta hay sử dụng những tính chất số học đặc biệt như các dấu hiệu chia hết; các tính chất của số nguyên tố, của đồng dư thức, của số mũ... v.v...

Bài viết này giới thiệu với các bạn một vài tính chất của số nguyên tố có dạng $4k + 3$, được dùng khá nhiều khi chứng minh một phương trình Điôphăng nào đó là vô nghiệm và giải một vài bài toán khác.

## Mệnh đề 1

**Mệnh đề 1.** *Với mọi số nguyên $a$, số $a^2 + 1$ không có ước nguyên tố dạng $4k + 3$.*

*Chứng minh.* Giả sử $a$ là số nguyên nào đó mà $a^2 + 1$ có ước nguyên tố $p$ dạng $4k + 3$. Từ $a^2 + 1 \;\vdots\; p$ suy ra:

$$a^{4k+2} + 1 \;\vdots\; p. \tag{1}$$

Mặt khác theo định lý nhỏ Fermat ta có:

$$a^{p-1} - 1 \;\vdots\; p, \qquad \text{hay} \qquad a^{4k+2} - 1 \;\vdots\; p. \tag{2}$$

Từ (1) và (2) suy ra $2 \;\vdots\; p \implies p = 2$. Điều này là mâu thuẫn với giả thiết $p$ có dạng $4k + 3$.

Vậy: $\forall a \in \mathbb{Z}$, $a^2 + 1$ không có ước nguyên tố dạng $4k + 3$.

Ta nêu ra một vài bài toán áp dụng mệnh đề 1.

### Bài toán 1

**Đề bài.** Giải phương trình nghiệm nguyên dương:

$$4xy - x - y = z^2.$$

*Giải.* Phương trình đã cho tương đương với phương trình sau:

$$(4x - 1)(4y - 1) = (2z)^2 + 1. \tag{3}$$

Giả sử $(x_0, y_0, z_0)$ là một nghiệm nguyên dương của phương trình (3). Ta có $(4x_0 - 1)(4y_0 - 1) = (2z_0)^2 + 1$.

Vì $4x_0 - 1$ là số nguyên dương $\ge 3$ và có dạng $4m + 3$ ($m$ nguyên không âm) nên nó có ít nhất một ước nguyên tố $p$ dạng $4k + 3$. Nhưng theo mệnh đề 1: $(2z_0)^2 + 1$ không có ước nguyên tố dạng $4k + 3$.

Vậy phương trình (3) vô nghiệm, hay phương trình đã cho không có nghiệm nguyên dương.

### Bài toán 2

**Đề bài.** Tìm nghiệm nguyên dương của phương trình:

$$x^2 - y^3 = 7. \tag{4}$$

*Giải.* Giả sử $(x_0, y_0)$ là một nghiệm nguyên dương của phương trình (4). Ta có:

$$x_0^2 - y_0^3 = 7 \quad \text{hay} \quad x_0^2 + 1 = y_0^3 + 8 = (y_0 + 2)(y_0^2 - 2y_0 + 4).$$

Xét các trường hợp sau:

1. $y_0$ chẵn: Khi đó $y_0 + 2$ và $y_0^2 - 2y_0 + 4$ đều chẵn $\implies x_0^2 + 1 \;\vdots\; 4 \implies x_0^2 \equiv -1 \pmod{4}$. Điều này vô lý.
2. $y_0$ lẻ có dạng $4m + 1$ ($m$ nguyên không âm): Khi đó $y_0 + 2$ có dạng $4m + 3$. Mà $y_0 + 2 \ge 3$ nên tồn tại $p$ nguyên tố dạng $4k + 3$ mà $p \mid (y_0 + 2)$. Nghĩa là tồn tại $p$ nguyên tố dạng $4k + 3$ mà $p \mid (x_0^2 + 1)$. Điều này là vô lý.
3. $y_0$ lẻ có dạng $4m + 3$: Khi đó $y_0^2 - 2y_0 + 4$ có dạng $4t + 3$. Mà $y_0^2 - 2y_0 + 4 \ge 3$ nên tồn tại $p$ nguyên tố dạng $4k + 3$ mà $p \mid (y_0^2 - 2y_0 + 4)$. Từ đó suy ra $x_0^2 + 1$ có ước nguyên tố $p$ dạng $4k + 3$. Điều này là vô lý.

Vậy phương trình đã cho không có nghiệm nguyên dương.

## Mệnh đề 2

**Mệnh đề 2.** *Cho $p$ là một số nguyên tố dạng $4k + 3$, $a$ và $b$ là các số nguyên. Khi đó: nếu $a^2 + b^2 \;\vdots\; p$ thì $a$ và $b$ đều chia hết cho $p$.*

*Chứng minh.* Giả sử $a \not\vdots\; p,\; b \not\vdots\; p$.

Theo định lí nhỏ Fermat ta có:

$$a^{p-1} - 1 \;\vdots\; p, \qquad b^{p-1} - 1 \;\vdots\; p,$$

hay $a^{4k+2} - 1 \;\vdots\; p,\; b^{4k+2} - 1 \;\vdots\; p$.

Suy ra $a^{4k+2} + b^{4k+2} - 2 \;\vdots\; p \implies (a^2)^{2k+1} + (b^2)^{2k+1} - 2 \;\vdots\; p$.

Vì $(a^2)^{2k+1} + (b^2)^{2k+1} \;\vdots\; a^2 + b^2$ nên $a^{4k+2} + b^{4k+2} \;\vdots\; p$. Thế thì phải có $2 \;\vdots\; p$: Vô lý.

Vậy $a \;\vdots\; p$ hoặc $b \;\vdots\; p$.

Từ giả thiết $a^2 + b^2 \;\vdots\; p$ dễ dàng suy ra cả hai số $a, b$ đều chia hết cho $p$ (đpcm).

Bây giờ ta nêu ra một vài bài toán có áp dụng mệnh đề 2 trong chứng minh.

### Bài toán 3

**Đề bài.** Tìm các số nguyên dương $x, y, z, t$ thỏa mãn hệ phương trình:

$$\begin{cases}
x^2 + 13y^2 = z^2, \\
13x^2 + y^2 = t^2.
\end{cases} \tag{5}$$

*Bài giải.* Giả sử $(x_0, y_0, z_0, t_0)$ là một nghiệm của hệ (5).

Đặt $(x_0, y_0) = d \implies z_0 \;\vdots\; d,\; t_0 \;\vdots\; d$.

Đặt $x_0 = dx_1,\; y_0 = dy_1,\; z_0 = dz_1,\; t_0 = dt_1$ ($x_1, y_1, z_1, t_1$ nguyên dương, $(x_1, y_1) = 1$).

Từ hệ (5) suy ra:

$$14(x_0^2 + y_0^2) = z_0^2 + t_0^2 \implies 14(x_1^2 + y_1^2) = z_1^2 + t_1^2 \implies z_1^2 + t_1^2 \;\vdots\; 7.$$

Theo mệnh đề đã nêu (vì $7 = 4 \cdot 1 + 3$) ta có:

$$z_1 \;\vdots\; 7,\; t_1 \;\vdots\; 7 \implies z_1^2 + t_1^2 \;\vdots\; 49 \implies 14(x_1^2 + y_1^2) \;\vdots\; 49 \implies x_1^2 + y_1^2 \;\vdots\; 7.$$

Lại tiếp tục áp dụng mệnh đề đã nêu ta suy ra $x_1 \;\vdots\; 7,\; y_1 \;\vdots\; 7$.

Điều này mâu thuẫn với giả thiết $(x_1, y_1) = 1$.

Vậy hệ phương trình đã cho không có nghiệm nguyên dương.

### Bài toán 4

**Đề bài.** Cho $x, y$ là $2$ số nguyên khác không thỏa mãn các điều kiện sau:

$$(x + y) \mid (x^2 + y^2), \qquad \frac{x^2 + y^2}{x + y} \;\Big|\; 1978.$$

Chứng minh rằng: $x = y$.

*Bài giải.* Bài toán không thay đổi nếu ta thay $(x, y)$ bởi $(-x, -y)$ nên hoàn toàn có thể giả sử được $x + y > 0$.

Đặt $k = \frac{x^2 + y^2}{x + y} \implies k \mid 1978 = 2 \cdot 23 \cdot 43$.

Xét $2$ trường hợp:

1. **$k$ chẵn:** Đặt $k = 2q$ ($q = 1$ hoặc $q$ là tích các số nguyên tố phân biệt dạng $4m + 3$) $\implies x^2 + y^2 \;\vdots\; q \implies x \;\vdots\; q,\; y \;\vdots\; q$.
   Đặt $x = qx_1,\; y = qy_1$ ($x_1, y_1 \ne 0$). Suy ra:
   $$\begin{aligned}
   q^2(x_1^2 + y_1^2) &= 2q^2(x_1 + y_1) \\
   \iff x_1^2 + y_1^2 &= 2x_1 + 2y_1 \\
   \iff (x_1 - 1)^2 + (y_1 - 1)^2 &= 2 \\
   \iff |x_1 - 1| = |y_1 - 1| &= 1 \\
   \iff x_1 = y_1 = 2 &\implies x = y \quad (\text{đpcm}).
   \end{aligned}$$
2. **$k$ lẻ:** Do $k \mid 1978$ nên $k = 1$ hoặc $k$ là tích các số nguyên tố phân biệt dạng $4m + 3$.
   $$\implies x^2 + y^2 \;\vdots\; k \implies x \;\vdots\; k \text{ và } y \;\vdots\; k.$$
   Đặt $x = kx_1,\; y = ky_1$ ($x_1, y_1 \ne 0$). Suy ra:
   $$\begin{aligned}
   k^2(x_1^2 + y_1^2) &= k^2(x_1 + y_1) \\
   \iff x_1^2 + y_1^2 &= x_1 + y_1 \\
   \iff (2x_1 - 1)^2 + (2y_1 - 1)^2 &= 2 \\
   \iff |2x_1 - 1| = |2y_1 - 1| &= 1 \\
   \iff x_1 = y_1 = 1 &\implies x = y \quad (\text{đpcm}).
   \end{aligned}$$

Giới thiệu với các bạn thêm một vài tính chất của số nguyên tố. Mong rằng chúng có thể giúp ích các bạn trong tìm tòi và trong giải toán.
