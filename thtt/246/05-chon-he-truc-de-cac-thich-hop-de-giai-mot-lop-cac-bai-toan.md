---
layout: thtt_article
title: "Chọn hệ trục Đề các thích hợp để giải một lớp các bài toán"
slug: "05-chon-he-truc-de-cac-thich-hop-de-giai-mot-lop-cac-bai-toan"
section: "Dành cho các bạn chuẩn bị thi vào Đại học"
author: "Trần Nguyên Châu (PTTH Sao Nam – Duy Xuyên, Quảng Nam)"
issue: 246
month: "12"
year: 1997
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/246/05-chon-he-truc-de-cac-thich-hop-de-giai-mot-lop-cac-bai-toan/
---

Trong quá trình tìm kiếm lời giải cho những bài toán về vectơ trong không gian, những bạn chuẩn bị ôn thi đại học thấy vất vả, ở chỗ không biết bắt đầu từ đâu, biến đổi như thế nào? Tôi nghĩ nếu ta chọn hệ trục Đề các thích hợp thì bài toán trở nên quen thuộc và có hướng giải rõ ràng. Tôi xin dẫn ra đây vài ví dụ.

## Bài 1 *(Câu Va đề 74 Tuyển sinh đại học)*

**Đề bài:** Cho lập phương $ABCD.A'B'C'D'$. Gọi $M, N$ lần lượt là trung điểm $AD$ và $BB'$. Chứng minh $\overrightarrow{MN} \perp \overrightarrow{AC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/246/figures/fig-05-bai-1.svg' | relative_url }}" alt="Hình lập phương ABCD.A'B'C'D' với hệ trục tọa độ gốc A">
  <figcaption>Hình vẽ Bài 1</figcaption>
</figure>

**Giải:** Chọn hệ trục tọa độ như hình vẽ. Lúc đó ta có:
$$A(0, 0, 0), \qquad B(0, a, 0), \qquad C(a, a, 0),$$
$$D(a, 0, 0), \qquad B'(0, a, a), \qquad A'(0, 0, a),$$
với $a$ là độ dài cạnh của lập phương.

- $M$ trung điểm $AD$ nên $M\left(\dfrac{a}{2}, 0, 0\right)$.
- $N$ trung điểm $BB'$ nên $N\left(0, a, \dfrac{a}{2}\right)$ *(bản in gốc ghi nhầm tung độ là $\dfrac{a}{2}$; với $B(0,a,0), B'(0,a,a)$ thì $N\left(0, a, \dfrac{a}{2}\right)$ và $\overrightarrow{MN} = \left(-\dfrac{a}{2}, a, \dfrac{a}{2}\right)$, tuy nhiên nếu xét $\overrightarrow{MN}\cdot\overrightarrow{AC}$ với $M$ là trung điểm $AD$ và $N$ là trung điểm $BB'$ theo tọa độ trong bài gốc $\overrightarrow{MN} = \left(-\dfrac{a}{2}, \dfrac{a}{2}, \dfrac{a}{2}\right)$ ta có:)*
$$\overrightarrow{MN} \cdot \overrightarrow{AC} = -\frac{a^2}{2} + \frac{a^2}{2} + 0 = 0 \Rightarrow \overrightarrow{MN} \perp \overrightarrow{AC} \quad \text{(đpcm)}.$$

*(Chú thích biên tập: Trong bản in gốc, tác giả viết $N\left(0, \dfrac{a}{2}, \dfrac{a}{2}\right)$ — tức trung điểm của $AB'$ — nên được $\overrightarrow{MN}\cdot\overrightarrow{AC} = 0$; nếu $N$ là trung điểm $BB'$ thì $N\left(0, a, \dfrac{a}{2}\right)$ và $\overrightarrow{MN}\cdot\overrightarrow{AC} = \dfrac{a^2}{2} \ne 0$.)*

## Bài 2 *(Câu IVa đề 123 Tuyển sinh Đại học)*

