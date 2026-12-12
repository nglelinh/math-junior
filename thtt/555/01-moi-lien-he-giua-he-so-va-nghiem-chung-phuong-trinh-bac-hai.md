---
layout: thtt_article
title: "Mối liên hệ giữa hệ số và nghiệm chung của các phương trình bậc hai một ẩn"
slug: "01-moi-lien-he-giua-he-so-va-nghiem-chung-phuong-trinh-bac-hai"
section: "Dành cho Trung học Cơ sở"
author: "Bùi Minh Trung (GV THCS Mỹ Long Nam, Cầu Ngang, Trà Vinh)"
issue: 555
month: 9
year: 2023
magazine_pages: "1–6"
pages: "1–6"
lang: vi
permalink: /thtt/555/01-moi-lien-he-giua-he-so-va-nghiem-chung-phuong-trinh-bac-hai/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/555/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Nhắc đến phương trình bậc hai một ẩn cấp THCS chúng ta nghĩ ngay đến công thức nghiệm, hệ thức Viète nhưng có một dạng toán hay và lạ là mối liên hệ giữa hệ số và nghiệm chung của hai hay nhiều phương trình bậc hai một ẩn. Sau đây tác giả xin giới thiệu dạng toán này giúp các bạn học sinh và giáo viên có thêm tài liệu tham khảo chuẩn bị cho kỳ thi tuyển sinh lớp 10 sắp tới.

**Thí dụ 1.** *Chứng minh rằng trong các phương trình (ẩn $x$) sau có ít nhất một phương trình có nghiệm:*
$$x^2 + 2ax + bc = 0 \quad (1); \qquad x^2 + 2bx + ca = 0 \quad (2); \qquad x^2 + 2cx + ab = 0 \quad (3).$$

**Hướng dẫn.** Ta có:
$$\Delta'_1 = a^2 - bc;\quad \Delta'_2 = b^2 - ca;\quad \Delta'_3 = c^2 - ab.$$
Khi đó:
$$\Delta'_1 + \Delta'_2 + \Delta'_3 = \frac{1}{2}\left[(a - b)^2 + (b - c)^2 + (c - a)^2\right] \ge 0.$$
Vậy trong ba số $\Delta'_1,\ \Delta'_2,\ \Delta'_3$ có ít nhất một số không âm hay trong ba phương trình trên có ít nhất một phương trình có nghiệm.

**Thí dụ 2.** *Chứng minh rằng nếu $a + b \ge 2$ thì ít nhất một trong hai phương trình sau có nghiệm:*
$$x^2 + 2ax + b = 0 \quad (1), \qquad x^2 + 2bx + a = 0 \quad (2).$$

**Hướng dẫn.** Ta có $\Delta'_1 = a^2 - b;\ \Delta'_2 = b^2 - a$. Mà $a + b \ge 2 \Rightarrow 2 - a - b \le 0$. Khi đó:
$$\Delta'_1 + \Delta'_2 = a^2 - b + b^2 - a \ge a^2 - b + b^2 - a + 2 - a - b = (a - 1)^2 + (b - 1)^2 \ge 0.$$
Vậy trong hai số $\Delta'_1$ và $\Delta'_2$ có ít nhất một số không âm hay trong hai phương trình trên có ít nhất một phương trình có nghiệm.

**Thí dụ 3.** *Cho $a, b, c$ là các số thực dương phân biệt thỏa mãn $a + b + c = 3$. Chứng minh rằng trong ba phương trình:*
$$x^2 - 2ax + b = 0 \quad (1); \qquad x^2 - 2bx + c = 0 \quad (2); \qquad x^2 - 2cx + a = 0 \quad (3)$$
*có ít nhất một phương trình có hai nghiệm phân biệt và ít nhất một phương trình vô nghiệm.*

**Hướng dẫn.** Ta có $\Delta'_1 = a^2 - b;\ \Delta'_2 = b^2 - c;\ \Delta'_3 = c^2 - a$.

