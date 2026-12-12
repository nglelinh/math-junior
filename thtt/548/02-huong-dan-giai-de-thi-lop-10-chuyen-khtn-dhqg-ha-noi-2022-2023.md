---
layout: thtt_article
title: "Hướng dẫn giải đề thi vào lớp 10, Trường THPT chuyên KHTN, ĐHQG Hà Nội, năm học 2022–2023"
slug: "02-huong-dan-giai-de-thi-lop-10-chuyen-khtn-dhqg-ha-noi-2022-2023"
section: "Đề thi tuyển sinh vào lớp 10"
author: "Nguyễn Vũ Lương, Phạm Văn Hùng, Trần Quang Hùng (GV THPT chuyên KHTN, ĐHQG Hà Nội) — giới thiệu"
issue: 548
month: 2
year: 2023
magazine_pages: "8–13"
pages: "8–13"
lang: vi
permalink: /thtt/548/02-huong-dan-giai-de-thi-lop-10-chuyen-khtn-dhqg-ha-noi-2022-2023/
---

## Vòng 1

**Câu I.**
1) Giải hệ phương trình $\begin{cases} 6(xy + 5) + x^3y + 5x^2 = 42 \\ x^3 + 5x^2y + 6x + 30y = 42. \end{cases}$
2) Giải phương trình $\left(\sqrt[3]{x + 6} + \sqrt[3]{3 - x}\right)\left(2 + 3\sqrt[3]{(x + 6)(3 - x)}\right) = 24$.

**Lời giải.**
1) Hệ tương đương với $\begin{cases} (xy + 5)(x^2 + 6) = 42 \\ (x + 5y)(x^2 + 6) = 42 \end{cases} \Rightarrow x + 5y = 5 + xy \Leftrightarrow (x - 5)(y - 1) = 0$.
- Với $y = 1$: $(x + 5)(x^2 + 6) = 42 \Leftrightarrow (x - 1)(x^2 + 6x + 12) = 0 \Leftrightarrow x = 1$.
- Với $x = 5$: $31(5 + 5y) = 42 \Leftrightarrow y = -\dfrac{113}{155}$.

2) Đặt $u = \sqrt[3]{x + 6},\ v = \sqrt[3]{3 - x}$ thu được $u^3 + v^3 = 9$ và $(u + v)(2 + 3uv) = 24$. Suy ra $(u + v)^3 + 2(u + v) = 33$. Đặt $t = u + v \Rightarrow (t - 3)(t^2 + 3t + 11) = 0 \Leftrightarrow t = 3$. Khi đó $u + v = 3,\ uv = 2 \Rightarrow u \in \{1, 2\} \Rightarrow x \in \{-5; 2\}$.

**Câu II.**
1) Tìm tất cả các cặp số nguyên $(x, y)$ thỏa mãn $25y^2 + 354x + 60 = 36x^2 + 305y + (5y - 6x)^{2022}$ (1).
2) Trên bàn có $8$ hộp rỗng. Mỗi lần chọn $4$ hộp bất kỳ bỏ vào một hộp $1$ viên, một hộp $2$ viên, hai hộp còn lại mỗi hộp $3$ viên. Hỏi số lần thêm bi ít nhất để số bi ở $8$ hộp là $8$ số tự nhiên liên tiếp?

**Lời giải.**
1) $(1) \Leftrightarrow (6x + 5y - 60)(5y - 6x - 1) = (5y - 6x)^{2022} \Leftrightarrow 6x + 5y - 60 = \dfrac{(5y - 6x)^{2022} - 1}{5y - 6x - 1} + \dfrac{1}{5y - 6x - 1}$.
Suy ra $5y - 6x - 1 = \pm 1$.
- Nếu $5y - 6x - 1 = -1$: $5y - 6x = 0$ và $5y + 6x - 60 = 0 \Rightarrow x = 5,\ y = 6$.
- Nếu $5y - 6x - 1 = 1$: $5y - 6x = 2$ và $6x + 5y - 60 = 2^{2022} \Rightarrow 10y = 2 + 60 + 2^{2022}$ có tận cùng là $6$, vô nghiệm nguyên.
*Đáp số:* $x = 5,\ y = 6$.

2) Mỗi lần thêm $1 + 2 + 3 + 3 = 9$ viên. Tổng $8$ số tự nhiên liên tiếp nhỏ nhất là $0 + 1 + \cdots + 7 = 28 \Rightarrow$ cần ít nhất $4$ lần. Cách thêm trong $4$ lần (tổng $36 = 1 + 2 + \cdots + 8$):
- Lần 1: `1 2 0 0 0 0 3 3`
- Lần 2: `1 2 2 1 0 0 6 6`
- Lần 3: `1 2 2 1 3 3 7 8`
- Lần 4: `1 2 3 4 5 6 7 8`.
*Đáp số:* $4$ lần.

