---
layout: thtt_article
title: "Lời giải bài thi toán quốc tế lần thứ 43 (IMO 2002)"
slug: "04-loi-giai-bai-thi-toan-quoc-te-lan-thu-43"
section: "Các kì thi toán"
author: "Vũ Đình Hòa (Viện Công nghệ thông tin)"
issue: 306
month: "12"
year: 2002
magazine_pages: "4–6, tiếp tr. 2"
pages: "4–6, 2"
lang: vi
permalink: /thtt/306/04-loi-giai-bai-thi-toan-quoc-te-lan-thu-43/
---

Kì thi Toán quốc tế lần thứ 43 (IMO 2002) diễn ra tại Glasgow (Vương quốc Anh). Dưới đây là đề thi và lời giải tóm tắt của cả $6$ bài toán.

## Bài 1

*Cho số nguyên dương $n$. Gọi $T$ là tập các điểm $(x, y)$ nguyên không âm thỏa $x + y < n$. Mỗi điểm của $T$ được tô đỏ hoặc xanh sao cho nếu $(x, y)$ đỏ thì mọi $(x', y') \in T$ với $x' \le x, y' \le y$ cũng đỏ. Một $X$-tập gồm $n$ điểm xanh có hoành độ đôi một khác nhau, một $Y$-tập gồm $n$ điểm xanh có tung độ đôi một khác nhau. Chứng minh số $X$-tập bằng số $Y$-tập.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/306/figures/fig-05-imo2002-bai1.svg' | relative_url }}" alt="Hình 1 — Miền các điểm đỏ trong tam giác x + y < n">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Nếu không có điểm đỏ thì khẳng định hiển nhiên đúng. Khi có ít nhất một điểm đỏ, gọi $a_i$ là số điểm xanh có hoành độ $i$ và $b_i$ là số điểm xanh có tung độ $i$. Số $X$-tập là $a_0 a_1 \cdots a_{n-1}$ và số $Y$-tập là $b_0 b_1 \cdots b_{n-1}$.

Gọi $(x_1, y_1), \dots, (x_k, y_k)$ là các "góc ngoài" của miền đỏ, tức các điểm đỏ mà $(x_i + 1, y_i)$ và $(x_i, y_i + 1)$ (nếu thuộc $T$) đều xanh *(Hình 1)*.
1. Nếu tồn tại $i_0$ sao cho $x_{i_0} + y_{i_0} = n - 1$ thì $a_{x_{i_0}} = b_{y_{i_0}} = 0$, cả hai tích đều bằng $0$.
2. Nếu $x_i + y_i \ne n - 1$ với mọi $i \le k$, tính trực tiếp ta có số $X$-tập là:
   $$\frac{(n - 1 - y_1)!}{(n - 2 - y_1 - x_1)!} \cdot \frac{(n - 2 - y_2 - x_1)!}{(n - 2 - y_2 - x_2)!} \cdots \frac{(n - 2 - y_k - x_{k-1})!}{(n - 2 - y_k - x_k)!}(n - 1 - x_k)!.$$
   Tương tự, số $Y$-tập là:
   $$\frac{(n - 1 - x_k)!}{(n - 2 - y_k - x_k)!} \cdot \frac{(n - 2 - y_k - x_{k-1})!}{(n - 2 - y_{k-1} - x_{k-1})!} \cdots \frac{(n - 2 - y_2 - x_1)!}{(n - 2 - y_1 - x_1)!}(n - 1 - y_1)!,$$
   hai biểu thức hoàn toàn bằng nhau!

## Bài 2

*Cho đường tròn $\Gamma$ tâm $O$ đường kính $BC$, điểm $A \in \Gamma$ sao cho $0^\circ < \widehat{AOB} < 120^\circ$. $D$ là điểm chính giữa cung $\wideparen{AB}$ không chứa $C$. Đường thẳng qua $O$ song song $DA$ cắt $AC$ tại $I$. Trung trực của $OA$ cắt $\Gamma$ tại $E, F$. Chứng minh $I$ là tâm đường tròn nội tiếp $\triangle CEF$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/306/figures/fig-06-imo2002-bai2.svg' | relative_url }}" alt="Hình 2 — Đường tròn đường kính BC và tâm nội tiếp I của tam giác CEF">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải** *(Hình 2)*. Vì $0^\circ < \widehat{AOB} < 120^\circ$ nên $A$ và $C$ khác phía so với $EF$. Do $EF$ là trung trực của $OA$ nên $AE = AF = OE = OF = R$, suy ra $CA$ là phân giác góc $\widehat{ECF}$ $(*)$.

Vì $D$ là trung điểm cung $\wideparen{AB}$ nên $DO \perp AB$, đồng thời $AC \perp AB$ ($BC$ là đường kính), kết hợp $OI \parallel DA$ suy ra $ADOI$ là hình bình hành $\Rightarrow AI = DO = R$. Do đó $AI = AE = AF$ $(**)$.

