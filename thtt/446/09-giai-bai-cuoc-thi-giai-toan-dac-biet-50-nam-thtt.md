---
layout: thtt_article
title: "Giải bài Cuộc thi giải toán đặc biệt kỉ niệm 50 năm Tạp chí TH&TT (T5/THCS, T6/THCS, T5/THPT, T6/THPT)"
slug: "09-giai-bai-cuoc-thi-giai-toan-dac-biet-50-nam-thtt"
section: "Giải bài Cuộc thi giải toán đặc biệt"
author: "Nguyễn Minh Đức, Hồ Quang Vinh, Đặng Hùng Thắng, Nguyễn Minh Hà"
issue: 446
month: "08"
year: 2014
magazine_pages: "24–27"
pages: "24–27"
lang: vi
permalink: /thtt/446/09-giai-bai-cuoc-thi-giai-toan-dac-biet-50-nam-thtt/
---

## T5/THCS

*Tìm tất cả các bộ ba số nguyên dương $(a; b; c)$ là độ dài ba cạnh của một tam giác sao cho*

$$F = \sqrt{\frac{19}{a + b - c}} + \sqrt{\frac{5}{b + c - a}} + \sqrt{\frac{79}{c + a - b}}$$

*là số tự nhiên lẻ khác $1$.*

**Lời giải.** Ta dùng hai nhận xét cơ bản cho các số hữu tỉ không âm:
1. Nếu $\sqrt{x} + \sqrt{y} \in \mathbb{Q}$ thì $\sqrt{x}, \sqrt{y} \in \mathbb{Q}$ (vì $\sqrt{x} - \sqrt{y} = \dfrac{x - y}{\sqrt{x} + \sqrt{y}} \in \mathbb{Q}$).
2. Nếu $u = \sqrt{x} + \sqrt{y} + \sqrt{z} \in \mathbb{Q}$ thì $(u - \sqrt{x})^2 = (\sqrt{y} + \sqrt{z})^2 \implies \sqrt{yz} + u\sqrt{x} \in \mathbb{Q}$, áp dụng nhận xét 1 suy ra $\sqrt{x}, \sqrt{y}, \sqrt{z} \in \mathbb{Q}$.

Do đó $\sqrt{\dfrac{19}{a + b - c}}, \sqrt{\dfrac{5}{b + c - a}}, \sqrt{\dfrac{79}{c + a - b}} \in \mathbb{Q}$. Vì $19, 5, 79$ là các số nguyên tố, giả sử $\sqrt{\dfrac{19}{a + b - c}} = \dfrac{m}{n}$ với $(m, n) = 1$, ta có $19n^2 = (a + b - c)m^2 \implies m^2 \mid 19 \implies m = 1$. Tương tự thu được:

$$\sqrt{\frac{19}{a + b - c}} = \frac{1}{n}, \qquad \sqrt{\frac{5}{b + c - a}} = \frac{1}{p}, \qquad \sqrt{\frac{79}{c + a - b}} = \frac{1}{q} \quad (n, p, q \in \mathbb{N}^*).$$

Suy ra $F = \dfrac{1}{n} + \dfrac{1}{p} + \dfrac{1}{q} \le 3$. Vì $F$ là số tự nhiên lẻ khác $1$ nên $F = 3$, tức $n = p = q = 1$, dẫn tới $a + b - c = 19$, $b + c - a = 5$, $c + a - b = 79$. Giải hệ được duy nhất $(a, b, c) = (49, 12, 42)$. $\square$

**Nhận xét.** Ba bạn có lời giải hoàn chỉnh: *Lê Quang Dũng* (Thanh Hóa), *Nguyễn Hồng Quốc Khánh* (Nghệ An), *Lê Phước Định* (Quảng Nam). — *NGUYỄN MINH ĐỨC*

---

## T6/THCS

*Cho tam giác $ABC$, $D$ là chân đường cao hạ từ $C$. Trên $AB$ lấy $E, F$ sao cho $\widehat{ACE} = \widehat{BCF} = 90^\circ$. $X$ thuộc đoạn $CD$; $K \in FX$ sao cho $BK = BC$ và $L \in EX$ sao cho $AL = AC$; $AL$ và $BK$ cắt nhau tại $M$. Chứng minh $ML = MK$.*

**Lời giải** *(Xét trường hợp $\widehat{ACB} > 90^\circ$; các trường hợp còn lại tương tự)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/figures/t6-thcs-50nam.svg' | relative_url }}" alt="Hình vẽ giải bài T6/THCS">
  <figcaption>Hình vẽ giải Bài T6/THCS</figcaption>
</figure>