**Câu III.** *(Hình chữ nhật $ABCD$ nội tiếp $(O)$, $E, F \in AD$ sao cho $\widehat{ABE} + \widehat{DCF} = \dfrac{1}{2}\widehat{BOC}$.)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/548/figures/fig-02-1.svg' | relative_url }}" alt="Hình vẽ Câu III Vòng 1 đề thi chuyên KHTN">
</figure>

**Lời giải.**
1) Gọi $S$ là giao của $BE$ và $CF$. Ta có $\widehat{BSC} = \widehat{ESF} = 180^\circ - \widehat{SEF} - \widehat{SFE} = (90^\circ - \widehat{ABE}) + (90^\circ - \widehat{DCF})$? Chính xác hơn: $\widehat{SEF} = 90^\circ - \widehat{ABE},\ \widehat{SFE} = 90^\circ - \widehat{DCF}$? Ta có $\widehat{BSC} = \widehat{ABE} + \widehat{DCF} = \dfrac{1}{2}\widehat{BOC}$ (vì $\widehat{ESF} = 180^\circ - (90^\circ - \widehat{ABE}) - (90^\circ - \widehat{DCF}) = \widehat{ABE} + \widehat{DCF} = \dfrac{1}{2}\widehat{BOC}$). Suy ra $S \in (O)$.
2) Do $O$ là trung điểm $AC, BD$ nên $M, N$ là trung điểm $BE, CF$. Từ $\triangle ABE, \triangle DCF$ vuông tại $A, D$ suy ra $\triangle MAE, \triangle NFD$ cân tại $M, N$. Do đó $\widehat{DAM} + \widehat{ADN} = \widehat{MEA} + \widehat{NFD} = 180^\circ - \widehat{ESF} = 180^\circ - \dfrac{1}{2}\widehat{AOD}$.
3) Gọi $T$ là giao của $MA$ và $ND$. Theo câu 2) thì $\widehat{ATD} = 180^\circ - \widehat{MAD} - \widehat{NDA} = \dfrac{1}{2}\widehat{AOD} \Rightarrow T \in (O)$. Với hình chữ nhật $MNPQ$ ta cũng có $T \in (I)$ ngoại tiếp $MNPQ$. Trong $\triangle TAD$ có $MN \parallel AD$ nên $(TMN)$ tiếp xúc $(TAD)$, tức $(I)$ tiếp xúc $(O)$.

**Câu IV.** *Cho $a, b, c > 0$. Chứng minh $\dfrac{2a}{a + b} + \dfrac{a + b}{a + c} + \dfrac{6a + 2c}{3b + c} + \dfrac{4a + 3b + c}{b + c} \ge \dfrac{32a}{2a + b + c}$.*

**Lời giải.** Dùng bổ đề $\dfrac{a}{c} + \dfrac{c}{b} \ge \dfrac{4a}{a + b}$ (1) (vì $(1) \Leftrightarrow \left(c - \dfrac{2ab}{a + b}\right)^2 + ab\left(\dfrac{a - b}{a + b}\right)^2 \ge 0$). Áp dụng liên tiếp (1):
$$\frac{2a}{a + b} + \frac{a + b}{a + c} \ge \frac{8a}{3a + c} \Rightarrow \text{VT} \ge 2\left(\frac{4a}{3a + c} + \frac{3a + c}{3b + c}\right) + \frac{4a + 3b + c}{b + c} \ge \frac{32a}{4a + 3b + c} + \frac{4a + 3b + c}{b + c}$$
$$= 4\left(\frac{8a}{4a + 3b + c} + \frac{4a + 3b + c}{4(b + c)}\right) \ge \frac{4\cdot 32a}{8a + 4b + 4c} = \frac{32a}{2a + b + c}.$$
Dấu bằng xảy ra $\Leftrightarrow a = b = c$.

## Vòng 2

**Câu I.**
1) Với $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 1 \Leftrightarrow ab + bc + ca = abc$, ta có $a^2 + abc = (a + b)(a + c)$ và tương tự cho $b, c$. Đẳng thức cần chứng minh tương đương với:
$$\frac{a}{(a + b)(a + c)} + \frac{b}{(b + c)(b + a)} + \frac{c}{(c + a)(c + b)} = \frac{2abc}{(a + b)(b + c)(c + a)} \Leftrightarrow ab + bc + ca = abc \text{ (đúng).}$$

2) Hệ tương đương $\begin{cases} (x + y)(2x + y) = 6 \\ (x + y + 1) + (2x + y) = 2\sqrt{(2x + y)(x + y + 1)}. \end{cases}$ Đặt $a = x + y + 1,\ b = 2x + y \Rightarrow (a - b)^2 = 0 \Rightarrow x = 1$. Thay vào (1): $(y + 1)(y + 2) = 6 \Rightarrow y = 1$ (loại $y = -4$ vì $3x + 2y + 1 < 0$). Nghiệm $(x; y) = (1; 1)$.