Do bài toán không thay đổi qua phép hoán vị vòng quanh $a, b, c$ nên không mất tính tổng quát giả sử $a = \max\{a, b, c\}$. Do $a, b, c$ phân biệt nên có hai trường hợp:

- **TH1:** $a > b > c$. Vì $a + b + c = 3$ nên $a > 1;\ 0 < c < 1;\ a^2 > a;\ c^2 < c$.
  Khi đó $\Delta'_1 = a^2 - b > a - b > 0$, suy ra phương trình (1) có hai nghiệm phân biệt. $\Delta'_3 = c^2 - a < c - a < 0$, suy ra phương trình (3) vô nghiệm.
- **TH2:** $a > c > b$. Tương tự như trường hợp 1 ta có $\Delta'_1 > 0,\ \Delta'_2 < 0$. Suy ra phương trình (1) có hai nghiệm phân biệt, phương trình (2) vô nghiệm.

**Thí dụ 4.** *Tìm $a$ để hai phương trình sau đây có nghiệm chung:*
$$2x^2 + (5 - 3a)x + 5 - a = 0 \quad (1); \qquad 2x^2 + 3(2 - a)x + 7 - 2a = 0 \quad (2).$$
*Tìm nghiệm chung đó.*

**Hướng dẫn.** Gọi $x_0$ là nghiệm chung của hai phương trình, khi đó:
$$\begin{cases} 2x_0^2 + (5 - 3a)x_0 + 5 - a = 0 & (1') \\ 2x_0^2 + 3(2 - a)x_0 + 7 - 2a = 0 & (2') \end{cases}$$
Trừ $(1')$ cho $(2')$ theo vế ta được $x_0 = a - 2$. Thay $x_0 = a - 2$ vào $(1')$ ta được:
$$2(a - 2)^2 + (5 - 3a)(a - 2) + 5 - a = 0 \Leftrightarrow \left[\begin{aligned} a &= -1 \\ a &= 3 \end{aligned}\right.$$
- Với $a = -1$, hai phương trình có nghiệm chung là $x = -3$.
- Với $a = 3$, hai phương trình có nghiệm chung là $x = 1$.

**Thí dụ 5.** *Cho phương trình $ax^2 + bx + c = 0$ (1) có hai nghiệm dương $x_1, x_2$. Chứng minh rằng phương trình $cx^2 + bx + a = 0$ (2) cũng có hai nghiệm dương $x_3, x_4$ và ta có $x_1 + x_2 + x_3 + x_4 \ge 4$.*

**Hướng dẫn.** Vì phương trình $ax^2 + bx + c = 0$ có hai nghiệm dương nên:
$$\begin{cases} a \ne 0 \\ \Delta_1 = b^2 - 4ac \ge 0 \\ P_1 = \dfrac{c}{a} > 0 \\ S_1 = -\dfrac{b}{a} > 0 \end{cases}$$
Lúc đó phương trình $cx^2 + bx + a = 0$ có:
$$\begin{cases} c \ne 0 \\ \Delta_2 = b^2 - 4ac = \Delta_1 \\ P_2 = \dfrac{a}{c} \\ S_2 = -\dfrac{b}{c} = -\dfrac{b}{a}\cdot\dfrac{a}{c} \end{cases} \Rightarrow \begin{cases} c \ne 0 \\ \Delta_2 \ge 0 \\ P_2 > 0 \\ S_2 > 0 \end{cases}$$
nên phương trình (2) cũng có hai nghiệm dương $x_3, x_4$. Ta có:
$$x_1 + x_2 + x_3 + x_4 \ge 2\sqrt{x_1 x_2} + 2\sqrt{x_3 x_4} \ge 2\sqrt{2\sqrt{x_1 x_2}\cdot 2\sqrt{x_3 x_4} } = 4\sqrt{\sqrt{\frac{c}{a} }\cdot\sqrt{\frac{a}{c} } } = 4.$$
Vậy $x_1 + x_2 + x_3 + x_4 \ge 4$.

**Thí dụ 6.** *Cho ba số $a, b, c$ phân biệt và $c \ne 0$. Biết rằng hai phương trình $x^2 + ax + bc = 0$ và $x^2 + bx + ca = 0$ có một nghiệm chung duy nhất. Chứng minh hai nghiệm còn lại của hai phương trình là nghiệm của phương trình $x^2 + cx + ab = 0$.*

**Hướng dẫn.** Xét hai phương trình:
$$x^2 + ax + bc = 0 \quad (1) \qquad \text{và} \qquad x^2 + bx + ca = 0 \quad (2).$$
Gọi $x_0$ là nghiệm chung duy nhất của (1) và (2); $x_1$ là nghiệm còn lại của (1); $x_2$ là nghiệm còn lại của (2). Ta có:
$$x_0^2 + ax_0 + bc = 0 \text{ và } x_0^2 + bx_0 + ca = 0 \Rightarrow (a - b)x_0 - c(a - b) = 0 \Rightarrow x_0 = c \quad (\text{vì } a - b \ne 0).$$
Dùng định lý Viète cho phương trình (1) và (2) ta có:
$$\begin{cases} x_0 + x_1 = -a \\ x_0 x_1 = bc \end{cases} \quad \text{và} \quad \begin{cases} x_0 + x_2 = -b \\ x_0 x_2 = ca \end{cases} \Rightarrow \begin{cases} 2x_0 + x_1 + x_2 = -a - b & (3) \\ x_0^2 x_1 x_2 = abc^2 & (4) \\ x_0(x_1 + x_2) = c(a + b) & (5) \end{cases}$$
Từ (4) và (5) ta có (vì $x_0 = c \ne 0$):
$$\begin{cases} P = x_1 x_2 = ab & (6) \\ S = x_1 + x_2 = a + b & (7) \end{cases}$$
Thay (7) vào (3) ta được $2x_0 + a + b = -a - b \Rightarrow a + b = -x_0 = -c$. Suy ra $S = x_1 + x_2 = -c$ (8).

Từ (6) và (8) ta thấy $x_1, x_2$ là nghiệm của phương trình $x^2 - Sx + P = 0$, tức là nghiệm của phương trình $x^2 + cx + ab = 0$.

**Thí dụ 7.** *Cho hai phương trình:*
$$ax^2 + bx + c = 0\ (a \ne 0)\ (1); \qquad mx^2 + nx + p = 0\ (m \ne 0)\ (2).$$
*Chứng minh rằng nếu ít nhất một trong hai phương trình trên vô nghiệm thì phương trình sau luôn luôn có nghiệm:*
$$(an - bm)x^2 + 2(ap - cm)x + bp - cn = 0 \quad (3).$$
*(Đề thi vào lớp 10 THPT chuyên Lê Hồng Phong, TP. Hồ Chí Minh, năm học 2003–2004)*

**Hướng dẫn.** Giả sử phương trình (1) vô nghiệm, suy ra $\Delta_1 = b^2 - 4ac < 0$.

Đặt $A = an - bm;\ B = ap - cm;\ C = bp - cn$. Ta được:
$$cA - bB + aC = acn - bcm - abp + bcm + abp - can = 0 \quad (4).$$
Phương trình (3) trở thành $Ax^2 + 2Bx + C = 0$ (5).
- Nếu $A = 0$ thì từ (4) ta có $aC - bB = 0 \Leftrightarrow C = \dfrac{b}{a}B$. Phương trình (5) trở thành $2Bx + \dfrac{b}{a}B = 0$ (6).
  - Nếu $B = 0$ thì phương trình (6) có nghiệm $x \in \mathbb{R}$.
  - Nếu $B \ne 0$ thì phương trình (6) có nghiệm $x = -\dfrac{b}{2a}$.
  Vì vậy phương trình (5) (do đó phương trình (3)) luôn luôn có nghiệm.
- Nếu $A \ne 0$ thì từ (5) ta có $\Delta' = B^2 - AC$.
  - Nếu $AC \le 0 \Rightarrow \Delta' \ge 0$, suy ra phương trình (5) luôn luôn có nghiệm.
  - Nếu $AC > 0$, ta có $b^2 - 4ac < 0 \Rightarrow b^2 < 4ac \Rightarrow b^2 AC < 4acAC$.
    Từ (4) ta có $bB = cA + aC \Rightarrow b^2 B^2 = (cA + aC)^2 \ge 4acAC > b^2 AC \Rightarrow b^2(B^2 - AC) > 0 \Rightarrow \begin{cases} b^2 > 0 \\ B^2 - AC > 0 \end{cases}$.
    Như thế $\Delta' > 0$, suy ra phương trình (5) (do đó phương trình (3)) luôn luôn có nghiệm.

**Thí dụ 8.** *Cho các phương trình $x^2 + bx + c = 0$ (1) và $x^2 + b_1 x + c_1 = 0$ (2) trong đó $b, c, b_1, c_1$ là những số nguyên sao cho $(b - b_1)^2 + (c - c_1)^2 > 0$. Chứng minh rằng nếu cả hai phương trình có một nghiệm chung thì hai nghiệm thứ hai của hai phương trình trên là hai số nguyên phân biệt.*
*(Đề thi Vô địch Toán Tây Ban Nha, năm 1988)*

**Hướng dẫn.** Gọi $x_0$ là nghiệm chung và $x_1, x_2$ lần lượt là hai nghiệm còn lại của (1) và (2). Theo hệ thức Viète ta có:
$$\begin{cases} x_0 + x_1 = -b \\ x_0 x_1 = c \end{cases} \quad \text{và} \quad \begin{cases} x_0 + x_2 = -b_1 \\ x_0 x_2 = c_1 \end{cases}$$
Nếu $x_1 = x_2 \Rightarrow \begin{cases} b = b_1 \\ c = c_1 \end{cases}$ (trái giả thiết $(b - b_1)^2 + (c - c_1)^2 > 0$), suy ra $x_1 \ne x_2;\ b \ne b_1$.

Vì $x_0$ là nghiệm chung nên $x_0 = \dfrac{c_1 - c}{b - b_1} \in \mathbb{Q}$. Xét $f(x) = x^2 + bx + c$ có hệ số $x^2$ là $1$, hệ số nguyên nên nghiệm hữu tỉ $x_0 \in \mathbb{Z} \Rightarrow \begin{cases} x_1 = -b - x_0 \in \mathbb{Z} \\ x_2 = -b_1 - x_0 \in \mathbb{Z} \end{cases}$, do $b \ne b_1 \Rightarrow x_1 \ne x_2$. Do đó $x_1, x_2$ là hai số nguyên phân biệt.

**Thí dụ 9.** *Cho phương trình $x^2 - 97x + a = 0$ có các nghiệm là lũy thừa bậc $4$ của các nghiệm của phương trình $x^2 - x + b = 0$. Hãy tính $a$.*

**Hướng dẫn.** Gọi $x_1, x_2$ là hai nghiệm của phương trình $x^2 - x + b = 0$. Theo giả thiết $x_1^4, x_2^4$ là hai nghiệm của phương trình $x^2 - 97x + a = 0$. Điều kiện để hai phương trình có nghiệm là $b \le \dfrac{1}{4};\ a \le \dfrac{9409}{4}$. Theo hệ thức Viète ta có:
$$\begin{cases} x_1 + x_2 = 1 \\ x_1 x_2 = b \end{cases} \quad \text{và} \quad \begin{cases} x_1^4 + x_2^4 = 97 \\ x_1^4 x_2^4 = a \end{cases}$$
Khi đó $x_1^2 + x_2^2 = 1 - 2b;\ x_1^4 + x_2^4 = (1 - 2b)^2 - 2b^2$. Suy ra:
$$(1 - 2b)^2 - 2b^2 = 97 \Leftrightarrow b^2 - 2b - 48 = 0 \Leftrightarrow \left[\begin{aligned} b &= -6 \text{ (nhận)} \\ b &= 8 \text{ (loại)} \end{aligned}\right.$$
Với $b = -6 \Rightarrow x_1 x_2 = -6 \Rightarrow a = (x_1 x_2)^4 = 1296$.

**Thí dụ 10.** *Cho $a, b, c$ là các số thực phân biệt sao cho các phương trình $x^2 + ax + 1 = 0$ và $x^2 + bx + c = 0$ có nghiệm chung, đồng thời các phương trình $x^2 + x + a = 0$ và $x^2 + cx + b = 0$ cũng có nghiệm chung. Hãy tính tổng $a + b + c$.*
*(Đề thi vào lớp 10 THPT Năng khiếu, ĐHQG TP. Hồ Chí Minh, năm 2001)*

**Hướng dẫn.** Gọi $x_0$ là nghiệm chung của $x^2 + ax + 1 = 0$ và $x^2 + bx + c = 0$:
$$\begin{cases} x_0^2 + ax_0 + 1 = 0 \\ x_0^2 + bx_0 + c = 0 \end{cases} \Rightarrow x_0 = \frac{c - 1}{a - b} \quad (\text{do } a \ne b).$$
Tương tự, gọi $x_1$ là nghiệm chung của $x^2 + x + a = 0$ và $x^2 + cx + b = 0$:
$$\begin{cases} x_1^2 + x_1 + a = 0 \\ x_1^2 + cx_1 + b = 0 \end{cases} \Rightarrow x_1 = \frac{a - b}{c - 1}.$$
Vậy $x_1 = \dfrac{1}{x_0} \ne 0$. Thay $x_1 = \dfrac{1}{x_0}$ vào phương trình $x^2 + x + a = 0$, ta được:
$$\left(\frac{1}{x_0}\right)^2 + \frac{1}{x_0} + a = 0 \Leftrightarrow ax_0^2 + x_0 + 1 = 0 \quad (1).$$
Ta lại có $x_0^2 + ax_0 + 1 = 0$ (2). Lấy (1) trừ (2) ta được:
$$(a - 1)(x_0^2 - x_0) = 0 \Leftrightarrow (a - 1)(x_0 - 1) = 0 \quad (\text{vì } x_0 \ne 0).$$
Nếu $a = 1$ thì phương trình $x^2 + ax + 1 = 0$ vô nghiệm (trái giả thiết). Vậy $a \ne 1$, do đó $x_0 = 1$.

Suy ra $x_1 = \dfrac{1}{x_0} = 1$ và do $x_1$ là nghiệm của phương trình $x^2 + x + a = 0$ nên $a = -x_1^2 - x_1 = -2$. Ta lại có $x_0^2 + bx_0 + c = 0$, suy ra $b + c = -1$. Do đó $a + b + c = -2 + (-1) = -3$.

**Thí dụ 11.** *Cho bốn số $a, b, c, d$ thỏa mãn $ab + 2(b + c + d) = c(a + b)$. Chứng minh rằng trong ba phương trình sau đây có ít nhất một phương trình có nghiệm:*
$$x^2 - ax + b = 0 \quad (1); \qquad x^2 - bx + c = 0 \quad (2); \qquad x^2 - cx + d = 0 \quad (3).$$

**Hướng dẫn.** Ta có $\Delta_1 = a^2 - 4b;\ \Delta_2 = b^2 - 4c;\ \Delta_3 = c^2 - 4d$. Giả sử cả ba phương trình trên đều vô nghiệm, khi đó $a^2 + b^2 + c^2 < 4(b + c + d)$. Suy ra:
$$ab + 2(b + c + d) > ab + \frac{a^2 + b^2 + c^2}{2} = \frac{(a + b)^2 + c^2}{2} \ge c(a + b) \quad (\text{Cauchy}),$$
trái với giả thiết $ab + 2(b + c + d) = c(a + b)$. Vậy trong ba phương trình trên phải có ít nhất một phương trình có nghiệm.

**Thí dụ 12.** *Cho phương trình $x^2 + ax + b = 0$ có hai nghiệm $c$ và $d$, phương trình $x^2 + cx + d = 0$ có hai nghiệm $a$ và $b$. Tính $a, b, c, d$ (biết rằng các số đó đều khác $0$).*

**Hướng dẫn.** Áp dụng hệ thức Viète vào các phương trình đã cho ta được:
$$\begin{cases} c + d = -a & (1) \\ cd = b & (2) \end{cases} \quad \text{và} \quad \begin{cases} a + b = -c & (3) \\ ab = d & (4) \end{cases}$$
Từ (1) suy ra $a + c = -d$. Từ (3) suy ra $a + c = -b$. Do đó $b = d$.
Từ (2), do $b = d \ne 0$, ta có $c = 1$. Từ (4), do $b = d \ne 0$, ta có $a = 1$.
Thay $a = c = 1$ vào (1), ta được $d = -2$, suy ra $b = -2$.

**Thí dụ 13.** *Giả sử bốn số thực $a, b, c, d$ đôi một khác nhau và thỏa mãn đồng thời hai điều kiện sau:*
*i) Phương trình $x^2 - 2cx - 5d = 0$ có hai nghiệm là $a$ và $b$.*
*ii) Phương trình $x^2 - 2ax - 5b = 0$ có hai nghiệm là $c$ và $d$.*
*Chứng minh rằng:*
*a) $a - c = c - b = d - a$;*
*b) $a + b + c + d = 30$.*
*(Đề thi vào lớp 10 THPT chuyên ĐHSP Hà Nội, năm học 2010–2011)*