Ta có $\widehat{AFI} = \widehat{AFE} + \widehat{EFI} = \widehat{ACE} + \widehat{EFI}$ và $\widehat{AIF} = \widehat{IFC} + \widehat{ICF}$. Từ $(*)$ và $(**)$ suy ra $\widehat{EFI} = \widehat{IFC}$, tức $FI$ là phân giác góc $\widehat{EFC}$. Vậy $I$ là tâm đường tròn nội tiếp $\triangle EFC$.

## Bài 3

*Tìm tất cả các cặp số nguyên $m, n \ge 3$ sao cho tồn tại vô hạn số nguyên dương $a$ mà $\dfrac{a^m + a - 1}{a^n + a^2 - 1}$ nhận giá trị nguyên.*

**Lời giải.** Đặt $f(x) = x^m + x - 1$, $g(x) = x^n + x^2 - 1$ và chia đa thức $f(x) = q(x)g(x) + r(x)$ ($\deg r < \deg g$). Do $\dfrac{r(x)}{g(x)} \to 0$ khi $x \to \infty$ nhưng lại nhận giá trị nguyên tại vô hạn $x \in \mathbb{Z}^+$, buộc $r(x) \equiv 0$, tức $g(x) \mid f(x)$.

Vì $g(0) = -1$ và $g(1) = 1$, $g(x)$ có nghiệm $\alpha \in (0, 1)$, suy ra $f(\alpha) = 0$. Mặt khác:
$$f(x) = g(x)x^{m-n} + (1 - x)\left(x^{m-n+1} + x^{m-n} - 1\right).$$
Vì $g(1) \ne 0$ nên $h(x) = x^{m-n+1} + x^{m-n} - 1$ phải chia hết cho $g(x)$. Nếu $m - n \ge n$ thì $0 < h(\alpha) < g(\alpha)$, vô lí! Do đó $m < 2n$, suy ra $m - n + 1 \le n$. Để $h(x)$ là bội của $g(x)$ thì bắt buộc $m - n + 1 = n$ và $m - n = 2$, dẫn đến $m = 5, n = 3$. Thử lại: $x^5 + x - 1 = (x^2 - x + 1)(x^3 + x^2 - 1)$, thỏa mãn.

## Bài 4

*Cho $n > 1$ có tất cả các ước nguyên dương là $1 = d_1 < d_2 < \dots < d_k = n$. Đặt $D = d_1 d_2 + d_2 d_3 + \dots + d_{k-1} d_k$.*
*(a) Chứng minh $D < n^2$.*
*(b) Tìm tất cả $n$ sao cho $D \mid n^2$.*

**Lời giải.**
a) Chia hai vế cho $n^2$ và dùng tính chất ghép cặp $d_i d_{k+1-i} = n$:
$$\frac{D}{n^2} = \frac{d_1}{n}\cdot\frac{d_2}{n} + \dots + \frac{d_{k-1}}{n}\cdot\frac{d_k}{n} = \frac{1}{d_k d_{k-1}} + \dots + \frac{1}{d_2 d_1} \le \left(\frac{1}{d_{k-1}} - \frac{1}{d_k}\right) + \dots + \left(\frac{1}{d_1} - \frac{1}{d_2}\right) = 1 - \frac{1}{d_k} < 1.$$
Do đó $D < n^2$.

b) Nếu $n = p$ là số nguyên tố thì $D = 1 \cdot p = p$ là ước của $p^2$. Nếu $n$ là hợp số với ước nguyên tố nhỏ nhất $p$, thì $d_k = n$, $d_2 = p$, $d_{k-1} = \dfrac{n}{p}$, nên $D > d_{k-1}d_k = \dfrac{n^2}{p}$. Kết hợp với $D < n^2$, ta có $\dfrac{n^2}{p} < D < n^2$, nên $D$ không thể là ước của $n^2$. Vậy $n$ là mọi số nguyên tố.

## Bài 5

*Tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn:*
$$\big(f(x) + f(z)\big)\big(f(y) + f(t)\big) = f(xy - zt) + f(xt + yz) \qquad \forall x, y, z, t \in \mathbb{R} \qquad (*).$$

