---
layout: thtt_article
title: "Đường cong Ê-pi-xy-clô-it"
slug: "01-duong-cong-e-pi-xy-clo-it"
section: "Bìa 2"
author: "Trần Đình Viên (Hà Nội)"
issue: 316
month: "10"
year: 2003
magazine_pages: "Bìa 2 & tr. 5"
pages: "Bìa 2 & tr. 5"
lang: vi
permalink: /thtt/316/01-duong-cong-e-pi-xy-clo-it/
---

### 1) Định nghĩa

Trong mặt phẳng với hệ tọa độ Đề-các vuông góc $Oxy$ cho đường tròn cố định $\mathscr{C}$ tâm $O$, bán kính $OA = a$. Xét đường tròn $\mathscr{C}'$ tâm $O'$, bán kính $O'A' = b$ tiếp xúc ngoài với đường tròn $\mathscr{C}$ và một điểm $M$ xác định trên đường tròn $\mathscr{C}'$. Khi cho đường tròn $\mathscr{C}'$ lăn không trượt trên đường tròn $\mathscr{C}$ (mà $\mathscr{C}'$ luôn tiếp xúc ngoài với $\mathscr{C}$) thì quỹ đạo (đường đi) của điểm $M$ vạch nên một đường cong, gọi là *đường Ê-pi-xy-clô-it*.

### 2) Phương trình

Giả sử tại thời điểm ban đầu đường tròn $\mathscr{C}'$ tiếp xúc với đường tròn $\mathscr{C}$ tại điểm $A(a, 0)$ và $M$ trùng với $A$. Cho đường tròn $\mathscr{C}'$ lăn không trượt trên đường tròn $\mathscr{C}$ đến vị trí có tiếp điểm $N$ thuộc $OO'$. Lúc đó góc $(OA, ON) = t$ (radian) (tính cả số vòng quay). Tại vị trí này lập hệ trục tọa độ $O'x'y'$ sao cho $\overrightarrow{O'x'} \uparrow\uparrow \overrightarrow{Ox}$ và $\overrightarrow{O'y'} \uparrow\uparrow \overrightarrow{Oy}$. Đường tròn $\mathscr{C}'$ cắt tia $O'x'$ tại $A'$ và cắt tia đối của $O'x'$ tại $B'$ (hình 1). Đặt góc $(O'N, O'M) = u$ (radian) và góc $(O'M, O'A') = v$ (radian).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/figures/duong-cong-hinh-1-dinh-nghia.svg' | relative_url }}" alt="Hình 1: Định nghĩa đường cong Ê-pi-xy-clô-it">
  <figcaption>Hình 1</figcaption>
</figure>

Ta có $(O'B', O'N) + (O'N, O'M) + (O'M, O'A') = \pi + 2m\pi$, $m \in \mathbb{Z}$. Vì $(OA, ON) = (O'B', O'N) + 2n\pi$, $n \in \mathbb{Z}$ nên $(OA, ON) + (O'N, O'M) + (O'M, O'A') = \pi + 2s\pi$ hay
$$t + u + v = \pi + 2s\pi, \quad s \in \mathbb{Z}. \qquad (1)$$

Vì $\mathscr{C}'$ lăn không trượt trên $\mathscr{C}$ nên ta có độ dài $d(\wideparen{MN})$ của cung $\wideparen{MN}$ bằng độ dài $d(\wideparen{AN})$ của cung $\wideparen{AN}$ (tính cả số vòng quay của $u, t$), hay là
$$bu = d(\wideparen{MN}) = d(\wideparen{AN}) = at \implies u = \frac{a}{b}t.$$
Đặt $k = \dfrac{a}{b}$ được
$$u = kt. \qquad (2)$$

Từ $(1)$ và $(2)$ tính được:
$$-v = (1 + k)t - \pi - 2s\pi. \qquad (3)$$