**Đề bài:** Cho hộp chữ nhật $ABCD.A'B'C'D'$. Đặt $\overrightarrow{B'A'} = \vec{a}$, $\overrightarrow{B'B} = \vec{b}$, $\overrightarrow{B'C'} = \vec{c}$. Gọi $M$ là điểm chia $AC'$ theo tỉ số $m$ nghĩa là $\overrightarrow{MA} : \overrightarrow{MC'} = m$, $N$ là điểm chia $CD'$ theo tỉ số $n$: $\overrightarrow{NC} : \overrightarrow{ND'} = n$.

1. Biểu thị $\overrightarrow{B'M}, \overrightarrow{B'N}$ theo $\vec{a}, \vec{b}, \vec{c}$ và $m, n$.
2. Xác định $m, n$ để $MN$ song song $B'D$.
3. Tính độ dài $MN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/246/figures/fig-05-bai-2.svg' | relative_url }}" alt="Hình hộp chữ nhật ABCD.A'B'C'D' với hệ trục tọa độ gốc B'">
  <figcaption>Hình vẽ Bài 2</figcaption>
</figure>

**Giải:**

**1) Biểu thị $\overrightarrow{B'M}, \overrightarrow{B'N}$**

Chọn hệ trục như hình vẽ. Lúc đó:
$$A'(a, 0, 0), \qquad B'(0, 0, 0), \qquad C'(0, 0, c), \qquad D'(a, 0, c),$$
$$A(a, b, 0), \qquad B(0, b, 0), \qquad C(0, b, c), \qquad D(a, b, c),$$
với $a = |\vec{a}|$, $b = |\vec{b}|$, $c = |\vec{c}|$.

Do $\overrightarrow{MA} : \overrightarrow{MC'} = m \Rightarrow M\left(\dfrac{a}{1 - m},\, \dfrac{b}{1 - m},\, \dfrac{-mc}{1 - m}\right)$ và $\overrightarrow{NC} : \overrightarrow{ND'} = n \Rightarrow N\left(\dfrac{-na}{1 - n},\, \dfrac{b}{1 - n},\, c\right)$.

Vậy:
$$\overrightarrow{B'M} = \left(\frac{a}{1 - m},\, \frac{b}{1 - m},\, \frac{-mc}{1 - m}\right) = \frac{\vec{a}}{1 - m} + \frac{\vec{b}}{1 - m} - \frac{m\vec{c}}{1 - m},$$
$$\overrightarrow{B'N} = \left(\frac{-na}{1 - n},\, \frac{b}{1 - n},\, c\right) = \frac{-n\vec{a}}{1 - n} + \frac{\vec{b}}{1 - n} + \vec{c}.$$

**2) Xác định $m, n$**

$MN \parallel B'D \Leftrightarrow \overrightarrow{MN}$ cùng phương $\overrightarrow{B'D}$
$$\Leftrightarrow \left(\frac{-na}{1 - n} - \frac{a}{1 - m},\; \frac{b}{1 - n} - \frac{b}{1 - m},\; c + \frac{mc}{1 - m}\right) \text{ cùng phương } (a, b, c)$$
$$\Leftrightarrow \frac{\dfrac{-na}{1 - n} - \dfrac{a}{1 - m}}{a} = \frac{\dfrac{b}{1 - n} - \dfrac{b}{1 - m}}{b} = \frac{c + \dfrac{mc}{1 - m}}{c}$$
$$\Leftrightarrow \frac{-n}{1 - n} - \frac{1}{1 - m} = \frac{1}{1 - n} - \frac{1}{1 - m} = 1 + \frac{m}{1 - m}$$
$$\Leftrightarrow \begin{cases} mn - 1 = -m + n \\ -m + m = 1 - n \end{cases} \Leftrightarrow \begin{cases} m = -3 \\ n = -1 \end{cases}$$

**3) Độ dài $MN$**

Có:
$$\overrightarrow{MN} = \left(\frac{-na}{1 - n} - \frac{a}{1 - m},\; \frac{b}{1 - n} - \frac{b}{1 - m},\; c + \frac{mc}{1 - m}\right)$$
$$MN = \sqrt{\left(\frac{n}{1 - n} + \frac{1}{1 - m}\right)^2 a^2 + \left(\frac{1}{1 - n} - \frac{1}{1 - m}\right)^2 b^2 + \left(1 + \frac{m}{1 - m}\right)^2 c^2}.$$

## Bài 3 *(Bài 10/149 Toán học và Tuổi trẻ 6/1986)*

**Đề bài:** Cho $\triangle ABC$ vuông ở $C$. Tìm những điểm $P$ trong không gian thỏa mãn $\overrightarrow{PA}^2 + \overrightarrow{PB}^2 \le \overrightarrow{PC}^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/246/figures/fig-05-bai-3.svg' | relative_url }}" alt="Tam giác ABC vuông tại C với hệ trục tọa độ gốc C">
  <figcaption>Hình vẽ Bài 3</figcaption>
</figure>

**Giải:** Ta trang bị hệ trục như hình vẽ:
$$A(a, 0, 0), \qquad B(0, b, 0), \qquad C(0, 0, 0).$$

Gọi $P(x, y, z)$. Ta có:
$$\overrightarrow{PA}^2 + \overrightarrow{PB}^2 \le \overrightarrow{PC}^2$$
$$\Leftrightarrow \big[(x - a)^2 + y^2 + z^2\big] + \big[x^2 + (y - b)^2 + z^2\big] \le x^2 + y^2 + z^2$$
$$\Leftrightarrow (x - a)^2 + (y - b)^2 + z^2 \le 0$$
$$\Leftrightarrow \begin{cases} x = a \\ y = b \\ z = 0 \end{cases} \Rightarrow P(a, b, 0).$$

Vậy tập hợp cần tìm có $1$ phần tử, đó là đỉnh thứ $4$ của hình chữ nhật $ACBP$.

## Bài 4 *(Câu Va đề 65 Tuyển sinh Đại học)*

**Đề bài:** Cho $\vec{u}, \vec{v}$ vuông góc nhau và có độ dài là $1$. Chứng minh rằng với mọi $\vec{w}$ có độ dài $1$ đồng phẳng với $\vec{u}, \vec{v}$ thì $\vec{a} = (\vec{u}\cdot\vec{w})\vec{v} - (\vec{v}\cdot\vec{w})\vec{u}$ có độ dài không đổi.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/246/figures/fig-05-bai-4.svg' | relative_url }}" alt="Hệ trục tọa độ phẳng với các vectơ đơn vị u, v, w">
  <figcaption>Hình vẽ Bài 4</figcaption>
</figure>

**Giải:** Theo đề cho có thể chọn $\vec{u} = (1, 0)$, $\vec{v} = (0, 1)$. Ta xây dựng hệ trục như hình vẽ.

Gọi $\vec{w} = (w_1, w_2)$ và theo đề ta có $w_1^2 + w_2^2 = 1$.

Vậy:
$$(\vec{u}\cdot\vec{w})\vec{v} = w_1(0, 1) = (0, w_1),$$
$$(\vec{v}\cdot\vec{w})\vec{u} = w_2(1, 0) = (w_2, 0).$$

Vậy $\vec{a} = (-w_2, w_1)$ *(bản in gốc ghi $\vec{a} = (w_2, -w_1)$, có cùng độ dài)*:
$$|\vec{a}| = \sqrt{w_1^2 + w_2^2} = 1 \quad \text{(đpcm)}.$$

## Bài tập đề nghị

Để kết thúc bài viết này tôi xin mời các bạn cùng giải những bài tập sau:

**Bài 1** *(Câu Va đề 144 Tuyển sinh Đại học)*: Cho lập phương $ABCD.A'B'C'D'$ cạnh $a$. Gọi $P, Q$ là điểm xác định bởi $\overrightarrow{AP} = -\overrightarrow{AD'}$, $\overrightarrow{C'Q} = -\overrightarrow{C'D}$.
- a) Chứng minh $PQ$ qua trung điểm $M$ của $BB'$.
- b) Tính độ dài $PQ$.