**Hướng dẫn.**

a) Theo hệ thức Viète ta có:
$$\begin{cases} a + b = 2c & (1) \\ ab = -5d & (2) \\ c + d = 2a & (3) \\ cd = -5b & (4) \end{cases}$$
Từ (1) và (3) suy ra $a - c = c - b = d - a$.

b) Đặt $a - c = c - b = d - a = x \Rightarrow \begin{cases} c = a - x \\ b = c - x \\ d = a + x \end{cases} \Rightarrow a + b + c + d = 4a - 2x$.

Từ (2) suy ra $a(a - 2x) = -5(a + x) \Rightarrow a^2 - 2ax = -5a - 5x$ (5).
Từ (4) suy ra $(a - x)(a + x) = -5(a - 2x) \Rightarrow a^2 - x^2 = -5a + 10x$ (6).

Từ (5) và (6) suy ra $x^2 - 2ax = -15x$. Theo giả thiết $a \ne c$ nên $x \ne 0$, suy ra:
$$x - 2a = -15 \Rightarrow x = 2a - 15 \Rightarrow a + b + c + d = 4a - 2(2a - 15) = 30.$$

**Thí dụ 14.** *Cho các phương trình:*
$$x^2 + ax + 1 = 0 \quad (1); \qquad x^2 + bx + 1 = 0 \quad (2); \qquad x^2 + cx + 1 = 0 \quad (3).$$
*Biết rằng tích một nghiệm của phương trình (1) và một nghiệm của phương trình (2) là nghiệm của phương trình (3). Chứng minh rằng $a^2 + b^2 + c^2 + abc = 4$.*