**Câu II.**
1) $(x + y - 1)\left((5x + y)^3 - xy^3\right) = 0$. Vì $x, y \in \mathbb{N}^*$ nên $(5x + y)^3 = xy^3$. Đặt $z = \dfrac{5x + y}{y} \in \mathbb{N}^*$ thì $x = z^3$ và $y = \dfrac{5z^3}{z - 1} = 5(z^2 + z + 1) + \dfrac{5}{z - 1} \Rightarrow z - 1 \in \{1; 5\}$.
- $z = 2 \Rightarrow (x, y) = (8, 40)$.
- $z = 6 \Rightarrow (x, y) = (216, 216)$.

2) Từ $(a^2 + 1)(b^2 + 1) + 4ab \le 2a^3 + 2b^3 + 2a + 2b \Leftrightarrow (a^2 + 1 - 2b)(b^2 + 1 - 2a) \le 0$. Vì $a > b$ nên $a^2 + 1 - 2b > (b - 1)^2 \ge 0 \Rightarrow b^2 + 1 \le 2a$.
Đặt $A = 2a,\ B = b^2 + 1,\ C = 2c \Rightarrow 0 < C \le B \le A \le 6,\ A + B \le 11,\ A + B + C \le 15$, và $P = A^2 + B^2 + C^2 - 1$. Khai triển khai thác tổng Abel:
$$(6 - A)[(6 + A) - (5 + B)] + (11 - A - B)[(5 + B) - (4 + C)] + (15 - A - B - C)(4 + C) \ge 0$$
$$\Rightarrow A^2 + B^2 + C^2 \le 6^2 + 5^2 + 4^2 = 77 \Rightarrow \max P = 76 \text{ khi } a = 3,\ b = 2,\ c = 2.$$

**Câu III.** *(Tam giác $ABC$ nhọn nội tiếp $(O)$, $P$ trong tam giác, $E, F$ là hình chiếu của $P$ lên $CA, AB$, $BCEF$ nội tiếp $(K)$.)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/548/figures/fig-02-2.svg' | relative_url }}" alt="Hình vẽ Câu III Vòng 2 đề thi chuyên KHTN">
</figure>

**Lời giải.**
1) Tứ giác $AEPF$ nội tiếp nên $\widehat{ACB} = \widehat{AFE} = \widehat{APE} = 90^\circ - \widehat{PAE} \Rightarrow AP \perp BC$.
2) Gọi $AL$ là đường kính của $(O)$. Các tứ giác $PFBL, PECL$ là hình thang vuông nên trung trực của $BF, CE$ đi qua trung điểm của $PL$, tức $K$ là trung điểm $PL$. Theo tính chất đường trung bình thì $AP = 2OK$.
3) Gọi $G$ là giao thứ hai của $LP$ và $(O)$, $X$ là giao thứ hai của $PG$ và $(A, AP)$, $(J)$ là $(KQR)$. Vì $AL$ là đường kính $(O)$ nên $AG \perp XP$, suy ra $G$ là trung điểm $XP$. Kết hợp $K$ là trung điểm $PL$: $PX\cdot PK = PG\cdot PL = PR\cdot PQ \Rightarrow X \in (KQR)$. Từ $\triangle AXP, \triangle JXK$ cân tại $A, J$ và $K, O, J$ thẳng hàng (trên trung trực $BC$) suy ra $X, A, J$ thẳng hàng. Vậy $(A, AP)$ tiếp xúc với $(J)$.

**Câu IV.** *(Tô màu 29 đoạn $A_1A_2, \ldots, A_{29}A_{30}$ bằng 3 màu sao cho không có hai đoạn cùng màu có hiệu chỉ số là số chính phương.)*

**Lời giải.** Giả sử phản chứng tồn tại cách tô màu $f(i) \in \{A, B, C\}$. Vì $9, 16, 25$ là số chính phương:
- $\{1, 10, 26\}$ và $\{1, 17, 26\}$ đôi một khác màu $\Rightarrow f(10) = f(17)$.
- Tương tự: $f(11) = f(18)$, $f(12) = f(19)$, $f(13) = f(20)$.
Không mất tổng quát giả sử $f(10) = f(17) = A$. Vì $11 - 10 = 1^2$ nên giả sử $f(11) = f(18) = B$. Vì $19 - 18 = 1^2$ và $19 - 10 = 3^2$ nên $f(19) = C = f(12)$. Vì $20 - 19 = 1^2$ và $20 - 11 = 3^2$ nên $f(20) = A = f(13)$. Tóm lại $f(13) = f(17) = A$, mâu thuẫn vì $17 - 13 = 2^2$.