Kẻ đường thẳng qua $A$ vuông góc với $XE$, cắt $CD$ tại $N$. Khi đó $X$ là trực tâm $\triangle NAE$, suy ra $AX \perp NE$ và $\widehat{AEX} = \widehat{AND}$ (1). Do $AL^2 = AC^2 = AD \cdot AE$ nên $AL$ tiếp xúc với đường tròn $(EDL) \implies \widehat{ALD} = \widehat{LED} = \widehat{AEX}$ (2). Từ (1), (2) suy ra $N, A, L, D$ đồng viên, nên $\widehat{NLA} = \widehat{NDA} = 90^\circ$, tức $NL \perp AL$.

Lại có $\triangle XED \sim \triangle AND \implies \dfrac{XD}{AD} = \dfrac{ED}{ND}$ (3). Do $\triangle ACE, \triangle BCF$ vuông tại $C$ nên $CD^2 = AD \cdot DE = BD \cdot FD \implies \dfrac{AD}{BD} = \dfrac{FD}{ED}$ (4). Từ (3), (4) suy ra $\dfrac{XD}{FD} = \dfrac{BD}{ND} \implies \triangle BDN \sim \triangle XDF \implies \widehat{BND} = \widehat{DFX} = \widehat{BFK}$ (5). Mặt khác $BK^2 = BC^2 = BD \cdot BF \implies \widehat{BKD} = \widehat{BFK}$ (6). Từ (5), (6) suy ra $B, D, K, N$ đồng viên, kéo theo $NK \perp BK$.

Áp dụng định lí Pythagore:

$$MK^2 - ML^2 = NL^2 - NK^2 = (NA^2 - AL^2) - (NB^2 - BK^2) = (NA^2 - NB^2) + (CB^2 - CA^2) = (CA^2 - CB^2) + (CB^2 - CA^2) = 0$$

(vì $NC \perp AB$). Vậy $MK = ML$. $\square$

**Nhận xét.** Trường hợp $\widehat{ACB} = 90^\circ$ chính là Bài toán 5 IMO 2012. Ba bạn có lời giải tốt: *Nguyễn Thị Hạ Vy* (Quảng Ngãi), *Đặng Quang Anh*, *Lê Quang Dũng* (Thanh Hóa). — *HỒ QUANG VINH*

---

## T5/THPT

*Tìm tất cả các bộ số nguyên dương $(a; b; p)$ với $p$ nguyên tố, $(a, b) = 1$, sao cho tập ước nguyên tố của $a + b$ trùng với tập ước nguyên tố của $a^p + b^p$.*

**Lời giải.**
- Nếu $a = b$: do $(a, b) = 1$ nên $a = b = 1$; mọi số nguyên tố $p$ đều thỏa mãn: $(1, 1, p)$.
- Xét $a > b$. Gọi $K, H$ là tập ước nguyên tố của $a + b$ và $a^p + b^p$; giả sử $K = H$.
  - Với $p = 2$: nếu $q \in K$ thì $a \equiv -b \pmod q \implies 2a^2 \equiv a^2 + b^2 \equiv 0 \pmod q$. Nếu $q > 2$ thì $q \mid a$ và $q \mid b$, vô lí. Vậy $K = H = \{2\}$, suy ra $a^2 + b^2 = 2^s$ ($s > 1$). Mà $a, b$ cùng lẻ thì $a^2 + b^2 \equiv 2 \pmod 4$, còn cùng chẵn thì trái $(a, b) = 1$ — vô nghiệm.
  - Với $p > 2$: đặt $B = \dfrac{a^p + b^p}{a + b}$. Với mọi ước nguyên tố $q \mid B$, ta có $q \in H = K$, nên $a \equiv -b \pmod q \implies 0 \equiv B \equiv pa^{p-1} \pmod q$. Vì $(a, b) = 1$ nên $q \nmid a$, suy ra $q = p$, tức $B = p^s$ và $p \nmid a, b$. Đặt $a = kp - b$, khai triển cho $B \equiv pb^{p-1} \pmod{p^2} \implies p^2 \nmid B \implies B = p$.
  - Vì $a > b$ nên $a \ge b + 1 \implies a^2 - ab \ge a$, do đó:
    $$p = B \ge \frac{a^3 + b^3}{a + b} = a^2 - ab + b^2 \ge a + b \ge p.$$
    Đẳng thức xảy ra khi và chỉ khi $p = 3, a = b + 1, a + b = 3 \implies a = 2, b = 1, p = 3$.

Đáp số: $(1, 1, p)$ với $p$ nguyên tố tùy ý, $(2, 1, 3)$ và $(1, 2, 3)$. $\square$

