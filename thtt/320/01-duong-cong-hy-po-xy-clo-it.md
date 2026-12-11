---
layout: thtt_article
title: "Đường cong Hy-pô-xy-clô-it"
slug: "01-duong-cong-hy-po-xy-clo-it"
section: "Bìa 2"
author: "Trần Đình Viện (Hà Nội)"
issue: 320
month: "02"
year: 2004
magazine_pages: "Bìa 2 & tr. 2–3"
pages: "Bìa 2 & tr. 2–3"
lang: vi
permalink: /thtt/320/01-duong-cong-hy-po-xy-clo-it/
---

Tạp chí Toán học và Tuổi trẻ số 316 (10/2003) đã giới thiệu đường cong Ê-pi-xy-clô-it. Trong số này chúng tôi xin giới thiệu một đường cong có cách xây dựng tương tự: đường cong Hy-pô-xy-clô-it.

## 1. Định nghĩa

Trong mặt phẳng với hệ tọa độ Đề-các vuông góc $Oxy$ cho đường tròn cố định $\mathscr{C}$ tâm $O$ bán kính $OA = a$. Xét đường tròn $\mathscr{C}'$ tâm $O'$ bán kính $O'A' = b$ ($b < a$) tiếp xúc trong với đường tròn $\mathscr{C}$ và $M$ là một điểm xác định trên đường tròn $\mathscr{C}'$.

*Khi đường tròn $\mathscr{C}'$ lăn không trượt bên trong đường tròn $\mathscr{C}$ mà $\mathscr{C}'$ luôn tiếp xúc với $\mathscr{C}$ thì quỹ đạo (đường đi) của điểm $M$ vạch nên một đường cong, gọi là đường Hy-pô-xy-clô-it.*

## 2. Phương trình

Giả sử tại thời điểm ban đầu hai đường tròn $\mathscr{C}'$ và $\mathscr{C}$ tiếp xúc trong tại $A(a; 0)$ và $M$ trùng với $A$. Khi $\mathscr{C}'$ lăn không trượt trên $\mathscr{C}$ (bên trong $\mathscr{C}$) đến vị trí có tiếp điểm $N$ thuộc $OO'$, lúc đó góc $(OA, ON) = t$ (radian) (tính cả số vòng quay). Tại vị trí này lập hệ trục tọa độ $O'x'y'$ bằng cách cho hệ trục tọa độ $Oxy$ tịnh tiến theo vec-tơ $\overrightarrow{OO'}$. Đường tròn $\mathscr{C}'$ cắt tia $O'x'$ tại $A'$ và cắt tia đối của $O'x'$ tại $B'$ (h. 1). Đặt góc $(O'M, O'N) = v$ (radian) và góc $(O'A', O'M) = u$ (radian).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/figures/hypocycloid-h1.svg' | relative_url }}" alt="Hình 1 — Thiết lập phương trình đường cong Hy-pô-xy-clô-it">
  <figcaption>Hình 1</figcaption>
</figure>

Ta có $(O'A', O'N) + (O'N, O'M) + (O'M, O'A') = 2m\pi \ (m \in \mathbb{Z})$ và $(O'A', O'N) = (OA, ON) + 2n\pi \ (n \in \mathbb{Z})$ nên $(OA, ON) + (O'N, O'M) + (O'M, O'A') = 2s\pi \ (s \in \mathbb{Z})$ hay
$$t - v - u = 2s\pi \qquad (1)$$

Vì $\mathscr{C}'$ lăn không trượt trên $\mathscr{C}$ nên độ dài $d(\widehat{MN})$ của cung $\widehat{MN}$ bằng độ dài $d(\widehat{AN})$ của cung $\widehat{AN}$ (tính cả số vòng quay của $v, t$), nên $bv = d(\widehat{MN}) = d(\widehat{AN}) = at \Rightarrow v = \dfrac{a}{b}t$. Đặt $k = \dfrac{a}{b}$ được $v = kt \ (2)$ với $k > 1$. Từ (1) và (2) tính được
$$u = (1 - k)t - 2s\pi \qquad (3)$$