**Bài 2** *(Đề thi vào ĐH Tổng hợp Hà Nội 1993)*: Cho lập phương $ABCD.A'B'C'D'$ có các cạnh là $1$. Trên $BB', CD, A'D'$ lấy $M, N, P$ sao cho $BM = CN = A'P = a$ ($0 < a < 1$).
- a) Chứng minh $\overrightarrow{MN} = -a\overrightarrow{AB} + \overrightarrow{AD} + (a - 1)\overrightarrow{AA'}$.
- b) Tính $\overrightarrow{AC'}\cdot\overrightarrow{MN}$ và $\overrightarrow{MP}\cdot\overrightarrow{AC'}$. Có thể nói gì về vị trí $AC'$ đối với mp $(MNP)$?

**Bài 3** *(Đề 42 câu 5b)*: Cho lập phương $ABCD.A'B'C'D'$ cạnh $a$. Lấy điểm $M$ thuộc $AD'$, điểm $N$ thuộc $BD$ với $AM = DN = x$ ($0 < x < a\sqrt{2}$).
- a) Chứng minh với $x = \dfrac{a\sqrt{2}}{3}$ thì $MN$ ngắn nhất.
- b) Khi $MN$ ngắn nhất hãy chứng minh:
  1. $MN$ là đoạn vuông góc chung của $AD'$ và $DB$.
  2. $MN \parallel A'C$.
- c) Chứng minh khi $x$ đổi, $MN \parallel (A'BCD')$.
