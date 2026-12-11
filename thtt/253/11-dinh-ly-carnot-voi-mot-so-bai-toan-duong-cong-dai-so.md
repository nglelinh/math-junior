---
layout: thtt_article
title: "Định lý Carnot với một số bài toán đường cong đại số"
slug: "11-dinh-ly-carnot-voi-mot-so-bai-toan-duong-cong-dai-so"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Lê Hữu Dũng (PTTH Lê Quý Đôn, Hà Nội)"
issue: 253
month: "07"
year: 1998
magazine_pages: "23–24"
pages: "23–24"
lang: vi
permalink: /thtt/253/11-dinh-ly-carnot-voi-mot-so-bai-toan-duong-cong-dai-so/
---

## A. Định lí Carnot (dạng tổng quát của định lí Mênêlauýt)

**1)** Cho đường cong bậc $2$:
$$F(x, y) = ax^2 + 2bxy + cy^2 + 2dx + 2ey + f = 0 \quad (\mathcal{C}).$$
$A_i, B_i, C_i$ ($i = 1, 2$) lần lượt chia cạnh $BC, CA, AB$ của $\triangle ABC$ theo tỉ số $\alpha_i, \beta_i, \gamma_i$ ($A_i, B_i, C_i \ne$ đỉnh). Vậy thì:
$$A_i, B_i, C_i \in (\mathcal{C}) \iff \alpha_1 \alpha_2 \beta_1 \beta_2 \gamma_1 \gamma_2 = 1. \tag{1}$$

### Chứng minh

**Thuận:** Ta có:
$$x_{A_i} = \frac{x_B - \alpha_i x_C}{1 - \alpha_i}, \qquad y_{A_i} = \frac{y_B - \alpha_i y_C}{1 - \alpha_i}.$$

$$A_i \in (\mathcal{C}) \iff F\left(\frac{x_B - \alpha_i x_C}{1 - \alpha_i},\; \frac{y_B - \alpha_i y_C}{1 - \alpha_i}\right) = 0$$
$\Rightarrow \alpha_1, \alpha_2$ là nghiệm của phương trình (biến $\alpha$):
$$F\left(\frac{x_B - \alpha x_C}{1 - \alpha},\; \frac{y_B - \alpha y_C}{1 - \alpha}\right) = 0$$
$$\iff a\left(\frac{x_B - \alpha x_C}{1 - \alpha}\right)^2 + 2b\left(\frac{x_B - \alpha x_C}{1 - \alpha}\right)\left(\frac{y_B - \alpha y_C}{1 - \alpha}\right) + \dots + 2e\left(\frac{y_B - \alpha y_C}{1 - \alpha}\right) + f = 0$$
$$\iff F(x_C, y_C)\alpha^2 + \dots + F(x_B, y_B) = 0.$$

Theo định lí Vi-ét:
$$\alpha_1 \alpha_2 = \frac{F(x_B, y_B)}{F(x_C, y_C)}.$$

Tương tự:
$$\beta_1 \beta_2 = \frac{F(x_C, y_C)}{F(x_A, y_A)}, \qquad \gamma_1 \gamma_2 = \frac{F(x_A, y_A)}{F(x_B, y_B)}.$$

Nhân ba đẳng thức lại ta suy ra $\alpha_1 \alpha_2 \beta_1 \beta_2 \gamma_1 \gamma_2 = 1$ (1).

**Đảo:** Giả sử $A_i, B_i, C_i$ thỏa (1). Gọi $(\mathcal{C})$ là đường bậc $2$ qua $A_1, A_2, B_1, B_2, C_1$ và $(\mathcal{C})$ cắt $AB$ ở $C'_2 \ne C_2$. $C'_2$ chia $AB$ theo tỉ số $\gamma'_2$; theo phần thuận:
$$\alpha_1 \alpha_2 \beta_1 \beta_2 \gamma_1 \gamma'_2 = 1.$$
So sánh với (1) $\Rightarrow \gamma_2 = \gamma'_2 \Rightarrow C'_2 \equiv C_2$.

**2)** Đường cong đại số bậc $n$ không qua đỉnh nào của $\triangle ABC$ và cắt mỗi cạnh $BC, CA, AB$ ở $n$ điểm $A_i, B_i, C_i$ ($i = 1, 2, \dots, n$) chia $BC, CA, AB$ theo tỉ số $\alpha_i, \beta_i, \gamma_i$ thì:
$$\prod_{i=1}^n \alpha_i \beta_i \gamma_i = 1. \tag{2}$$

