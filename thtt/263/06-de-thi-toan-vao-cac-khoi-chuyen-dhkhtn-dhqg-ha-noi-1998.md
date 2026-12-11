---
layout: thtt_article
title: "Đề thi toán vào các khối chuyên trường ĐHKHTN, ĐHQG Hà Nội năm 1998"
slug: "06-de-thi-toan-vao-cac-khoi-chuyen-dhkhtn-dhqg-ha-noi-1998"
section: "Các kì thi toán"
author: "Tòa soạn"
issue: 263
month: "05"
year: 1999
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/263/06-de-thi-toan-vao-cac-khoi-chuyen-dhkhtn-dhqg-ha-noi-1998/
---

*Thời gian làm bài: 180 phút.*

## Đề thi

**Câu I.**
1. Giải phương trình $\sqrt{2 - x^2} + \sqrt{x^2 + 8} = 4$.
2. Giải hệ phương trình:
   $$\begin{cases} x^2 + xy + y^2 = 7, \\ x^4 + x^2 y^2 + y^4 = 21. \end{cases}$$

**Câu II.** Các số $a$ và $b$ thỏa mãn điều kiện:
$$\begin{cases} a^3 - 3ab^2 = 19, \\ b^3 - 3a^2 b = 98. \end{cases}$$
Hãy tính giá trị của biểu thức $P = a^2 + b^2$.

**Câu III.** Cho các số $a, b, c \in [0, 1]$. Chứng minh rằng:
$$a + b^2 + c^3 - ab - bc - ca \le 1.$$

**Câu IV.** Cho đường tròn $(\varepsilon)$ bán kính $R$. $A$ và $B$ là hai điểm cố định trên đường tròn ($AB < 2R$). Giả sử $M$ là một điểm thay đổi trên cung lớn $AB$ của đường tròn.
1. Kẻ từ $B$ đường thẳng vuông góc với $AM$, đường thẳng này cắt $AM$ tại $I$ và cắt đường tròn $(\varepsilon)$ tại $N$. Gọi $J$ là trung điểm của $MN$. Chứng minh rằng khi $M$ thay đổi trên đường tròn thì mỗi điểm $I, J$ đều nằm trên một đường tròn cố định.
2. Xác định vị trí của điểm $M$ để chu vi của $\triangle AMB$ là lớn nhất.

**Câu V.**
1. Tìm tất cả các số nguyên dương $n$ sao cho mỗi số $n + 26$ và $n - 11$ đều là lập phương của một số nguyên dương.
2. Cho các số $x, y, z$ thay đổi thỏa mãn điều kiện $x^2 + y^2 + z^2 = 1$. Hãy tìm giá trị lớn nhất của biểu thức:
   $$P = xy + yz + zx + \frac{1}{2}\big[x^2(y - z)^2 + y^2(z - x)^2 + z^2(x - y)^2\big].$$

*Chú ý: Thí sinh thi vào khối chuyên Sinh không phải làm câu V.*

## Hướng dẫn giải

### Câu I
1. Điều kiện: $x^2 \le 2$. Bình phương hai vế phương trình đã cho:
   $$\begin{aligned} 2 - x^2 + x^2 + 8 + 2\sqrt{(2 - x^2)(x^2 + 8)} = 16 &\iff \sqrt{-x^4 - 6x^2 + 16} = 3 \\ &\iff x^4 + 6x^2 - 7 = 0 \iff \begin{cases} x^2 = 1, \\ x^2 = -7\text{ (loại)}. \end{cases} \end{aligned}$$
   Nghiệm của phương trình là $x = \pm 1$.

2. Từ phương trình (2):
   $$(x^2 + y^2)^2 - x^2 y^2 = 21 \iff (x^2 + y^2 + xy)(x^2 + y^2 - xy) = 21.$$
   Kết hợp với (1) suy ra $x^2 + y^2 - xy = 3$ (3). Từ (1) và (3) có:
   $$\begin{cases} x^2 + y^2 = 5, \\ xy = 2. \end{cases}$$
   Hệ có 4 nghiệm: $(1, 2)$, $(2, 1)$, $(-1, -2)$, $(-2, -1)$.

### Câu II
Bình phương hai phương trình của hệ:
$$(a^3 - 3ab^2)^2 = 19^2 \quad (1), \qquad (b^3 - 3a^2 b)^2 = 98^2 \quad (2).$$
Cộng (1) và (2) theo vế:
$$a^6 + b^6 + 3a^4 b^2 + 3a^2 b^4 = 19^2 + 98^2 \iff (a^2 + b^2)^3 = 19^2 + 98^2 \implies P = a^2 + b^2 = \sqrt[3]{19^2 + 98^2}.$$