Ta có $\overrightarrow{OO'} = \big((a-b)\cos t;\; (a-b)\sin t\big)$.

Từ (3) có $\overrightarrow{O'M} = (b\cos u;\; b\sin u) = \big(b\cos(k-1)t;\; -b\sin(k-1)t\big)$.

Gọi $(x, y)$ là tọa độ của $M$ trong hệ tọa độ $Oxy$ thì $\overrightarrow{OM} = (x, y)$. Từ hệ thức vec-tơ $\overrightarrow{OM} = \overrightarrow{OO'} + \overrightarrow{O'M}$ suy ra được phương trình theo tham số $t$ của đường cong Hy-pô-xy-clô-it là:
$$(\mathscr{H}): \begin{cases} x = (a-b)\cos t + b\cos(k-1)t \\ y = (a-b)\sin t - b\sin(k-1)t \end{cases} \qquad (4)$$
với $t \in \mathbb{R}, \ k = \dfrac{a}{b} > 1$.

Khi vẽ đường cong $\mathscr{H}$ dựa vào hệ thức (4) ứng với mỗi giá trị của $t$ ta xác định được tọa độ $(x, y)$ của điểm $M$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/figures/hypocycloid-h2-h5.svg' | relative_url }}" alt="Các dạng đường cong Hy-pô-xy-clô-it với k=3, k=5, k=15/4, k=9/2">
  <figcaption>Hình 2 ($k = 3$), Hình 3 ($k = 5$), Hình 4 ($k = 15/4$) và Hình 5 ($k = 9/2$)</figcaption>
</figure>

## 3. Một số dạng đường cong Hy-pô-xy-clô-it

Dựa vào phương trình (4) ta thấy đường cong $\mathscr{H}$ nhận trục hoành làm trục đối xứng và hình dạng của $\mathscr{H}$ phụ thuộc vào hệ số $k$ ($k > 1$).

- Nếu $k = 2$ thì $\mathscr{H}$ là đường kính $AB$ của đường tròn $\mathscr{C}$.
- Nếu $k \ge 3$ và là số nguyên thì hình $\mathscr{H}$ gồm $k$ cung bằng nhau (không cắt nhau) mà nếu lấy một cung chắn $\dfrac{1}{k}$ đường tròn $\mathscr{C}$ rồi quay một góc bằng $\dfrac{t \cdot 360^\circ}{k}$ ($t = 1, 2, \dots, k-1$) quanh tâm $O$ của đường tròn $\mathscr{C}$ thì được tất cả $k - 1$ cung còn lại (xem hình 2 và hình 3).
- Nếu $k = \dfrac{n}{m}$ là phân số tối giản, $m \ge 2$ thì hình $\mathscr{H}$ gồm $n$ cung bằng nhau (cắt nhau) mà nếu lấy một cung chắn $\dfrac{m}{n}$ đường tròn $\mathscr{C}$ rồi quay một góc bằng $\dfrac{t \cdot m \cdot 360^\circ}{n}$ ($t = 1, 2, \dots, n-1$) quanh tâm $O$ của đường tròn $\mathscr{C}$ thì được tất cả $n - 1$ cung còn lại (xem các hình 4, 5 ở trên và các hình H6–H10 ở bìa 1).

## 4. Mối liên hệ giữa hai đường Ê-pi-xy-clô-it và Hy-pô-xy-clô-it

Ta xét quỹ đạo của $M$ thuộc $\mathscr{C}'$ khi đường tròn $\mathscr{C}'$ bán kính $b$ lăn không trượt bên ngoài đường tròn $\mathscr{C}$ bán kính $a$ (với $b > a$) mà $\mathscr{C}'$ luôn tiếp xúc với $\mathscr{C}$. Lập luận hoàn toàn như trên, đặt $d = b - a$ hay $b = a + d$, thay vào phương trình (4) được
$$\begin{cases} x = -d\cos t + (a+d)\cos\dfrac{d}{a+d}t \\ y = -d\sin t + (a+d)\sin\dfrac{d}{a+d}t \end{cases} \qquad (5)$$

Đặt $\varphi = \dfrac{d}{a+d}t$ và $k = \dfrac{a}{d}$ thì phương trình (5) trở thành
$$\begin{cases} x = (a+d)\cos\varphi - d\cos(1+k)\varphi \\ y = (a+d)\sin\varphi - d\sin(1+k)\varphi \end{cases} \qquad (6)$$

Phương trình (6) chính là phương trình của đường Ê-pi-xy-clô-it, đó là quỹ đạo của điểm $M$ trên đường tròn $\mathscr{C}_1$ bán kính $d$ lăn không trượt trên đường tròn $\mathscr{C}$ tâm $O$ bán kính $a$ mà $\mathscr{C}_1$ luôn tiếp xúc ngoài với $\mathscr{C}$ (hình trang 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/figures/hypocycloid-tr3.svg' | relative_url }}" alt="Mối liên hệ giữa đường Ê-pi-xy-clô-it và đường Hy-pô-xy-clô-it">
  <figcaption>Mối liên hệ giữa đường tròn $\mathscr{C}$ bán kính $a$, $\mathscr{C}'$ bán kính $b$ và $\mathscr{C}_1$ bán kính $d = b - a$</figcaption>
</figure>

Như vậy khi đường tròn $\mathscr{C}'$ bán kính $b$ lăn không trượt trên đường tròn $\mathscr{C}$ cố định bán kính $a$ tâm $O$ mà $\mathscr{C}'$ luôn tiếp xúc với $\mathscr{C}$ thì quỹ đạo của điểm xác định $M$ trên $\mathscr{C}'$ là đường Ê-pi-xy-clô-it nếu $\mathscr{C}'$ nằm ngoài $\mathscr{C}$, hoặc là đường Hy-pô-xy-clô-it nếu $\mathscr{C}'$ nằm trong $\mathscr{C}$.