*Chứng minh.* Tương tự phần trên.

**3)** Với $n = 1$ ta có định lí Mênêlauýt.

## B. Áp dụng

### Bài toán 1
Elip $(E)$ cắt cạnh $BC, CA, AB$ của $\triangle ABC$ ở $A_1, A_2;\; B_1, B_2;\; C_1, C_2$. Chứng minh rằng nếu $AA_1, BB_1, CC_1$ đồng quy thì $AA_2, BB_2, CC_2$ cũng vậy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/253/figures/fig-11-bai-1.svg' | relative_url }}" alt="Hình vẽ Bài toán 1: Elip (E) cắt ba cạnh của tam giác ABC">
  <figcaption>Hình vẽ Bài toán 1</figcaption>
</figure>

**Giải.** Áp dụng định lí Carnot với $n = 2$.
$AA_1, BB_1, CC_1$ đồng quy $\Rightarrow \alpha_1 \beta_1 \gamma_1 = -1$ (định lí Céva), nên từ (1) $\Rightarrow \alpha_2 \beta_2 \gamma_2 = -1 \Rightarrow AA_2, BB_2, CC_2$ đồng quy (định lí Céva).

### Bài toán 2
Parabol $(P)$ tiếp xúc cạnh $BC, CA, AB$ của $\triangle ABC$ lần lượt ở $A', B', C'$. Chứng minh $AA', BB', CC'$ đồng quy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/253/figures/fig-11-bai-2.svg' | relative_url }}" alt="Hình vẽ Bài toán 2: Parabol (P) tiếp xúc ba cạnh tam giác ABC">
  <figcaption>Hình vẽ Bài toán 2</figcaption>
</figure>

**Giải.** Áp dụng định lí Carnot với $n = 2$ và $A_1 \equiv A_2 \equiv A',\; B_1 \equiv B_2 \equiv B',\; C_1 \equiv C_2 \equiv C' \Rightarrow \alpha_1 = \alpha_2,\; \beta_1 = \beta_2,\; \gamma_1 = \gamma_2$, nên từ (1) suy ra $(\alpha_1 \beta_1 \gamma_1)^2 = 1 \Rightarrow \alpha_1 \beta_1 \gamma_1 = -1$ (do ba tiếp điểm không thẳng hàng) $\Rightarrow$ đpcm.

### Bài toán 3
$A_1, B_1, C_1 \in$ đường $y = ax^3 + bx^2 + cx + d$ $(\mathcal{C})$. Tiếp tuyến của $(\mathcal{C})$ tại $A_1, B_1, C_1$ lần lượt cắt $(\mathcal{C})$ tại điểm thứ hai $A_2, B_2, C_2$. Chứng minh nếu $A_1, B_1, C_1$ thẳng hàng thì $A_2, B_2, C_2$ cũng vậy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/253/figures/fig-11-bai-3.svg' | relative_url }}" alt="Hình vẽ Bài toán 3: Đường cong bậc ba với ba tiếp tuyến tại A1, B1, C1">
  <figcaption>Hình vẽ Bài toán 3</figcaption>
</figure>

**Giải.** Gọi $A, B, C$ là giao điểm của từng cặp tiếp tuyến như hình vẽ. Áp dụng định lí Carnot với $n = 3$, $A_1 \equiv A_3,\; B_1 \equiv B_3,\; C_1 \equiv C_3 \Rightarrow \alpha_1 = \alpha_3,\; \beta_1 = \beta_3,\; \gamma_1 = \gamma_3$, ta có:
$$\alpha_1 \alpha_2 \alpha_3 \beta_1 \beta_2 \beta_3 \gamma_1 \gamma_2 \gamma_3 = 1 \Rightarrow (\alpha_1 \beta_1 \gamma_1)^2 \alpha_2 \beta_2 \gamma_2 = 1. \tag{2}$$

$A_1, B_1, C_1$ thẳng hàng $\Rightarrow \alpha_1 \beta_1 \gamma_1 = 1$, nên từ (2) $\Rightarrow \alpha_2 \beta_2 \gamma_2 = 1 \Rightarrow$ $A_2, B_2, C_2$ thẳng hàng (đpcm).