**Hướng dẫn.** Gọi $x_1, x_2$ lần lượt là nghiệm của phương trình (1), (2) sao cho tích $x_1 x_2$ là nghiệm của phương trình (3). Khi đó:
$$\begin{cases} x_1 + \dfrac{1}{x_1} = -a & (4) \\ x_2 + \dfrac{1}{x_2} = -b & (5) \\ x_1 x_2 + \dfrac{1}{x_1 x_2} = -c & (6) \end{cases}$$
Nhân (4) và (5) vế theo vế và kết hợp với (6) ta được $\dfrac{x_1}{x_2} + \dfrac{x_2}{x_1} = ab + c$. Từ (4) và (5) suy ra:
$$\begin{cases} x_1^2 + \dfrac{1}{x_1^2} = a^2 - 2 \\ x_2^2 + \dfrac{1}{x_2^2} = b^2 - 2 \end{cases}$$
$$\Rightarrow (a^2 - 2)(b^2 - 2) = \left(x_1^2 + \frac{1}{x_1^2}\right)\left(x_2^2 + \frac{1}{x_2^2}\right) = \left(x_1 x_2 + \frac{1}{x_1 x_2}\right)^2 + \left(\frac{x_1}{x_2} + \frac{x_2}{x_1}\right)^2 - 4,$$
hay $(a^2 - 2)(b^2 - 2) = c^2 + (ab + c)^2 - 4 \Leftrightarrow a^2 + b^2 + c^2 + abc = 4$.

