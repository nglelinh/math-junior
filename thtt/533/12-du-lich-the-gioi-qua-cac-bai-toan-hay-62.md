---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài toán 62 & Đề bài toán 64"
slug: "12-du-lich-the-gioi-qua-cac-bai-toan-hay-62"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu"
issue: 533
month: 11
year: 2021
magazine_pages: "45"
pages: "45"
lang: vi
permalink: /thtt/533/12-du-lich-the-gioi-qua-cac-bai-toan-hay-62/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/533/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải bài toán 62

**Bài toán 62 (IMO, 1988).** *Cho $a, b$ là hai số nguyên dương sao cho $ab + 1$ chia hết $a^2 + b^2$. Chứng minh rằng $\dfrac{a^2 + b^2}{ab + 1}$ là một số chính phương.*

**Lời giải.**

**Cách 1.** Đặt $\dfrac{a^2 + b^2}{ab + 1} = k,\ k \in \mathbb{Z}^+ \Leftrightarrow a^2 - kba + b^2 - k = 0\ (1)$.

Giả sử $(a_0, b_0)$ là nghiệm nguyên dương của $(1)$ sao cho tổng $a_0 + b_0$ nhỏ nhất. Vì $a$ và $b$ trong bài toán là bình đẳng nên không mất tính tổng quát, giả sử $a_0 \ge b_0$. Khi đó $a_0$ là một nghiệm của phương trình $x^2 - kb_0 x + b_0^2 - k = 0$. Suy ra phương trình này còn một nghiệm nữa là $a_1$. Theo định lý Viète ta có:
$$\begin{cases} a_0 + a_1 = kb_0 \\ a_0 a_1 = b_0^2 - k \end{cases} \Rightarrow a_1 \in \mathbb{Z}.$$

- Nếu $a_1 < 0$, tức là $a_1 \le -1$ thì $0 = a_1^2 - kb_0 a_1 + b_0^2 - k \ge a_1^2 - k + b_0^2 - k$ (với $-kb_0 a_1 \ge kb_0 \ge k$, suy ra $a_1^2 + b_0^2 \le 0 \Rightarrow b_0 = 0$, vô lý).
- Nếu $a_1 > 0$, tức là $a_1$ nguyên dương thì $(a_1, b_0)$ là nghiệm nguyên dương của $(1)$. Do $a_0 \ge b_0$ nên $a_1 = \dfrac{b_0^2 - k}{a_0} \le \dfrac{a_0^2 - k}{a_0} < \dfrac{a_0^2}{a_0} = a_0$. Do vậy $a_1 + b_0 < a_0 + b_0$, mâu thuẫn với cách chọn $(a_0, b_0)$.

Do đó $a_1 = 0 \Rightarrow k = b_0^2$ là số chính phương.

**Cách 2.** Ta chứng minh quy nạp theo $a + b$. Trước tiên, ta có nhận xét rằng: *Nếu $a^2 + b^2 \vdots ab + 1$ thì $b^4 + 1 \vdots ab + 1$.*

Thật vậy: $a^2 + b^2 \vdots ab + 1 \Rightarrow b^2(a^2 + b^2) \vdots ab + 1$. Mặt khác $b^2(a^2 + b^2) = a^2 b^2 - 1 + b^4 + 1$ nên $b^4 + 1 \vdots ab + 1$. Do $a, b$ là các số nguyên dương nên $a + b \ge 2$.

- Xét $a + b = 2$, suy ra $a = b = 1$ và bài toán hiển nhiên đúng.
- Giả sử bài toán đúng với mọi $a + b \le n$, ta chứng minh nó cũng đúng với $a + b = n + 1$.
  Nếu $a = b$ thì $2a^2 \vdots a^2 + 1 \Rightarrow a = b = 1$, từ đó $n = 1$, vô lý. Do đó không mất tính tổng quát ta giả sử $a > b$. Theo nhận xét trên, do $a^2 + b^2 \vdots ab + 1$ nên $b^4 + 1 \vdots ab + 1$. Đặt $k = \dfrac{b^4 + 1}{ab + 1} \Rightarrow k \equiv b^4 + 1 - kab \equiv 1 \pmod b$. Vậy tồn tại $c$ để $k = bc + 1$. Khi đó:
  $$b^4 + 1 = (ab + 1)(bc + 1) \Rightarrow b^4 + 1 \vdots bc + 1 \quad (2).$$
  Vì $c^2(b^4 + 1) = c^2 b^4 - b^2 + b^2 + c^2 = b^2(b^2 c^2 - 1) + b^2 + c^2 \vdots bc + 1 \Rightarrow b^2 + c^2 \vdots bc + 1$.
  Do $a > b$ nên $ab + 1 > b^2 + 1$, từ đó $bc + 1 < b^2 + 1$, suy ra $c < b < a$. Vậy $c + b < a + b = n + 1$ hay $c + b \le n$. Theo giả thiết quy nạp thì $\dfrac{b^2 + c^2}{bc + 1}$ là số chính phương. Từ $(2)$ ta có:
  $$\frac{b^2(a^2 + b^2)}{ab + 1} = \frac{(a^2 b^2 + ab) - (ab + 1) + b^4 + 1}{ab + 1} = ab - 1 + bc + 1 = ab + bc.$$
  Tương tự $\dfrac{b^2(c^2 + b^2)}{bc + 1} = ab + bc$. Suy ra $\dfrac{a^2 + b^2}{ab + 1} = \dfrac{c^2 + b^2}{bc + 1}$. Vậy $\dfrac{a^2 + b^2}{ab + 1}$ là số chính phương với $a + b = n + 1$ (đpcm).

*Nhận xét.* Đa số các bạn gửi bài đều làm theo cách 1 ở trên. Các bạn sau có lời giải tốt: Trần Văn Quân (12 Toán 1, THPT chuyên Hưng Yên, Hưng Yên); Đỗ Ngọc Tiến (9A3, THCS Lâm Thao, Phú Thọ); Trương Quang An (Nghĩa Thắng, Tư Nghĩa, Quảng Ngãi). — *Như Hoàng*

## Bài tập đề nghị

*Sau đây là bài tập đề nghị. Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 30.12.2021.*

**Bài toán 64.** *Cho $P$ là điểm nằm trong tam giác $ABC$ và $D, E, F$ theo thứ tự là hình chiếu vuông góc của $P$ trên $BC, CA, AB$. Tìm tất cả các điểm $P$ sao cho tổng $\dfrac{BC}{PD} + \dfrac{CA}{PE} + \dfrac{AB}{PF}$ nhỏ nhất.*

*Khánh Hữu (Hà Nội)*
