---
layout: thtt_article
title: "Giải phương trình nhờ hệ phương trình"
slug: "01-giai-phuong-trinh-nho-he-phuong-trinh"
section: "Dành cho các bạn Trung học cơ sở"
author: "Lê Quốc Hán"
issue: 209
month: 11
year: 1994
magazine_pages: "1"
lang: vi
permalink: /thtt/209/01-giai-phuong-trinh-nho-he-phuong-trinh/
---

Ý tưởng của phương pháp «Giải hệ phương trình bằng phương pháp thế» là sử dụng các phép biến đổi tương đương hay phép biến đổi hệ quả để đưa đến một phương trình chỉ còn một ẩn số. Trong bài báo này, tôi xin trao đổi với các bạn con đường ngược lại: làm tăng số ẩn của phương trình.

### Thí dụ 1

Giải phương trình:

$$\sqrt[4]{x} + \sqrt[4]{97 - x} = 5.$$

Nhận thấy ngay: nếu ta giải phương trình này bằng phương pháp thông thường thì không hi vọng thành công. Để ý rằng tổng các biểu thức dưới dấu căn là hằng số nên ta hãy đặt

$$\sqrt[4]{x} = u, \qquad \sqrt[4]{97 - x} = v$$

và đưa phương trình đã cho về hệ

$$\begin{cases}
u + v = 5 \\
u^4 + v^4 = 97 \\
u, v \ge 0.
\end{cases}$$

Giải hệ này bằng cách đặt $u + v = S$, $uv = P$ và chú ý $u^4 + v^4 = (S^2 - 2P)^2 - 2P^2$ ta có:

$$\left[\begin{aligned}
u_1 = 2 &\Rightarrow x_1 = 16 \\
u_2 = 3 &\Rightarrow x_2 = 81.
\end{aligned}\right.$$

Ta xét một thí dụ khó hơn:

### Thí dụ 2

Cho hình vuông $ABCD$ cạnh bằng $a$ và hai điểm $M, N$ chuyển động trên $2$ cạnh $BC$ và $CD$ sao cho $\widehat{MAN} = 45^\circ$. Tìm giá trị lớn nhất và nhỏ nhất của diện tích tam giác $AMN$.

**Giải.** Ta đưa vào các ẩn mới: $BM = u$, $DN = v$ ($0 \le u, v \le a$) *(1)*.

Khi đó:

$$S_{\triangle AMN} = S_{ABCD} - S_{ABM} - S_{ADN} - S_{CMN}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/209/figures/fig-01-h1.svg' | relative_url }}" alt="Hình vuông ABCD cạnh a, M trên BC, N trên CD, góc MAN bằng 45 độ và điểm E trên tia đối của tia BC sao cho BE = v">
  <figcaption>Hình vẽ Thí dụ 2</figcaption>
</figure>

$$= a^2 - \frac{1}{2}au - \frac{1}{2}av - \frac{1}{2}(a - u)(a - v) = \frac{1}{2}(a^2 - uv). \qquad (2)$$

Ta cần tìm thêm sự liên hệ giữa $u$ và $v$. Muốn vậy, kéo dài $MB$ một đoạn $BE = v$. Khi đó $\triangle ABE = \triangle ADN$ (c.g.c) $\Rightarrow AE = AN$ và $\widehat{A}_1 = \widehat{A}_3 \Rightarrow \widehat{EAM} = \widehat{A}_1 + \widehat{A}_2 = \widehat{A}_3 + \widehat{A}_2 = 45^\circ$ (vì $\widehat{MAN} = 45^\circ$ theo giả thiết) $\Rightarrow \triangle AME = \triangle AMN$ (c.g.c) $\Rightarrow MN = ME = u + v$. Trong $\triangle CMN$ ta có:

$$MN^2 = CM^2 + CN^2 \Leftrightarrow (u + v)^2 = (a - u)^2 + (a - v)^2 \Leftrightarrow a(u + v) = a^2 - uv. \qquad (3)$$

Ta đặt $u + v = t$ thì từ $(3)$ suy ra $uv = a^2 - at$ và từ $(2)$ suy ra

$$S_{\triangle AMN} = \frac{at}{2}$$

(do đó việc tìm giá trị lớn nhất và nhỏ nhất của $S_{\triangle AMN}$ được chuyển sang việc tìm giá trị lớn nhất và nhỏ nhất của $t$).

Từ hệ

$$\begin{cases}
u + v = t \\
uv = a^2 - at
\end{cases}$$

ta suy ra $u$ và $v$ là hai nghiệm của phương trình bậc hai

$$X^2 - tX + a^2 - at = 0. \qquad (4)$$

Điều kiện cần và đủ để $(4)$ có nghiệm là

$$\Delta \ge 0 \Leftrightarrow t^2 + 4at - 4a^2 \ge 0 \Leftrightarrow t \ge 2a(\sqrt{2} - 1), \quad \text{vì } t \ge 0.$$

Khi $t = 2a(\sqrt{2} - 1)$ thì $(4)$ có nghiệm kép $t_1 = t_2 = a(\sqrt{2} - 1) \Rightarrow u = v = a(\sqrt{2} - 1)$ thỏa mãn điều kiện $(1)$, nên $t_{\min} = 2a(\sqrt{2} - 1)$

$$\Rightarrow \min S_{\triangle AMN} = a^2(\sqrt{2} - 1), \quad \text{đạt được khi và chỉ khi } u = v = a(\sqrt{2} - 1).$$

Ta lại có: $at = a^2 - uv \le a^2$, vì $u, v \ge 0 \Rightarrow t \le a$.

Khi $t = a$ thì $(4)$ có hai nghiệm $t_1 = a$, $t_2 = 0$

$$\Rightarrow \left[\begin{aligned}
u_1 &= a,\; v_1 = 0 \\
u_2 &= 0,\; v_2 = a
\end{aligned}\right.$$

cùng thỏa mãn điều kiện $(1)$.

Vậy $t_{\max} = a \Rightarrow \max S_{\triangle AMN} = \dfrac{a^2}{2}$ đạt được khi và chỉ khi $M \equiv B, N \equiv C$ hay $M \equiv C, N \equiv D$.

### Bài tập tự luyện

Xin mời bạn hãy dùng phương pháp nêu trên để giải các bài tập sau:

- **Bài tập 1.** Đơn giản biểu thức

$$A = \sqrt[3]{20 + 14\sqrt{2}} + \sqrt[3]{20 - 14\sqrt{2}}.$$

- **Bài tập 2.** Giải phương trình:

$$\sqrt[4]{5x + 71} - \sqrt[4]{5x + 6} = 1.$$

- **Bài tập 3.** Cho tam giác đều $ABC$ nội tiếp đường tròn $O$, bán kính bằng $1$ và một đường thẳng quay quanh $O$ cắt hai cạnh $AB$ và $AC$ tại $M$ và $N$. Tìm giá trị lớn nhất và nhỏ nhất của diện tích tam giác $AMN$.

**Đáp số:**
- Bài tập 1: $A = 2$. *(Ghi chú biên tập: với $\sqrt[3]{20 + 14\sqrt{2}} = 2 + \sqrt{2}$ và $\sqrt[3]{20 - 14\sqrt{2}} = 2 - \sqrt{2}$, giá trị đúng của $A$ là $4$.)*
- Bài tập 2: $x = 2$.

**Hướng dẫn bài tập 3:** Đặt $AM = u$, $AN = v$ ($0 \le u, v \le \sqrt{3}$), dùng công thức tính đường phân giác trong $AO$ của tam giác $AMN$ để suy ra hệ thức:

$$\frac{1}{u} + \frac{1}{v} = \sqrt{3}.$$

*Lê Quốc Hán*