**Thí dụ 15.** *Chứng minh rằng nếu phương trình $ax^2 + bx + c = x\ (a \ne 0)$ vô nghiệm thì phương trình $a(ax^2 + bx + c)^2 + b(ax^2 + bx + c) + c = x$ cũng vô nghiệm.*
*(Trích Sách Bài tập Toán 9 – tập 2)*

**Hướng dẫn.** Đặt $f(x) = ax^2 + bx + c$. Vì phương trình $ax^2 + (b - 1)x + c = 0$ vô nghiệm nên $\Delta = (b - 1)^2 - 4ac < 0$. Khi đó:
$$f(x) - x = ax^2 + (b - 1)x + c = a\left[\left(x + \frac{b - 1}{2a}\right)^2 + \frac{4ac - (b - 1)^2}{4a^2}\right].$$
Ta thấy $f(x) - x$ luôn cùng dấu với $a$ vì biểu thức trong móc vuông luôn dương (do $4ac - (b - 1)^2 > 0$).
- Nếu $a > 0$ thì $f(x) - x > 0$ hay $f(x) > x$ với mọi giá trị của $x$. Từ đó suy ra $a[f(x)]^2 + bf(x) + c > f(x) > x$ với mọi giá trị của $x$. Vậy không thể có giá trị nào của $x$ để $a[f(x)]^2 + bf(x) + c = x$.
- Lập luận tương tự cho trường hợp $a < 0$.