Ta có: $\overrightarrow{OO'} = \big((a+b)\cos t;\; (a+b)\sin t\big)$.

Từ $(3)$ có $\overrightarrow{O'M} = \big(b\cos(-v);\; b\sin(-v)\big) = \big(-b\cos(1+k)t;\; -b\sin(1+k)t\big)$.

Gọi $(x, y)$ là tọa độ của $M$ trong hệ tọa độ $Oxy$ thì $\overrightarrow{OM} = (x, y)$. Từ hệ thức vectơ $\overrightarrow{OM} = \overrightarrow{OO'} + \overrightarrow{O'M}$ suy ra được phương trình theo tham số $t$ của đường cong Ê-pi-xy-clô-it là:
$$(\mathscr{E}) \begin{cases} x = (a+b)\cos t - b\cos(1+k)t \\ y = (a+b)\sin t - b\sin(1+k)t \end{cases} \quad \text{với } t \in \mathbb{R}. \qquad (4)$$

Khi vẽ đường cong $\mathscr{E}$ dựa vào hệ thức $(4)$, ứng với mỗi giá trị của $t$ ta xác định được tọa độ $(x, y)$ của điểm $M$.

### 3) Một số dạng đường Ê-pi-xy-clô-it

Hình dạng của đường cong $\mathscr{E}$ phụ thuộc vào giá trị của tỉ số $k = a/b$. Xét một số đường cong $\mathscr{E}$ với $k \ge 1$.

**a)** Với $k = 1$, tức là $a = b$, đường cong $\mathscr{E}$ có phương trình
$$\begin{cases} x = 2a\cos t - a\cos 2t \\ y = 2a\sin t - a\sin 2t \end{cases}$$
và giống hình trái tim, gọi là *đường Các-đi-ô-it* (hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/figures/duong-cong-hinh-2-cardioide.svg' | relative_url }}" alt="Hình 2 với k = 1 Đường Cardioide">
  <figcaption>Hình 2 với $k = 1$: Đường Cardioide</figcaption>
</figure>

**b)** Với $k = a/1 = a$ với $a > 1$ là số nguyên thì đường cong $\mathscr{E}$ có phương trình
$$\begin{cases} x = (a+1)\cos t - \cos(a+1)t \\ y = (a+1)\sin t - \sin(a+1)t \end{cases}$$
biểu thị $a$ cánh hoa giống như nhau mà không giao nhau bao quanh đường tròn tâm $O$ (hình 3 với $k = 2$, hình 4 với $k = 3$, hình 5 với $k = 5$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/figures/duong-cong-hinh-3-k2.svg' | relative_url }}" alt="Hình 3 với k = 2">
  <figcaption>Hình 3 với $k = 2$</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/figures/duong-cong-hinh-4-k3.svg' | relative_url }}" alt="Hình 4 với k = 3">
  <figcaption>Hình 4 với $k = 3$</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/figures/duong-cong-hinh-5-k5.svg' | relative_url }}" alt="Hình 5 với k = 5">
  <figcaption>Hình 5 với $k = 5$</figcaption>
</figure>

**c)** Với $k = \dfrac{a}{b}$ với các số nguyên $a > b > 1$ thì đường cong $\mathscr{E}$ biểu thị $a$ cánh hoa chắn $b$ cung tròn của đường tròn $\mathscr{C}$ được chia thành $a$ cung tròn, các cánh hoa này giao nhau (ở bìa 1: hình 6 với $k = 10/3$, hình 7 với $k = 9/2$, hình 8 với $k = 15/4$, hình 9 với $k = 12/5$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/figures/duong-cong-hinh-6-k10-3.svg' | relative_url }}" alt="Hình 6: Epixycloit với k = 10/3">
  <figcaption>Hình 6 (Bìa 1): Epixycloit với $k = 10/3 \approx 3{,}33$</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/figures/duong-cong-hinh-7-k9-2.svg' | relative_url }}" alt="Hình 7: Epixycloit với k = 9/2">
  <figcaption>Hình 7 (Bìa 1): Epixycloit với $k = 9/2 = 4{,}5$</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/figures/duong-cong-hinh-8-k15-4.svg' | relative_url }}" alt="Hình 8: Epixycloit với k = 15/4">
  <figcaption>Hình 8 (Bìa 1): Epixycloit với $k = 15/4 = 3{,}75$</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/figures/duong-cong-hinh-9-k12-5.svg' | relative_url }}" alt="Hình 9: Epixycloit với k = 12/5">
  <figcaption>Hình 9 (Bìa 1): Epixycloit với $k = 12/5 = 2{,}4$</figcaption>
</figure>