**Lời giải.** Thay $x = y = z = 0$ vào $(*)$ được $2f(0)\big(f(0) + f(t)\big) = 2f(0) \;(1)$. Cho $t = 0$ suy ra $4f(0)^2 = 2f(0)$, nên $f(0) = 0$ hoặc $f(0) = \dfrac{1}{2}$.
1. Nếu $f(0) = \dfrac{1}{2}$: từ $(1)$ suy ra $f(t) \equiv \dfrac{1}{2}$ (thử lại thỏa mãn).
2. Nếu $f(0) = 0$: thay $z = t = 0$ vào $(*)$ cho $f(x)f(y) = f(xy) \;(2)$, đặc biệt $f(1) \in \{0, 1\}$.
   - *2a)* $f(1) = 0 \Rightarrow f(x) \equiv 0$ (thỏa mãn).
   - *2b)* $f(1) = 1$: thay $x = 0, y = t = 1$ vào $(*)$ được $2f(z) = f(-z) + f(z) \Rightarrow f(-z) = f(z)$ (hàm chẵn). Với mọi $x \ge 0$, $f(x) = f(\sqrt{x})^2 \ge 0 \;(3)$. Bằng quy nạp và tính nhân $(2)$, ta được $f(x) = x^2$ với mọi $x \in \mathbb{Q}$.

   Thay $t = x, z = y$ vào $(*)$ được $\big(f(x) + f(y)\big)^2 = f(x^2 + y^2)$, kết hợp $(3)$ suy ra $f(x^2 + y^2) \ge f(x^2)$, tức $f$ không giảm trên $[0, +\infty)$. Xấp xỉ mọi $x \ge 0$ bằng hai dãy hữu tỉ $u_i \nearrow x$ và $v_i \searrow x$, ta có $x^2 = \lim u_i^2 \le f(x) \le \lim v_i^2 = x^2$, suy ra $f(x) = x^2\;\forall x \in \mathbb{R}$ (thỏa mãn).

Vậy có đúng $3$ hàm thỏa mãn: $f(x) \equiv 0$, $f(x) \equiv \dfrac{1}{2}$, và $f(x) = x^2$.

## Bài 6

*Cho $n \ge 3$ đường tròn $\Gamma_1, \dots, \Gamma_n$ bán kính $1$ trên mặt phẳng với tâm $O_1, \dots, O_n$, sao cho không có đường thẳng nào có điểm chung với quá hai đường tròn. Chứng minh:*
$$\sum_{1 \le i < j \le n} \frac{1}{O_i O_j} \le \frac{(n - 1)\pi}{4}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/306/figures/fig-07-imo2002-bai6-h3.svg' | relative_url }}" alt="Hình 3 — Hai dây PR và QS cắt nhau tại X trong đường tròn Omega">
  <figcaption>Hình 3</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/306/figures/fig-08-imo2002-bai6-h4.svg' | relative_url }}" alt="Hình 4 — Hai hình tròn đơn vị Ci, Cj nằm trong hình tròn lớn Omega">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Trước hết, với hai dây $PR, QS$ cắt nhau tại $X$ trong đường tròn $\Omega$ bán kính $\rho$ sao cho $\widehat{PXQ} = \widehat{RXS} = 2\alpha$ *(Hình 3)*, tổng độ dài hai cung là $\wideparen{PQ} + \wideparen{RS} = 4\alpha\rho \;(1)$.

Từ giả thiết, các hình tròn đã cho đôi một rời nhau. Phủ tất cả chúng bởi một hình tròn lớn $\Omega$ bán kính $\rho$ *(Hình 4)*. Với mỗi cặp $C_i, C_j$, gọi $2\alpha$ là góc giữa hai tiếp tuyến chung trong $PR, QS$. Ta có $\sin\alpha = \dfrac{2}{O_i O_j} \le \alpha$, suy ra $\wideparen{PQ} + \wideparen{RS} = 4\alpha\rho \ge \dfrac{8\rho}{O_i O_j}$, hay:
$$\frac{1}{O_i O_j} \le \frac{\wideparen{PQ} + \wideparen{RS}}{8\rho} \qquad (2).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/306/figures/fig-09-imo2002-bai6-h5.svg' | relative_url }}" alt="Hình 5 — Tia tiếp tuyến TU quay quanh điểm T trên đường tròn Omega">
  <figcaption>Hình 5</figcaption>
</figure>

Xét tổng $S$ độ dài tất cả các cung ứng với mọi cặp $i < j$. Lấy điểm $T \in \Omega$ bất kì và quay tia tiếp tuyến $TU$ quanh $T$ *(Hình 5)*. Giả sử tia lần lượt quét qua $C_1, C_2, \dots, C_n$. Vì không có đường thẳng nào cắt quá $2$ hình tròn, $T$ thuộc tối đa $n - 1$ cung ứng với các cặp kề nhau $(C_1, C_2), \dots, (C_{n-1}, C_n)$. Do đó mỗi điểm trên $\Omega$ được phủ nhiều nhất $n - 1$ lần, suy ra $S \le (n - 1)\cdot 2\pi\rho$. Từ $(2)$:
$$\sum_{1 \le i < j \le n} \frac{1}{O_i O_j} \le \frac{S}{8\rho} \le \frac{(n - 1)\cdot 2\pi\rho}{8\rho} = \frac{(n - 1)\pi}{4}.$$