**Thí dụ 16.** *Chứng minh rằng hai phương trình bậc hai $ax^2 + bx + c = 0$ và $cx^2 + bx + a = 0$ ($a \ne \pm c$) có một nghiệm chung duy nhất khi và chỉ khi $\lvert b \rvert = \lvert a + c \rvert$.*

**Hướng dẫn.**
- **Nếu hai phương trình bậc hai $ax^2 + bx + c = 0$ (1) và $cx^2 + bx + a = 0$ (2) có một nghiệm chung duy nhất thì $\lvert b \rvert = \lvert a + c \rvert$.**
  Giả sử $x_0$ là nghiệm chung của hai phương trình, ta có:
  $$ax_0^2 + bx_0 + c = cx_0^2 + bx_0 + a \Leftrightarrow x_0^2 = \frac{a - c}{a - c} = 1 \Rightarrow x_0 = \pm 1.$$
  - Nếu $x_0 = 1$, ta có $a + b + c = 0 \Rightarrow b = -(a + c)$.
  - Nếu $x_0 = -1$, ta có $a - b + c = 0 \Rightarrow b = a + c$.
  Do đó $\lvert b \rvert = \lvert a + c \rvert$.
- **Nếu $\lvert b \rvert = \lvert a + c \rvert$ thì hai phương trình bậc hai (1) và (2) có một nghiệm chung duy nhất.**
  Thật vậy, nếu $b = -(a + c)$ thì phương trình (1) và (2) có dạng:
  $$ax^2 - (a + c)x + c = 0 \quad \text{có nghiệm } x_1 = 1;\ x_2 = \frac{c}{a}.$$
  $$cx^2 - (a + c)x + a = 0 \quad \text{có nghiệm } x_1 = 1;\ x'_2 = \frac{a}{c}.$$
  Vậy hai phương trình có một nghiệm chung duy nhất là $x = 1$ ($x_2 \ne x'_2$ vì $a \ne \pm c$). Lập luận tương tự cho trường hợp $b = a + c$.
