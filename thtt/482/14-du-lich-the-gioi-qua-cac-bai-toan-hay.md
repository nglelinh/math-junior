---
layout: thtt_article
title: "Du lịch Thế giới qua các Bài toán hay"
slug: 14-du-lich-the-gioi-qua-cac-bai-toan-hay
section: "Du lịch Thế giới qua các Bài toán hay"
author: "Trần Hữu Nam (Hà Nội)"
issue: 482
month: "08"
year: 2017
magazine_pages: "45–46"
pages: [47, 48]
lang: vi
permalink: /thtt/482/14-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/482/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Mục Du lịch Thế giới qua các Bài toán hay — THTT Số 482">
  <figcaption>Mục Du lịch Thế giới qua các Bài toán hay — Số 482 (08/2017)</figcaption>
</figure>

Kỳ này, chuyên mục giới thiệu hai bài toán chọn lọc từ kỳ thi Olympic Toán học châu Á – Thái Bình Dương (APMO 1998) và kỳ thi Vô địch Quốc gia Iran (1999) cùng lời giải.

## Bài 5 (APMO 1998, Bài 3)

**Đề bài.** Chứng minh rằng với mọi số nguyên dương $a, b$, số $(36a + b)(a + 36b)$ không thể là một lũy thừa của $2$.

### Cách 1 (Đánh giá tỉ số và đồng dư modulo 37)

Giả sử ngược lại tồn tại các số nguyên dương $a, b$ sao cho $(36a + b)(a + 36b)$ là lũy thừa của $2$. Khi đó $a \neq b$ (nếu $a = b$ thì tích bằng $37^2 a^2$, chia hết cho $37$), đồng thời cả $36a + b$ và $a + 36b$ đều là lũy thừa của $2$.

Đặt $36a + b = 2^m = p$ và $a + 36b = 2^n = q$ ($m, n \in \mathbb{N}^*$, $m \neq n$). Ta có:
- $36p - q = 1295a > 0 \implies \dfrac{p}{q} > \dfrac{1}{36}$.
- $36q - p = 1295b > 0 \implies \dfrac{p}{q} < 36$.

Do đó $\dfrac{1}{36} < \dfrac{p}{q} = 2^{m-n} < 36$, suy ra:
$$-6 < m - n < 6. \qquad (1)$$

Mặt khác:
$$4^n\left(4^{m-n} - 1\right) = p^2 - q^2 = 1295(a^2 - b^2) = 35 \cdot 37 \cdot (a^2 - b^2),$$
nên $4^{m-n} \equiv 1 \pmod{37}$ $(2)$. Tuy nhiên cấp của $4$ modulo $37$ là $18$, nên $(2)$ không thể xảy ra với các số nguyên khác $0$ thỏa mãn $(1)$. Mâu thuẫn!

### Cách 2 (Nguyên lý cực hạn)

Giả sử tồn tại cặp số nguyên dương $(a, b)$ sao cho $(36a + b)(a + 36b)$ là lũy thừa của $2$. Chọn cặp $(m, n)$ có tổng $m + n$ nhỏ nhất.

Vì $(36m + n)(m + 36n) = 2^k$ với $k > 10$, cả hai thừa số đều chẵn nên $m$ và $n$ cùng chẵn. Đặt $m = 2x, n = 2y$ ($x, y \in \mathbb{N}^*$), ta có:
$$(72x + 2y)(2x + 72y) = 2^k \iff (36x + y)(x + 36y) = 2^{k-2}.$$

Khi đó cặp $(x, y)$ cũng thỏa mãn tính chất đã nêu nhưng $x + y = \dfrac{m + n}{2} < m + n$, mâu thuẫn với tính nhỏ nhất của $m + n$. Vậy không tồn tại cặp $(a, b)$ nào như vậy.

## Bài 6 (Cộng hòa Iran 1999, Vòng 2, Bài 3)

**Đề bài.** Giả sử $n(r)$ là số tất cả các điểm có tọa độ nguyên nằm trên một đường tròn có bán kính $r > 1$. Chứng minh rằng:
$$n(r) < 6\sqrt[3]{\pi r^2}.$$

**Lời giải.** Xét đường tròn bán kính $r$ chứa $n$ điểm nguyên $M_1, M_2, \dots, M_n$ được sắp xếp theo thứ tự ngược chiều kim đồng hồ. Vì $r > 1$ nên $6\sqrt[3]{\pi r^2} > 8$, ta có thể giả sử $n > 8$.

Tổng số đo các cung $\widehat{M_1M_3} + \widehat{M_2M_4} + \dots + \widehat{M_nM_2} = 4\pi$, nên tồn tại chỉ số $i$ sao cho số đo cung $\widehat{M_iM_{i+2}} \le \dfrac{4\pi}{n}$. Không mất tổng quát, giả sử cung đó là $\widehat{M_1M_3}$.

Xét tam giác $ABC$ nội tiếp trong cung $\widehat{M_1M_3}$. Diện tích $S_{ABC}$ lớn nhất khi $A \equiv M_1$, $C \equiv M_3$ và $B$ là điểm chính giữa cung $\widehat{M_1M_3}$. Khi đó $\widehat{BCA} = \widehat{BAC} = \alpha \le \dfrac{\pi}{n}$ và $\widehat{ABC} = \pi - 2\alpha$ (hay góc bù $2\pi - 2\alpha$ ứng với sin bằng $\sin 2\alpha$). Ta có:
$$S_{ABC} = \frac{abc}{4r} = \frac{2r\sin A \cdot 2r\sin B \cdot 2r\sin C}{4r} = 2r^2 \sin^2\alpha \sin 2\alpha.$$
Áp dụng bất đẳng thức $\sin x < x$ ($\forall x > 0$):
$$S_{M_1M_2M_3} \le S_{ABC} < 2r^2 \left(\frac{\pi}{n}\right)^2 \left(\frac{2\pi}{n}\right) = \frac{4r^2\pi^3}{n^3}.$$

Mặt khác, vì $M_1, M_2, M_3$ đều có tọa độ nguyên nên theo định lý Pick (với đa giác lưới có $I$ điểm nguyên bên trong và $B$ điểm nguyên trên biên, $S_P = I + \dfrac{1}{2}B - 1$), ta có $S_{M_1M_2M_3} \ge \dfrac{1}{2}$.

Do đó:
$$\frac{1}{2} < \frac{4r^2\pi^3}{n^3} \implies n^3 < 8r^2\pi^3 \implies n < 2\pi\sqrt[3]{r^2} < 6\sqrt[3]{\pi r^2}$$
(do $2\pi < 6\sqrt[3]{\pi} \iff \pi^2 < 27$, hiển nhiên đúng).

## Bài tập đề nghị

**Bài 7.** Tồn tại hay không dãy vô hạn các số thực $a_1, a_2, a_3, \dots$ thỏa mãn:
$$a_1^m + a_2^m + a_3^m + \dots = m$$
với mọi số nguyên dương $m$?

**Bài 8.** Cho tam giác nhọn $ABC$ có $D, E, F$ lần lượt là hình chiếu vuông góc của $A, B, C$ trên các cạnh $BC, CA, AB$ và $H$ là trực tâm. Chứng minh rằng:
$$\frac{AB\cdot BC + BC\cdot CA + CA\cdot AB}{AH\cdot AD + BH\cdot BE + CH\cdot CF} \le 2.$$
