---
layout: thtt_article
title: "Về một bất đẳng thức trong thi toán quốc tế"
slug: "07-ve-mot-bat-dang-thuc-trong-thi-toan-quoc-te"
section: "Bạn đọc tìm tòi"
author: "Trần Xuân Đáng – Phạm Thịnh"
issue: 302
month: "08"
year: 2002
magazine_pages: "8–9"
pages: "8–9"
lang: vi
permalink: /thtt/302/07-ve-mot-bat-dang-thuc-trong-thi-toan-quoc-te/
---

Trong kì thi Olympic toán quốc tế lần thứ 42 năm 2001 có bài toán chứng minh bất đẳng thức (BĐT) do Hàn Quốc đề nghị như sau:

**Bài toán 1.** *Chứng minh rằng:*
$$\frac{a}{\sqrt{a^2 + 8bc}} + \frac{b}{\sqrt{b^2 + 8ca}} + \frac{c}{\sqrt{c^2 + 8ab}} \ge 1 \qquad (1)$$
*cho mọi số thực dương $a, b, c$.*

Lời giải bài này đã đăng trên THTT số 296 (2/2002) tuy nhiên cách đánh giá bất đẳng thức có vẻ không tự nhiên. Tòa soạn nhận được các lời giải khác và các bài toán mở rộng của các tác giả: Trần Xuân Đáng (GV THPT chuyên Lê Hồng Phong, Nam Định) và Phạm Thịnh (Xí nghiệp sửa chữa các công trình Dầu khí – Vũng Tàu). Xin giới thiệu cùng bạn đọc.

## Phần I *(của bạn Trần Xuân Đáng)*

**Cách giải 1 BT1.** Đặt vế trái của BĐT (1) là $T$, áp dụng bất đẳng thức Bu-nhi-a-cốp-xki hai lần ta được:
$$\begin{aligned}
(a + b + c)^2 &\le \left(\frac{a}{\sqrt{a^2 + 8bc}} + \frac{b}{\sqrt{b^2 + 8ca}} + \frac{c}{\sqrt{c^2 + 8ab}}\right)\left(a\sqrt{a^2 + 8bc} + b\sqrt{b^2 + 8ca} + c\sqrt{c^2 + 8ab}\right) \\
&= T \left(\sqrt{a}\sqrt{a^3 + 8abc} + \sqrt{b}\sqrt{b^3 + 8abc} + \sqrt{c}\sqrt{c^3 + 8abc}\right) \\
&\le T \sqrt{(a + b + c)(a^3 + b^3 + c^3 + 24abc)} \\
&\le T \sqrt{(a + b + c)(a + b + c)^3} = T(a + b + c)^2.
\end{aligned}$$
Từ đó suy ra $T \ge 1$. Đẳng thức xảy ra khi và chỉ khi $a = b = c$.

**Cách giải 2 BT1.** Đặt $x = \dfrac{bc}{a^2},\; y = \dfrac{ac}{b^2},\; z = \dfrac{ab}{c^2}$ thì $x, y, z > 0$ và $xyz = 1$. Ta chuyển việc chứng minh BĐT (1) về bài toán 2:

**Bài toán 2.** *Chứng minh rằng*
$$\frac{1}{\sqrt{1 + 8x}} + \frac{1}{\sqrt{1 + 8y}} + \frac{1}{\sqrt{1 + 8z}} \ge 1 \qquad (2)$$
*trong đó $x, y, z$ là các số thực dương thỏa mãn $xyz = 1$.*

**Lời giải.** Áp dụng BĐT Cô-si ta có $x + y + z \ge 3\sqrt[3]{xyz} = 3$ và $xy + yz + zx \ge 3\sqrt[3]{x^2 y^2 z^2} = 3$. Từ đó suy ra:
$$(1 + 8x)(1 + 8y)(1 + 8z) = 1 + 512xyz + 8(x + y + z) + 64(xy + yz + zx) \ge 729 = 3^6. \qquad (3)$$
Áp dụng BĐT Cô-si ta có:
$$\sqrt{1 + 8x} + \sqrt{1 + 8y} + \sqrt{1 + 8z} \ge 3\sqrt[6]{(1 + 8x)(1 + 8y)(1 + 8z)} \ge 9. \qquad (4)$$
Biến đổi BĐT (2):
$$\begin{aligned}
(2) &\iff \left(\sqrt{1 + 8x}\sqrt{1 + 8y} + \sqrt{1 + 8y}\sqrt{1 + 8z} + \sqrt{1 + 8z}\sqrt{1 + 8x}\right)^2 \ge (1 + 8x)(1 + 8y)(1 + 8z) \\
&\iff 8(x + y + z) + 2\sqrt{(1 + 8x)(1 + 8y)(1 + 8z)}\left(\sqrt{1 + 8x} + \sqrt{1 + 8y} + \sqrt{1 + 8z}\right) \ge 510. \qquad (5)
\end{aligned}$$
Thay thế (3), (4) vào vế trái của (5) ta thấy (5) đúng $\implies$ (2) đúng. Đẳng thức ở (2) xảy ra $\iff x = y = z = 1$.