**Nhận xét.** Các bạn có lời giải tốt: *Nguyễn Văn Thế* (Hà Tĩnh), *Lê Quang Dũng* (Thanh Hóa), *Vũ Tuấn Anh* (Nam Định), *Trần Trọng Tiến* (Quảng Trị). — *ĐẶNG HÙNG THẮNG*

---

## T6/THPT

*Cho tam giác không cân $ABC$. Đường tròn nội tiếp $(I)$ tiếp xúc với $BC, CA, AB$ tại $A_0, B_0, C_0$; $AI, BI, CI$ cắt $BC, CA, AB$ tại $A_1, B_1, C_1$; $B_0C_0, C_0A_0, A_0B_0$ cắt $B_1C_1, C_1A_1, A_1B_1$ tại $A_2, B_2, C_2$. Chứng minh $A_0A_2, B_0B_2, C_0C_2$ đồng quy tại một điểm thuộc $(I)$.*

**Lời giải.**

**Bổ đề.** *Cho $\triangle ABC$ và các cặp điểm $A_0, A_1 \in BC$; $B_0, B_1 \in CA$; $C_0, C_1 \in AB$ sao cho $AA_0, BB_0, CC_0$ đồng quy và $AA_1, BB_1, CC_1$ đồng quy. Gọi $C_2 = A_0B_0 \cap A_1B_1$, $B_2 = A_0C_0 \cap A_1C_1$. Khi đó $A, C_2, B_2$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/figures/t6-thpt-h1.svg' | relative_url }}" alt="Hình 1 - Bổ đề bài T6/THPT">
  <figcaption>Hình 1 (Bổ đề)</figcaption>
</figure>

*Chứng minh bổ đề.* Do tính đồng quy của hai bộ đường thẳng, hàng điểm điều hòa cho $A_0(A_1 A B_2 C_2) = A_0(A_1 A C_0 B_0) = -1 = A_1(A_0 A C_1 B_1) = A_1(A_0 A B_2 C_2)$, suy ra $A, C_2, B_2$ thẳng hàng.

**Trở lại bài toán (h.2).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/446/figures/t6-thpt-h2.svg' | relative_url }}" alt="Hình 2 - Giải bài T6/THPT">
  <figcaption>Hình 2</figcaption>
</figure>

Áp dụng định lí Menelaus cho $\triangle AB_0C_0$ với cát tuyến $A_2, B_1, C_1$, cùng hai hệ thức tương tự:

$$\frac{\overline{A_2 B_0}}{\overline{A_2 C_0}}\cdot\frac{\overline{C_1 C_0}}{\overline{C_1 A}}\cdot\frac{\overline{B_1 A}}{\overline{B_1 B_0}} = 1, \qquad \frac{\overline{B_2 C_0}}{\overline{B_2 A_0}}\cdot\frac{\overline{A_1 A_0}}{\overline{A_1 B}}\cdot\frac{\overline{C_1 B}}{\overline{C_1 C_0}} = 1, \qquad \frac{\overline{C_2 A_0}}{\overline{C_2 B_0}}\cdot\frac{\overline{B_1 B_0}}{\overline{B_1 C}}\cdot\frac{\overline{A_1 C}}{\overline{A_1 A_0}} = 1.$$

Nhân ba đẳng thức trên và dùng định lí Ceva cho $AA_1, BB_1, CC_1$ đồng quy thu được $\dfrac{\overline{A_0 B_2}}{\overline{A_0 C_2}}\cdot\dfrac{\overline{B_0 C_2}}{\overline{B_0 A_2}}\cdot\dfrac{\overline{C_0 A_2}}{\overline{C_0 B_2}} = -1$. Theo định lí Ceva cho $\triangle A_0B_0C_0$, suy ra $A_0A_2, B_0B_2, C_0C_2$ đồng quy tại một điểm $K$ (1).

Mặt khác theo bổ đề trên, $A, B_2, C_2$ thẳng hàng. Áp dụng định lí Pascal đảo cho sáu điểm $\binom{A_0 B_0 C_0}{K C_0 B_0}$ (với tiếp tuyến tại $B_0, C_0$ cắt nhau tại $A$, $B_2 = A_0C_0 \cap B_0K$, $C_2 = A_0B_0 \cap C_0K$) suy ra $K \in (I)$ (2). Từ (1) và (2) có đpcm. $\square$

**Nhận xét.** Các bạn có lời giải tương đối tốt: *Nguyễn Văn Thế*, *Lê Văn Trường Nhật* (Hà Tĩnh), *Nguyễn Tiến Đạt* (Thanh Hóa), *Nguyễn Minh Ngọc* (Quảng Bình). — *NGUYỄN MINH HÀ*