### Bài toán 4
Chứng minh nếu đồ thị $(\mathcal{C})$ của hàm số:
$$y(x) = \frac{ax^2 + bx + c}{a'x^2 + b'x + c'} = \frac{u}{v} \tag{*}$$
có $3$ điểm uốn thì chúng thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/253/figures/fig-11-bai-4.svg' | relative_url }}" alt="Hình vẽ Bài toán 4: Ba điểm uốn thẳng hàng A1, B1, C1">
  <figcaption>Hình vẽ Bài toán 4</figcaption>
</figure>

**Giải.** Gọi $A_1, B_1, C_1$ là $3$ điểm uốn có hoành độ $x_1, x_2, x_3$. Phương trình tiếp tuyến tại $A_1$ là:
$$y = y'(x_1)(x - x_1) + y_1 \quad (d).$$

Hoành độ giao điểm của $(d)$ với $(\mathcal{C})$ thỏa mãn:
$$y(x) - y'(x_1)(x - x_1) - y_1 = 0 \tag{3}$$
$$\iff f(x) = 0 \tag{4}$$
với $f(x) = u - \big[y'(x_1)(x - x_1) + y_1\big]v$ là đa thức bậc $3$ theo $x$.

$f(x)$ có nghiệm $x = x_1 \Rightarrow f(x) = (x - x_1)g(x)$ với $g(x)$ là đa thức bậc $2$.
$$\Rightarrow f'(x) = g(x) + (x - x_1)g'(x). \tag{5}$$

Do $(*)$ ta chứng minh được $f'(x_1) = 0$, nên từ (5) $\Rightarrow g(x_1) = 0 \Rightarrow g(x) = (x - x_1)h(x)$ ($h(x)$ là đa thức bậc $1$).
$$\Rightarrow f(x) = (x - x_1)^2 h(x)$$
$$\Rightarrow f''(x) = 2h(x) + 4(x - x_1)h'(x). \tag{6}$$

Do $A_1$ là điểm uốn nên $y''(x_1) = 0 \Rightarrow f''(x_1) = 0$, nên từ (6) $\Rightarrow h(x_1) = 0 \Rightarrow h(x) = A(x - x_1)$.
$$\Rightarrow f(x) = A(x - x_1)^3 \Rightarrow \text{(4) có nghiệm bội } 3 \Rightarrow \text{tiếp tuyến tại } A_1 \text{ cắt } (\mathcal{C}) \text{ tại } 3 \text{ điểm trùng nhau } \equiv A_1.$$

Tương tự các tiếp tuyến tại $B_1, C_1$ cũng cắt $(\mathcal{C})$ tại $3$ điểm trùng nhau. Gọi $A, B, C$ là các giao điểm của từng cặp tiếp tuyến tại $A_1, B_1, C_1$. Áp dụng định lí Carnot cho $(\mathcal{C})$ (đường cong đại số bậc $n = 3$) với $\alpha_1 = \alpha_2 = \alpha_3,\; \beta_1 = \beta_2 = \beta_3,\; \gamma_1 = \gamma_2 = \gamma_3$, ta có:
$$\alpha_1^3 \beta_1^3 \gamma_1^3 = 1 \Rightarrow \alpha_1 \beta_1 \gamma_1 = 1 \Rightarrow A_1, B_1, C_1 \text{ thẳng hàng.}$$

## C. Bài tập đề nghị

**Bài 5.** Cho lục giác $ABCDEF$ nội tiếp trong conic $(\mathcal{C})$. Chứng minh $3$ giao điểm của các cặp cạnh đối thẳng hàng *(Định lí Pascal)*.

**Bài 6.** Hypecbol $(H)$ cắt cạnh $AB, BC, CD, DA$ của tứ giác lồi $ABCD$ lần lượt ở $M_1, M_2;\; N_1, N_2;\; P_1, P_2;\; Q_1, Q_2$. Chứng minh nếu $M_1 N_1, P_1 Q_1, AC$ đồng quy thì $M_2 N_2, P_2 Q_2, AC$ đồng quy hoặc song song.

**Bài 7.** Chứng minh $y = \dfrac{(x + 1)^3}{x^2 - x + 1}$ có $3$ điểm uốn thẳng hàng. Hãy tổng quát hóa bài toán.

**Bài 8.** Cho đường $y = ax^4 + bx^3 + cx^2 + dx + e$ $(\mathcal{C})$ có tiếp tuyến kép $(d)$ tiếp xúc $(\mathcal{C})$ tại $2$ điểm phân biệt $A, B$. Giả sử $1$ cát tuyến $\Delta \parallel d$ cắt $(\mathcal{C})$ tại $M, N, P, Q$ phân biệt ($N, P$ giữa $M$ và $Q$). Tiếp tuyến tại $M$ và $Q$ lần lượt cắt $d$ ở $R, S$. Chứng minh $AR = BS$.
