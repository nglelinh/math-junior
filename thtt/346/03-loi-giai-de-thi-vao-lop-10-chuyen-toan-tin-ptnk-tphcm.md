---
layout: thtt_article
title: "Lời giải đề thi vào lớp 10 chuyên Toán – Tin trường Phổ thông Năng khiếu, ĐHQG TP. Hồ Chí Minh năm học 2005–2006"
slug: "03-loi-giai-de-thi-vao-lop-10-chuyen-toan-tin-ptnk-tphcm"
section: "Thi vào lớp 10"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh, sưu tầm và giới thiệu)"
issue: 346
month: "04"
year: 2006
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/346/03-loi-giai-de-thi-vao-lop-10-chuyen-toan-tin-ptnk-tphcm/
---

*(Đề thi đã đăng trên THTT số 345, tháng 3 năm 2006)*

**Câu 1.**

a) Để ý rằng $a > 0, b > 0, c \neq 0$ ta thấy $\sqrt{a + c} + \sqrt{b + c} = \sqrt{a + b} < \sqrt{a + b + 2\sqrt{ab}} = \sqrt{a} + \sqrt{b}$ nên $c < 0$. Từ đó:

$$\sqrt{a + b} = \sqrt{a + c} + \sqrt{b + c} \iff a + b = (a + c) + 2\sqrt{(a + c)(b + c)} + (b + c)$$

$$\iff -c = \sqrt{(a + c)(b + c)} \iff c^2 = ab + ac + bc + c^2 \iff bc + ac + ab = 0 \iff \frac{1}{a} + \frac{1}{b} + \frac{1}{c} = 0.$$

b) Giải hệ phương trình:

$$\begin{cases} \dfrac{1}{x^2} + \dfrac{1}{y^2} = 1 & (1) \\ \sqrt{x^2 - 1} + \sqrt{y^2 - 1} = \sqrt{xy + 2} & (2) \end{cases}$$

Từ (1) ta có $x^2 + y^2 = x^2 y^2$ $(3)$. Từ (2) bình phương hai vế có:

$$(x^2 + y^2) + 2\sqrt{x^2 y^2 - (x^2 + y^2) + 1} - xy - 4 = 0 \qquad (4)$$

Từ (3) và (4) suy ra $x^2 y^2 - xy - 2 = 0 \iff (xy - 2)(xy + 1) = 0$.
- Nếu $xy = 2$: $(x^2 - y^2)^2 = (x^2 + y^2)^2 - 4x^2 y^2 = (x^2 y^2)^2 - 4x^2 y^2 = 0 \Rightarrow x^2 = y^2$. Ta được nghiệm $(x; y) = (\sqrt{2}; \sqrt{2})$ và $(-\sqrt{2}; -\sqrt{2})$.
- Nếu $xy = -1$: $(x^2 - y^2)^2 = (x^2 y^2)^2 - 4x^2 y^2 = -3 < 0$ (vô lí).

*Kết luận:* $(-\sqrt{2}; -\sqrt{2})$ và $(\sqrt{2}; \sqrt{2})$ là hai nghiệm của hệ đã cho.

**Câu 2.**

a) Vì $p \ge 5$ là số nguyên tố nên $p$ lẻ ($p + 1 \vdots 2$) và $p$ không chia hết cho 3. Nếu $p \equiv 1 \pmod 3$ thì $2p + 1 \vdots 3$ và $2p + 1 > 3$, trái giả thiết $2p + 1$ nguyên tố. Vậy $p \equiv 2 \pmod 3$, tức $p + 1 \vdots 3$, suy ra $p + 1 \vdots 6$.

Đặt $p + 1 = 6a$ ($a \in \mathbb{Z}$). Ta có $2p^2 + 1 = 2(6a - 1)^2 + 1 = 72a^2 - 24a + 3 \vdots 3$ và $2p^2 + 1 > 3$, nên $2p^2 + 1$ không phải là số nguyên tố (đpcm).

b) Tách riêng số 1000, các số còn lại có dạng $\overline{abc}$ với $a, b, c \in \{0; 1; 2; 3; 6; 7; 8; 9\}$. Ở mỗi hàng, mỗi chữ số xuất hiện $8 \times 8 = 64$ lần. Mà $0 + 1 + 2 + 3 + 6 + 7 + 8 + 9 = 36$ và $36 \times 64 = 2304$. Vậy tổng cần tìm là:

$$2304 + 23040 + 230400 + 1000 = 256744.$$

c) Từ $P(x^2 - 2) = P^2(x) - 2$, khai triển hai vế:

$$ax^4 + (-4a + b)x^2 + (4a - 2b + c) = a^2 x^4 + 2abx^3 + (b^2 + 2ac)x^2 + 2bcx + (c^2 - 2).$$

Đồng nhất hệ số (với $a \neq 0$) thu được $a = 1, b = 0, c = -2$, tức $P(x) = x^2 - 2$. Do đó $P(x) = P(-x)$ với mọi $x$ (đpcm).

**Câu 3.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/346/figures/ptnk-hinh-1.svg' | relative_url }}" alt="Hình 1 — Câu 3 đề thi PTNK TP.HCM">
  <figcaption>Hình 1</figcaption>
</figure>

a) *(h. 1).* Gọi $O$ là tâm đường tròn ngoại tiếp tam giác $ABC$ thì $O$ cố định. Do $O_1 O_2$ là đường trung trực của $AD$ nên $O_1 O_2 \perp AD$, dẫn đến $O_1 O_2$ đi qua trung điểm cung $AD$ của đường tròn $(O_1)$. Trong đường tròn $(O_1)$ có $\widehat{AO_1 O_2} = \widehat{ABD}$ $(1)$. Lại có $\widehat{AOO_2} = \dfrac{1}{2}\widehat{AOC} = \widehat{ABC}$ $(2)$. Từ (1), (2) suy ra $\widehat{AO_1 O_2} = \widehat{AOO_2}$, hay tứ giác $AO_1 OO_2$ nội tiếp. Vậy đường tròn ngoại tiếp tam giác $AO_1 O_2$ luôn đi qua điểm $O$ cố định khác $A$.

b) Trong đường tròn tâm $I$ ta có $2IO \ge OA$, hay $IO \ge \dfrac{1}{2}OA$ (không đổi). Đẳng thức xảy ra khi và chỉ khi $OA$ là đường kính của $(I)$, khi đó $\widehat{OO_1 A} = \widehat{OO_2 A} = 90^\circ$, tức $AB, AC$ lần lượt là đường kính của $(O_1), (O_2)$, lúc đó $D$ là chân đường vuông góc kẻ từ $A$ lên $BC$.

**Câu 4.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/346/figures/ptnk-hinh-2.svg' | relative_url }}" alt="Hình 2 — Câu 4 đề thi PTNK TP.HCM">
  <figcaption>Hình 2</figcaption>
</figure>

a) *(h. 2).* Ta có $MA + MC \ge AC$, do đó:

$$MA^2 + MC^2 = \frac{(MA + MC)^2 + (MA - MC)^2}{2} \ge \frac{(MA + MC)^2}{2} \ge \frac{AC^2}{2} = 1.$$

Tương tự $MB^2 + MD^2 \ge 1$. Cộng lại được $MA^2 + MB^2 + MC^2 + MD^2 \ge 2$ (đpcm).

b) Xét hiệu:

$$2 - x(1 - y) - y(1 - z) - z(1 - t) - t(1 - x) = (1 - x)(1 - y) + yz + (1 - z)(1 - t) + xt \ge 0$$

vì $x, y, z, t \in [0; 1]$. Suy ra $x(1 - y) + y(1 - z) + z(1 - t) + t(1 - x) \le 2$.

**Câu 5.** Giả sử xếp được dãy thỏa mãn điều kiện $(*)$: giữa hai chữ số $k$ liên tiếp có đúng $k$ chữ số. Vì có 9 chữ số 9 nên có 8 khoảng giữa hai chữ số 9 liên tiếp, do đó số chữ số tính từ chữ số 9 đầu tiên đến chữ số 9 cuối cùng là $9 + 8 \times 9 = 81$ (tức toàn bộ 81 chữ số đều nằm trong đoạn này, trong đó có 72 chữ số xen giữa 9 chữ số 9). Ở mỗi khoảng giữa hai chữ số 9 liên tiếp có tối đa 1 chữ số 8 (nếu có $\ge 2$ chữ số 8 thì khoảng cách giữa chúng $\le 7 < 8$, trái $(*)$). Do đó trên dãy có nhiều nhất 8 chữ số 8, mâu thuẫn với giả thiết có 9 chữ số 8. Vậy không thể xếp được.