### Câu III
Do $a, b, c \in [0, 1]$ nên $(1 - a)(1 - b)(1 - c) \ge 0$, khai triển được:
$$(1 - a - b - c) + ab + bc + ca - abc \ge 0 \implies a + b + c - ab - bc - ca \le 1 - abc \le 1.$$
Mặt khác $b^2 \le b$ và $c^3 \le c$ nên $a + b^2 + c^3 - ab - bc - ca \le a + b + c - ab - bc - ca \le 1$.

### Câu IV

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/263/figures/fig-06-cau4-1.svg' | relative_url }}" alt="Hình vẽ Câu IV phần 1">
  <figcaption>Hình vẽ hướng dẫn Câu IV.1</figcaption>
</figure>

1. Vì $\widehat{AIB} = 90^\circ$ nên khi $M$ thay đổi trên cung lớn $AB$, điểm $I$ nằm trên đường tròn cố định đường kính $AB$.

   $IJ$ là trung tuyến ứng với cạnh huyền của tam giác vuông $MIN$ nên $IJ = \dfrac{1}{2}MN$. Do tổng hai cung $AB$ và $MN$ bằng $180^\circ$ mà $AB$ cố định nên độ dài $MN$ không đổi.

   Kéo dài $JI$ cắt $AB$ tại $H$, ta có $\widehat{JIM} = \widehat{AIH} = \widehat{JMI}$, suy ra $\widehat{IAB} + \widehat{AIH} = 90^\circ$ hay $\widehat{IHA} = 90^\circ$. Như vậy đoạn $JI$ vuông góc với $AB$ và có độ dài không đổi.

   Kẻ hai đoạn $AA', BB'$ vuông góc với $AB$ và có độ dài bằng $JI$ ($A', B', I$ cùng phía đối với $AB$). Khi đó $A', B'$ cố định. Do các tứ giác $AA'JI$ và $BB'JI$ là hình bình hành nên $\widehat{A'JB'} = \widehat{AIB} = 90^\circ$. Vậy $J$ nằm trên đường tròn cố định đường kính $A'B'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/263/figures/fig-06-cau4-2.svg' | relative_url }}" alt="Hình vẽ Câu IV phần 2">
  <figcaption>Hình vẽ hướng dẫn Câu IV.2</figcaption>
</figure>

2. Trên tia đối của tia $MA$ (kéo dài $AM$) lấy điểm $N$ sao cho $MN = MB$. Khi đó $AN = AM + MN = AM + MB$, nên chu vi $\triangle AMB$ bằng $AB + AN$ lớn nhất khi $AN$ lớn nhất.

   Gọi $P, Q$ lần lượt là trung điểm cung lớn $AB$ và cung nhỏ $AB$; khi đó $MP \perp MQ$ và $PQ$ là đường kính cố định. Vì $MQ$ là phân giác góc $AMB$ nên $MP$ là phân giác góc $BMN$, đồng thời là trung trực của $BN$ (vì $\triangle BMN$ cân tại $M$). Suy ra $PA = PB = PN$, tức $N$ nằm trên đường tròn cố định tâm $P$ bán kính $PA$. Dây cung $AN$ lớn nhất khi $AN$ là đường kính đường tròn $(P, PA)$, tức $M \equiv P$ (trung điểm cung lớn $AB$).

### Câu V
1. Giả sử $n + 26 = a^3$ (1) và $n - 11 = b^3$ (2) với $a, b \in \mathbb{N}^*$. Trừ (1) cho (2):
   $$a^3 - b^3 = 37 \iff (a - b)(a^2 + ab + b^2) = 37 = 1 \cdot 37.$$
   Vì $0 < a - b < a^2 + ab + b^2$ nên:
   $$\begin{cases} a - b = 1, \\ a^2 + ab + b^2 = 37. \end{cases}$$
   Thay $a = b + 1$ vào phương trình sau được $b^2 + b - 12 = 0 \implies b = 3$ (nhận) hoặc $b = -4$ (loại). Với $b = 3$ ta được $n = 38$.

2. Với mọi $a, b$ và $\alpha \in [0, 1]$ ta luôn có $(a - b)^2(1 - \alpha) \ge 0 \iff a^2 + b^2 \ge 2ab + \alpha(a - b)^2$ (*).

   Áp dụng (*) cho $(x, y)$ với $\alpha = z^2 \in [0, 1]$ và hai cặp tương tự:
   $$\begin{aligned} x^2 + y^2 &\ge 2xy + z^2(x - y)^2, \\ y^2 + z^2 &\ge 2yz + x^2(y - z)^2, \\ z^2 + x^2 &\ge 2zx + y^2(z - x)^2. \end{aligned}$$
   Cộng ba bất đẳng thức cùng chiều và chia hai vế cho $2$:
   $$1 = x^2 + y^2 + z^2 \ge xy + yz + zx + \frac{1}{2}\big[x^2(y - z)^2 + y^2(z - x)^2 + z^2(x - y)^2\big] = P.$$
   Vậy $P_{\max} = 1$, đạt được khi $x = y = z = \dfrac{1}{\sqrt{3}}$.