Tổng quát hóa bài toán 2 là bài toán sau:

**Bài toán 3.** *Xét biểu thức*
$$E = \frac{1}{\sqrt{1 + kx}} + \frac{1}{\sqrt{1 + ky}} + \frac{1}{\sqrt{1 + kz}}$$
*trong đó $x, y, z$ là các số thực dương thỏa mãn $xyz = 1$, còn $k$ là tham số dương. Với giá trị nào của $k$ thì biểu thức $E$ có giá trị nhỏ nhất và tìm giá trị nhỏ nhất đó.*

**Lời giải.**
- Với $k \ge 8$ thì chứng minh tương tự như ở BT2 ta có giá trị nhỏ nhất của $E$ là $\dfrac{3}{\sqrt{1 + k}}$, đạt được khi $x = y = z = 1$.
- Với $0 < k < 8$ thì cũng bằng cách chứng minh tương tự như ở BT2 ta dẫn đến $E > 1$ (với mọi $x, y, z > 0,\; xyz = 1$). Mặt khác cho $y = z = n$ và $x = \dfrac{1}{n^2}$ với $n \in \mathbb{N}^*$ thỏa mãn điều kiện đề bài thì:
$$E_n = \frac{1}{\sqrt{1 + \dfrac{k}{n^2}}} + \frac{1}{\sqrt{1 + kn}} + \frac{1}{\sqrt{1 + kn}}.$$
Ta có $\lim_{n \to \infty} E_n = 1$. Vậy với $0 < k < 8$ thì $E$ không có giá trị nhỏ nhất.

## Phần II *(của bạn Phạm Thịnh)*

Có thể khái quát hóa BT1 thành hai bài toán dưới đây và sử dụng cách chứng minh tương tự như ở BT2 trên.

**Bài toán 4.** *Chứng minh bất đẳng thức*
$$\frac{a_1}{\sqrt{a_1^2 + \dfrac{n^2 - 1}{a_1}}} + \frac{a_2}{\sqrt{a_2^2 + \dfrac{n^2 - 1}{a_2}}} + \dots + \frac{a_n}{\sqrt{a_n^2 + \dfrac{n^2 - 1}{a_n}}} \ge 1 \qquad (6)$$
*trong đó $a_1, a_2, \dots, a_n$ là các số thực dương thỏa mãn $a_1 a_2 \dots a_n = 1$.*

Bất đẳng thức (6) tương đương với
$$\sqrt{\frac{b_1}{b_1 + n^2 - 1}} + \sqrt{\frac{b_2}{b_2 + n^2 - 1}} + \dots + \sqrt{\frac{b_n}{b_n + n^2 - 1}} \ge 1 \qquad (7)$$
trong đó $b_1, b_2, \dots, b_n$ là các số thực dương thỏa mãn $b_1 b_2 \dots b_n = 1$.

**Bài toán 5.** *Chứng minh rằng:*
$$\sqrt[3]{\frac{a_1}{a_1 + 26}} + \sqrt[3]{\frac{a_2}{a_2 + 26}} + \sqrt[3]{\frac{a_3}{a_3 + 26}} \ge 1 \qquad (8)$$
*trong đó $a_1, a_2, a_3$ là các số thực dương thỏa mãn $a_1 a_2 a_3 = 1$.*

Có thể mở rộng BĐT (7) và (8) đối với $n$ số thực dương $a_1, a_2, \dots, a_n$ thỏa mãn $a_1 a_2 \dots a_n = 1$, căn bậc $m$ và mẫu số của phân số trong căn là $a_i + n^m - 1$.
