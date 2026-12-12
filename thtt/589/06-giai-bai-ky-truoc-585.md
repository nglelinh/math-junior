---
layout: thtt_article
title: "Giải bài kỳ trước (Kỳ 585 — T1–T12, L1–L2)"
slug: "giai-bai-ky-truoc-585"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 589
month: 7
year: 2026
magazine_pages: "23–32"
pages: "23–32"
lang: vi
permalink: /thtt/589/giai-bai-ky-truoc-585/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/589/photos/sec-giaibai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/585

**Đề bài.** *Tìm số nguyên dương $n$ nhỏ nhất sao cho tất cả $21$ phân số sau đây đều tối giản*

$$\frac{2}{n^3 + 3}, \frac{3}{n^3 + 5}, \frac{4}{n^3 + 7}, \dots, \frac{21}{n^3 + 41}, \frac{22}{n^3 + 43}.$$

**Lời giải.** Mỗi phân số trong đề bài đều có dạng $\frac{m}{n^3 - 1 + 2m}$, trong đó $m$ và $n$ đều là các số nguyên dương, $2 \le m \le 22$. Dễ thấy rằng nếu $n$ là số lẻ thì mẫu số của mỗi phân số trên là số chẵn nên với tử số là số chẵn thì phân số này không tối giản, do đó muốn các phân số trên đều là phân số tối giản ta chỉ cần xét các số nguyên dương $n$ chẵn.

Với $n = 2$ lấy $m = 2^3 - 1 = 7$ thì phân số $\frac{7}{21}$ không là phân số tối giản.

Xét số chẵn $n > 2$. Mẫu số của phân số tùy ý nêu trên có dạng:

$$n^3 - 1 + 2m = (n - 1)(n^2 + n + 1) + 2m,$$

nếu lấy tử số $m = n - 1$ hay là $n = m + 1$ thì tử số và mẫu số đều chia hết cho số nguyên dương $m$ lớn hơn $1$, do đó phân số này không tối giản. Từ đó do $2 \le m \le 22$ thì số chẵn $n$ cần phải lớn hơn $22$.

Xét $n = 24$, mẫu số của mỗi phân số trên có dạng

$$24^3 - 1 + 2m = (24 - 1)(24^2 + 24 + 1) + 2m = 23 \cdot 601 + 2m.$$

Các số $23$ và $601$ đều là các số nguyên tố nên chỉ có ước số nguyên dương là $1$ và chính nó. Với $2 \le m \le 22$ thì ước số chung lớn nhất của tử số và mẫu số là

$$(m, 23 \cdot 601 + 2m) = (m, 23 \cdot 601) = 1,$$

do đó tử số và mẫu số của $21$ phân số trong đề bài đều là phân số tối giản. Vậy $n = 24$ là số nguyên dương nhỏ nhất để tất cả $21$ phân số trong đề bài đều tối giản.

*Nhận xét.* Chúc mừng bạn Phạm Quốc Vinh (6C2B, THCS Archimedes Academy, Cầu Giấy, Hà Nội) đã giải đúng bài này.

*Nguyễn Việt Hải*

## Bài T2/585

**Đề bài.** *Tìm các số tự nhiên $\overline{abc}$ (có ba chữ số) sao cho thỏa mãn $\sqrt{\overline{abc}} = \sqrt{\overline{cba}} + 9$.*

**Lời giải.** Từ đẳng thức đã cho, ta thấy chữ số $a$ phải lớn hơn chữ số $c$.

Bình phương hai vế của đẳng thức đã cho và biến đổi, ta thu được đẳng thức sau:

$$99(a - c) = 18\sqrt{\overline{cba}} + 81 \Rightarrow 11(a - c) = 2\sqrt{\overline{cba}} + 9 \quad (1).$$

Vì vế trái của (1) là một số nguyên dương nên suy ra $\overline{cba}$ phải là một số chính phương. Từ đó suy ra vế phải của (1) là số nguyên dương lẻ hay $a - c$ là một số nguyên dương lẻ (2).

Ta cũng có: $2\sqrt{\overline{cba}} + 9 > 2\sqrt{100} + 9 = 29$ và $2\sqrt{\overline{cba}} + 9 < 2\sqrt{1024} + 9 = 64 + 9 = 73$. Suy ra: $29 < 11(a - c) < 73$ (3).

Từ (2) và (3), suy ra: $a - c \in \{3; 5\}$.
- Với $a - c = 3$, thay vào (1) ta được: $\overline{cba} = 144 \Rightarrow \overline{abc} = 441$ (thỏa mãn đẳng thức đã cho).
- Với $a - c = 5$, thay vào (1) ta được: $\overline{cba} = 529 \Rightarrow \overline{abc} = 925$ (không thỏa mãn đẳng thức đã cho).

Vậy số tự nhiên thỏa mãn yêu cầu bài toán là $\overline{abc} = 441$.

*Nhận xét.* Phương pháp giải bài toán này kết hợp khéo léo giữa Đại số và Số học bằng cách bình phương hai vế và phân tích cấu tạo số để triệt tiêu chữ số hàng chục. Tuyên dương các bạn có lời giải tốt: Võ Nguyễn Tâm An (Tây Ninh), Phạm Quốc Vinh (Hà Nội), Trương Đình Quốc Anh, Nguyễn Việt Anh, Đặng Văn Hoàng (Nghệ An).

*Trần Thị Kim Thanh*

## Bài T3/585

**Đề bài.** *Cho các số tự nhiên $a, b, c$ thỏa mãn $ab + bc + ca = 2024c^2$ và $a - b$ là số nguyên tố. Chứng minh rằng $180c + 1$ là số chính phương.*

**Lời giải.** Ta có:

$$ab + bc + ca = 2024c^2 \Rightarrow ab + bc + ca + c^2 = 2025c^2 \text{ hay } (a + c)(b + c) = (45c)^2 \quad (*).$$

Gọi $d = (a + c; b + c)$, suy ra: $a + c \vdots d$ và $b + c \vdots d \Rightarrow a - b \vdots d \Rightarrow d = 1$ hoặc $d = a - b$ (vì $a - b$ là số nguyên tố).
- **TH1:** Nếu $d = 1$, kết hợp với (*) suy ra:

$$\begin{cases} a + c = m^2 \\ b + c = n^2 \end{cases} \quad (1),$$

với $m, n$ là các số nguyên dương và $(m; n) = 1$.

Ta có $a - b = (a + c) - (b + c) = m^2 - n^2 = (m - n)(m + n)$, kết hợp điều kiện $a - b$ là số nguyên tố và $m - n < m + n$ với mọi số nguyên dương $m$ và $n$ nên $m - n = 1$ hay $m = n + 1$ (2).

Thay (1) và (2) vào (*) có:

$$45c = (n + 1)n \Leftrightarrow 180c + 1 = 4n^2 + 4n + 1 = (2n + 1)^2 \Leftrightarrow 180c + 1 \text{ là số chính phương.}$$

- **TH2:** Nếu $d = a - b$, kết hợp với (*) suy ra:

$$\begin{cases} a + c = (a - b)x \\ b + c = (a - b)y \end{cases} \quad (3),$$

với $x, y$ là các số tự nhiên và $(x; y) = 1$.

Ta có: $a - b = (a + c) - (b + c) = (a - b)(x - y)$, kết hợp điều kiện $a - b$ là số nguyên tố nên $x - y = 1$ hay $x = y + 1$ (4). Thay (3) và (4) vào (*) có:

$$(a - b)^2 y(y + 1) = (45c)^2 \Rightarrow y(y + 1) \text{ là số chính phương} \Rightarrow y = 0 \Rightarrow c = 0.$$

Do đó $180c + 1 = 1$ là số chính phương.

*Nhận xét.* Nhiều bạn đọc đã gửi bài giải đúng (một số bạn xét thiếu trường hợp $c = 0$). Ngoài ra có thể đặt $p = a - b$, $a = p + b$ để đưa về $p^2 = (2b + p + 92c)(2b + p - 88c)$. Tuyên dương các bạn có lời giải tốt đến từ Cộng hòa Áo, Hà Nội, Vĩnh Long, Lâm Đồng, TP. Hồ Chí Minh, Nghệ An, Quảng Trị, Thanh Hóa, Hà Tĩnh, Phú Thọ, Quảng Ninh.

*Trịnh Hoài Dương*

## Bài T4/585

**Đề bài.** *Cho hình lục giác lồi $ABCDEF$ bất kỳ. Gọi $M, N, P$ lần lượt là trung điểm của các cạnh $AB, CD, EF$. Chứng minh rằng trọng tâm của tam giác $MNP$ là trung điểm của đoạn thẳng nối trọng tâm của hai tam giác $ABC$ và $DEF$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/589/figures/art06-fig01.svg' | relative_url }}" alt="Hình vẽ Bài T4/585 — Lục giác lồi ABCDEF và trọng tâm các tam giác">
</figure>

Gọi $G, G_1, G_2$ lần lượt là trọng tâm các tam giác $MNP, ABC, DEF$. Gọi $I, K, H$ lần lượt là trung điểm các đoạn $NP, G_2D, GM$. Theo tính chất trọng tâm, $G$ là trung điểm $HI$, $G_2$ là trung điểm $PK$. Áp dụng tính chất đường trung bình ta có:

$$G_2I \parallel NK; \quad NK \parallel G_2C \text{ nên } C, I, G_2 \text{ thẳng hàng.}$$

Hơn nữa:

$$G_2I = \frac{1}{2}NK = \frac{1}{4}G_2C \Rightarrow G_2I = \frac{1}{3}CI \quad (1).$$

Mặt khác, áp dụng hệ quả định lí Thalès trong tam giác $MIC$ ta có:

$$G_1H \parallel CI \quad \text{và} \quad \frac{HG_1}{CI} = \frac{MG_1}{MC} = \frac{1}{3} \quad (2).$$

Từ (1) và (2) suy ra: $G_2I \parallel G_1H$ và $G_2I = G_1H$. Do đó $HG_1IG_2$ là hình bình hành, mà $G$ là trung điểm $HI$ nên $G$ là trung điểm $G_1G_2$.

*Nhận xét.* Bạn Andrea Fanchini (Cantù, Italy) giải bằng tọa độ trọng tâm; các bạn có lời giải tốt: Hồ Đình Xuân Nhi (TP. HCM), Mai Nam Phong, Nguyễn Bá Đức Anh (Thanh Hóa), Hồ Đại Việt (Lâm Đồng), Lê Bạch Hải Đăng (Cộng hòa Áo).

*Nguyễn Thanh Hồng*

## Bài T5/585

**Đề bài.** *Cho đa thức $P(x)$ hệ số nguyên, có tổng tất cả các hệ số bằng $1$ và thỏa mãn $P(-x) = -P(x)$ với mọi số thực $x$. Tìm tất cả các số nguyên $n$ thỏa mãn*

$$P(n^{1996} + n^3) + P(n^{29}) = n^{2025} \quad (*).$$

**Lời giải.** Từ giả thiết suy ra: $P(-0) = -P(0) \Rightarrow P(0) = 0$.

$P(1)$ chính là tổng các hệ số của đa thức $P(x)$ nên $P(1) = 1$; $P(-1) = -P(1) = -1$; $P(n^{29}) = -P(-n^{29})$.

Áp dụng tính chất: *Với $P(x)$ là đa thức có hệ số nguyên thì $P(a) - P(b)$ chia hết cho $a - b$ với mọi số nguyên $a, b$*, ta có: Với $n$ là số nguyên thì

$$P(n^{1996} + n^3) + P(n^{29}) = P(n^{1996} + n^3) - P(-n^{29})$$

chia hết cho $n^{1996} + n^3 - (-n^{29}) = n^{1996} + n^{29} + n^3$. Do đó $n^{2025}$ chia hết cho $n^{1996} + n^{29} + n^3$.

Nhận thấy:

$$\begin{aligned}
n^{1996} + n^{29} + n^3 &= (n^{1996} - n) + (n^{29} - n^2) + (n^3 - 1) + (n^2 + n + 1) \\
&= n(n^{1995} - 1) + n^2(n^{27} - 1) + (n^3 - 1) + (n^2 + n + 1) \\
&= n(n^{3 \cdot 665} - 1) + n^2(n^{3 \cdot 9} - 1) + (n^3 - 1) + (n^2 + n + 1).
\end{aligned}$$

Mà $n^{3k} - 1$ ($k \in \mathbb{N}^*$) chia hết cho $n^3 - 1$; $n^3 - 1 = (n - 1)(n^2 + n + 1)$ nên $n^{1996} + n^{29} + n^3$ chia hết cho $n^2 + n + 1$.

Do đó $n^{2025}$ chia hết cho $n^2 + n + 1$ (1).

Lại có $n^{2025} - 1 = n^{6 \cdot 375} - 1$ (hoặc $n^{3 \cdot 675} - 1$) chia hết cho $n^3 - 1$ nên $n^{2025} - 1$ chia hết cho $n^2 + n + 1$ (2).

Từ (1) và (2) suy ra $1$ chia hết cho $n^2 + n + 1$. Do đó $n^2 + n + 1$ bằng $1$ hoặc $-1$.
- Với $n^2 + n + 1 = 1$ thì $n(n + 1) = 0$. Do đó $n = 0$ hoặc $n = -1$. Khi $n = 0$, ta có: $P(0^{1996} + 0^3) + P(0^{29}) = P(0) + P(0) = 0 = 0^{2025}$ (thỏa mãn (*)). Khi $n = -1$, ta có: $P((-1)^{1996} + (-1)^3) + P((-1)^{29}) = P(0) + P(-1) = -1 = (-1)^{2025}$ (thỏa mãn (*)).
- Với $n^2 + n + 1 = -1$ thì $n^2 + n + 2 = 0$. Mặt khác $n^2 + n + 2 = \left(n + \frac{1}{2}\right)^2 + 1\frac{3}{4} > 0, \forall n$. Do đó trường hợp này không xảy ra.

Vậy các số nguyên $n$ thỏa mãn (*) là $0$ và $-1$.

*Nhận xét.* Tuyên dương các bạn có lời giải chặt chẽ và ngắn gọn: Nguyễn Thái Vinh (Hà Nội), Châu Đặng Ngọc Minh (Nghệ An), Hồ Đại Việt (Lâm Đồng).

*Phạm Thị Bạch Ngọc*

## Bài T6/585

**Đề bài.** *Gọi*

$$S = \sqrt{1 + \frac{1}{1^2} + \frac{1}{2^2}} + \sqrt{1 + \frac{1}{2^2} + \frac{1}{3^2}} + \dots + \sqrt{1 + \frac{1}{2025^2} + \frac{1}{2026^2}}.$$

*Tìm phần nguyên của $S$.*

**Lời giải** *(của tất cả các bạn)*. Xét số hạng tổng quát $A_n = \sqrt{1 + \frac{1}{n^2} + \frac{1}{(n+1)^2}}$. Ta có:

$$\begin{aligned}
1 + \frac{1}{n^2} + \frac{1}{(n+1)^2} &= \frac{n^2(n+1)^2 + (n+1)^2 + n^2}{n^2(n+1)^2} \\
&= \frac{n^2(n^2 + 2n + 1) + (n^2 + 2n + 1) + n^2}{n^2(n+1)^2} \\
&= \frac{n^4 + 2n^3 + 3n^2 + 2n + 1}{n^2(n+1)^2} = \frac{(n^2 + n + 1)^2}{n^2(n+1)^2}.
\end{aligned}$$

Vậy

$$A_n = \sqrt{1 + \frac{1}{n^2} + \frac{1}{(n+1)^2}} = \frac{n^2 + n + 1}{n(n+1)} = 1 + \frac{1}{n(n+1)} = 1 + \frac{1}{n} - \frac{1}{n+1}.$$

Do đó:

$$S = \left(1 + \frac{1}{1} - \frac{1}{2}\right) + \left(1 + \frac{1}{2} - \frac{1}{3}\right) + \dots + \left(1 + \frac{1}{2025} - \frac{1}{2026}\right) = 2025 + \left(1 - \frac{1}{2026}\right).$$

Suy ra: $2025 < S < 2026$. Vậy $[S] = 2025$.

*Nhận xét.* Rất nhiều bạn đọc (kể cả THCS) đã giải đúng bài toán này (từ Áo, Bình Dương, Đà Nẵng, Đắk Lắk, Gia Lai, Hà Tĩnh, Hưng Yên, Lâm Đồng, Nghệ An, Phú Thọ, Quảng Ninh, Quảng Trị, Tây Ninh, Thanh Hóa, TP. Hồ Chí Minh, Vĩnh Long).

*Tạ Duy Phượng*

## Bài T7/585

**Đề bài.** *Tìm tất cả các số tự nhiên $a, b, c$ sao cho $\sqrt{a + 2\sqrt{3}} + \sqrt{b + 4\sqrt{3}} = \sqrt{c + 12\sqrt{3}}$.*

**Lời giải.** Bình phương hai vế phương trình đã cho, ta có:

$$a + b + 6\sqrt{3} + 2\sqrt{(a + 2\sqrt{3})(b + 4\sqrt{3})} = c + 12\sqrt{3}$$

hay $2\sqrt{ab + 24 + 4a\sqrt{3} + 2b\sqrt{3}} = c - a - b + 6\sqrt{3}$.

Bình phương tiếp ta được:

$$4ab + 96 + (16a + 8b)\sqrt{3} = (c - a - b)^2 + 12(c - a - b)\sqrt{3} + 108$$

hay $4ab - 12 - (c - a - b)^2 = (12c - 28a - 20b)\sqrt{3}$.

Nếu $12c - 28a - 20b \ne 0$ thì

$$\sqrt{3} = \frac{4ab - 12 - (c - a - b)^2}{12c - 28a - 20b}$$

là số hữu tỉ (vô lí).

Như vậy ta phải có: $12c - 28a - 20b = 0$ và $4ab - 12 - (c - a - b)^2 = 0$.

Suy ra $c = \frac{1}{3}(7a + 5b)$ và

$$4ab - 12 = \left(\frac{7a + 5b}{3} - a - b\right)^2 = \left(\frac{4a + 2b}{3}\right)^2.$$

Suy ra $9(ab - 3) = (2a + b)^2$ hay $4a^2 - 5ab + b^2 = -27$ hay $(4a - b)(a - b) = -27$. Suy ra một trong hai số $4a - b, a - b$ phải chia hết cho $3$, mà $(4a - b) - (a - b) = 3a$ chia hết cho $3$ nên cả hai số $4a - b, a - b$ đều chia hết cho $3$. Hơn nữa $4a - b \ge a - b$ nên chỉ xảy ra hai trường hợp sau:
- **Trường hợp 1:** $4a - b = 9$ và $a - b = -3$. Ta tìm được $a = 4, b = 7, c = 21$ (thỏa mãn).
- **Trường hợp 2:** $4a - b = 3$ và $a - b = -9$. Ta tìm được $a = 4, b = 13, c = 31$ (thỏa mãn).

Vậy có đúng hai bộ số thỏa mãn đề bài là: $(a, b, c) \in \{(4, 7, 21), (4, 13, 31)\}$.

*Nhận xét.* Đa số bạn đọc giải đúng; đặc biệt bạn Hồ Đình Xuân Nhi có chứng minh $\sqrt{3}$ là số vô tỉ rất chặt chẽ. Tuyên dương các bạn giải đúng từ TP. Hồ Chí Minh, Cộng hòa Áo, Quảng Trị, Đà Nẵng, Lâm Đồng, Hà Tĩnh, Hưng Yên, Thanh Hóa, Hà Nội.

*Hoàng Ngọc Minh*

## Bài T8/585

**Đề bài.** *Cho tứ diện $ABCD$ có hai mặt $ABC$ và $ABD$ là các tam giác nhọn. Gọi $E, F$ lần lượt là hình chiếu vuông góc của $A$ trên các đường thẳng $BD, BC$. Chứng minh rằng các điểm $C, D, E, F$ nằm trên một đường tròn khi và chỉ khi các đường thẳng $AB$ và $CD$ vuông góc với nhau.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/589/figures/art06-fig02.svg' | relative_url }}" alt="Hình vẽ Bài T8/585 — Tứ diện ABCD và các hình chiếu E, F, H">
</figure>

Kẻ đường cao $CH$ của tam giác $ABC$. Ta có $A, C, F, H$ nằm trên đường tròn đường kính $AC$ nên $BH \cdot BA = BF \cdot BC$.
- Nếu $C, D, E, F$ cùng nằm trên một đường tròn thì $BE \cdot BD = BF \cdot BC$. Ta thu được $BH \cdot BA = BF \cdot BC = BE \cdot BD$, suy ra $A, H, E, D$ nằm trên đường tròn đường kính $AD$. Từ đó $AB \perp DH$. Mà $AB \perp CH$ nên $AB \perp (CHD)$. Vì vậy $AB \perp CD$.
- Nếu $AB \perp CD$, khi đó $AB \perp (CHD)$, suy ra $AB \perp DH$. Do đó $A, H, E, D$ nằm trên đường tròn đường kính $AD$. Ta thu được $BE \cdot BD = BH \cdot BA$. Mà ta đã có $BH \cdot BA = BF \cdot BC$ nên $BE \cdot BD = BF \cdot BC$. Suy ra $C, D, E, F$ cùng nằm trên một đường tròn.

*Nhận xét.* Tuyên dương các bạn có lời giải tốt: Lê Hoàng Khang (Vĩnh Long), Hồ Đại Việt (Lâm Đồng), Đỗ Quang Anh (Hưng Yên), Hồ Hữu Trí (TP. Hồ Chí Minh), Lê Nguyễn Khánh Triều (Đà Nẵng), Nguyễn Anh Thư (Tây Ninh).

*Nguyễn Văn Linh*

## Bài T9/585

**Đề bài.** *Chứng minh rằng với mọi tam giác $ABC$, ta có:*

$$\left(\frac{A}{2}\right)^{\cos\frac{A}{2}} + \left(\frac{B}{2}\right)^{\cos\frac{B}{2}} + \left(\frac{C}{2}\right)^{\cos\frac{C}{2}} \le \left(\frac{\pi}{6}\right)^{\frac{3\sqrt{3}}{2}}.$$

**Lời giải.** Do sơ suất trong lúc chế bản nên đề bài đã làm sai lệch so với đề bài gốc của tác giả. Đề bài gốc như sau: *Chứng minh rằng với mọi tam giác $ABC$ bất kì ta có:*

$$\left(\frac{A}{2}\right)^{\cos\frac{A}{2}} \left(\frac{B}{2}\right)^{\cos\frac{B}{2}} \left(\frac{C}{2}\right)^{\cos\frac{C}{2}} \le \left(\frac{\pi}{6}\right)^{\frac{3\sqrt{3}}{2}}.$$

Thế nhưng điều đáng tiếc là cả hai đề bài trên đều không đúng. Chẳng hạn, khi $\triangle ABC$ đều thì

$$\left(\frac{A}{2}\right)^{\cos\frac{A}{2}} + \left(\frac{B}{2}\right)^{\cos\frac{B}{2}} + \left(\frac{C}{2}\right)^{\cos\frac{C}{2}} = 3\left(\frac{\pi}{6}\right)^{\frac{\sqrt{3}}{2}} \approx 1{,}71 > \left(\frac{\pi}{6}\right)^{\frac{3\sqrt{3}}{2}} \approx 0{,}186.$$

Xét tam giác $ABC$ với $\widehat{A} = \frac{\pi}{2}, \widehat{B} = \frac{\pi}{3}, \widehat{C} = \frac{\pi}{6}$ thì

$$\left(\frac{A}{2}\right)^{\cos\frac{A}{2}} \left(\frac{B}{2}\right)^{\cos\frac{B}{2}} \left(\frac{C}{2}\right)^{\cos\frac{C}{2}} = \left(\frac{\pi}{4}\right)^{\frac{\sqrt{2}}{2}} \left(\frac{\pi}{6}\right)^{\frac{\sqrt{3}}{2}} \left(\frac{\pi}{12}\right)^{\cos\frac{\pi}{12}} \approx 0{,}13$$

(và thực tế tồn tại tam giác làm vế trái lớn hơn $\left(\frac{\pi}{6}\right)^{\frac{3\sqrt{3}}{2}} \approx 0{,}186$).

Bạn Hồ Đại Việt (Lâm Đồng), Phan Viết Hoàng (Quảng Trị), Vũ Duy Mạnh (Thanh Hóa), Nguyễn Văn Đức Thắng (Nghệ An), Hồ Hữu Trí (TP. Hồ Chí Minh) đã phát hiện ra đề bài sai; trong đó ba bạn sau đề xuất chỉnh sửa thành $\sum \left(\frac{A}{2}\right)^{\cos\frac{A}{2}} \le 3\left(\frac{\pi}{6}\right)^{\frac{\sqrt{3}}{2}}$, tuy nhiên các lời giải gửi về cho phiên bản chỉnh sửa chưa đúng. Tòa soạn thành thật xin lỗi bạn đọc.

*Nguyễn Việt Hùng*

## Bài T10/585

**Đề bài.** *Cho dãy số $(u_n)$ xác định như sau:*

$$\begin{cases} u_0 = 2, \; u_1 = 2\sqrt{5} \\ u_{n+2} = 2\sqrt{5} u_{n+1} - 4u_n, \; n = 0, 1, \dots \end{cases}$$

a) *Chứng minh rằng phương trình $u_{2019}x^4 - u_{2019}x^2 - 5u_{2020}x + 2020 = 0$ (1) có ít nhất hai nghiệm thực phân biệt thuộc khoảng $(0; 2\sqrt{5})$.*

b) *Tìm tất cả các số thực $\alpha$ sao cho dãy số $(v_n)$ xác định bởi $v_n = C_n^0 u_n + \sum_{k=1}^n \alpha^k C_n^k u_{n-k}, \forall n = 0, 1, 2, \dots$ có giới hạn hữu hạn.*

**Lời giải.**

a) Trước tiên ta xác định số hạng tổng quát của dãy số $(u_n)$ đã cho. Từ giả thiết ta có phương trình đặc trưng:

$$\lambda^2 - 2\sqrt{5}\lambda + 4 = 0 \Leftrightarrow \begin{cases} \lambda = \sqrt{5} - 1 \\ \lambda = \sqrt{5} + 1 \end{cases}.$$

Do đó số hạng tổng quát của $u_n$ có dạng: $u_n = A(\sqrt{5} - 1)^n + B(\sqrt{5} + 1)^n$.

Do $\begin{cases} u_0 = 2 \\ u_1 = 2\sqrt{5} \end{cases} \Rightarrow \begin{cases} A + B = 2 \\ A(\sqrt{5} - 1) + B(\sqrt{5} + 1) = 2\sqrt{5} \end{cases} \Rightarrow \begin{cases} A = 1 \\ B = 1 \end{cases}$.

Vậy $u_n = (\sqrt{5} - 1)^n + (\sqrt{5} + 1)^n$.

Xét dãy số $\mu_n = \frac{u_{n+1}}{u_n}, n = 0, 1, 2, \dots$ Đặt $c_1 = \sqrt{5} - 1, c_2 = \sqrt{5} + 1$. Ta có:

$$\begin{aligned}
u_{n+2} u_n - u_{n+1}^2 &= (c_1^{n+2} + c_2^{n+2})(c_1^n + c_2^n) - (c_1^{n+1} + c_2^{n+1})^2 \\
&= (c_1 c_2)^n (c_1^2 + c_2^2) - 2(c_1 c_2)^{n+1} = 12(c_1 c_2)^n - 8(c_1 c_2)^n \\
&= 4(c_1 c_2)^n = 4^{n+1} > 0, \quad \forall n = 0, 1, 2, \dots
\end{aligned}$$

Suy ra $\mu_{n+1} - \mu_n > 0, \forall n = 0, 1, 2, \dots$ là dãy tăng. Hơn nữa:

$$\lim \mu_n = \lim \frac{u_{n+1}}{u_n} = \lim \frac{(\sqrt{5} - 1)^{n+1} + (\sqrt{5} + 1)^{n+1}}{(\sqrt{5} - 1)^n + (\sqrt{5} + 1)^n} = \sqrt{5} + 1.$$

Do đó $\mu_0 < \mu_n < \sqrt{5} + 1$ hay $\sqrt{5} < \frac{u_{n+1}}{u_n} < \sqrt{5} + 1, \forall n = 0, 1, 2, \dots$ (*).

Đặt $f(x) = u_{2019}x^4 - u_{2019}x^2 - 5u_{2020}x + 2020$. Ta có $f(x)$ liên tục trên $\mathbb{R}$. Hơn nữa, $f(0) = 2020 > 0$.

$$f(\sqrt{5}) = 25u_{2019} - 5u_{2019} - 5\sqrt{5}u_{2020} + 2020 = 20u_{2019} - 5\sqrt{5}u_{2020} + 2020.$$

Từ (*) ta có $u_{2020} > \sqrt{5}u_{2019} \Rightarrow -5\sqrt{5}u_{2020} < -25u_{2019} \Rightarrow f(\sqrt{5}) < -5u_{2019} + 2020 < 0$.

$$f(2\sqrt{5}) = 380u_{2019} - 10\sqrt{5}u_{2020} + 2020.$$

Từ (*) suy ra $u_{2020} < (\sqrt{5} + 1)u_{2019} \Rightarrow -10\sqrt{5}u_{2020} > -10\sqrt{5}(\sqrt{5} + 1)u_{2019} = (-50 - 10\sqrt{5})u_{2019} \Rightarrow f(2\sqrt{5}) > (330 - 10\sqrt{5})u_{2019} + 2020 > 0$.

Vậy $f(0)f(\sqrt{5}) < 0, f(\sqrt{5})f(2\sqrt{5}) < 0$. Suy ra PT(1) có ít nhất một nghiệm trong khoảng $(0; \sqrt{5})$ và có ít nhất một nghiệm trong khoảng $(\sqrt{5}; 2\sqrt{5})$. Vậy PT(1) có ít nhất $2$ nghiệm trong khoảng $(0; 2\sqrt{5})$.

b) Ta có $v_n = C_n^0 u_n + \sum_{k=1}^n \alpha^k C_n^k u_{n-k}, \forall n = 0, 1, 2, \dots$

Thay $u_n = c_1^n + c_2^n$ với $c_1 = \sqrt{5} - 1, c_2 = \sqrt{5} + 1$ ta có:

$$\begin{aligned}
v_n &= C_n^0(c_1^n + c_2^n) + \sum_{k=1}^n \alpha^k C_n^k(c_1^{n-k} + c_2^{n-k}) \\
&= (C_n^0 c_1^n + C_n^1 c_1^{n-1}\alpha + \dots + C_n^n \alpha^n) + (C_n^0 c_2^n + C_n^1 c_2^{n-1}\alpha + \dots + C_n^n \alpha^n) \\
&= (c_1 + \alpha)^n + (c_2 + \alpha)^n.
\end{aligned}$$

Hơn nữa $c_1 + \alpha < c_2 + \alpha$ nên dãy $(v_n)$ có giới hạn hữu hạn

$$\Leftrightarrow -1 < c_1 + \alpha < c_2 + \alpha \le 1 \Leftrightarrow \begin{cases} -1 < c_1 + \alpha \\ c_2 + \alpha \le 1 \end{cases} \Leftrightarrow \begin{cases} -1 < \sqrt{5} - 1 + \alpha \\ \sqrt{5} + 1 + \alpha \le 1 \end{cases} \Leftrightarrow \begin{cases} \alpha > -\sqrt{5} \\ \alpha \le -\sqrt{5} \end{cases} \quad (\text{vô nghiệm}).$$

Vậy không tồn tại số thực $\alpha$ để dãy $(v_n)$ có giới hạn hữu hạn.

*Nhận xét.* Các bạn có lời giải đúng: Nguyễn Hoài Nhanh (An Giang), Phan Viết Lê Huy (Hà Tĩnh), Đỗ Quang Anh (Hưng Yên), Hồ Đại Việt (Lâm Đồng).

*Trần Hữu Nam*

## Bài T11/585

**Đề bài.** *Cho hàm số $y = f(x)$ xác định, liên tục trên $\mathbb{R}$ biết $f(x + 1) = f(x), \forall x \in \mathbb{R}$, $f(x) > 0, \forall x \in \mathbb{R}$.*

a) *Chứng minh rằng $\displaystyle\int_0^1 \frac{f\left(x + \frac{1}{2}\right)}{f(x)} dx \ge 1$.*

b) *Xác định tất cả các số $\alpha$ sao cho $\displaystyle\int_0^1 \frac{f(x + \alpha)}{f(x)} dx \ge 1$.*

**Lời giải** *(theo đa số các bạn)*.

a) Ta sử dụng biến đổi:

$$\begin{aligned}
\int_0^1 \frac{f\left(x + \frac{1}{2}\right)}{f(x)} dx &= \int_0^{\frac{1}{2}} \frac{f\left(x + \frac{1}{2}\right)}{f(x)} dx + \int_{\frac{1}{2}}^1 \frac{f\left(x + \frac{1}{2}\right)}{f(x)} dx \\
&= \int_0^{\frac{1}{2}} \frac{f\left(x + \frac{1}{2}\right)}{f(x)} dx + \int_0^{\frac{1}{2}} \frac{f(t + 1)}{f\left(t + \frac{1}{2}\right)} dt \\
&= \int_0^{\frac{1}{2}} \frac{f\left(x + \frac{1}{2}\right)}{f(x)} dx + \int_0^{\frac{1}{2}} \frac{f(t)}{f\left(t + \frac{1}{2}\right)} dt \quad (\text{do } f(x + 1) = f(x)) \\
&= \int_0^{\frac{1}{2}} \left(\frac{f\left(x + \frac{1}{2}\right)}{f(x)} + \frac{f(x)}{f\left(x + \frac{1}{2}\right)}\right) dx \ge 2 \int_0^{\frac{1}{2}} dx = 1.
\end{aligned}$$

b) Xét $a \in \mathbb{R}$. Sử dụng bất đẳng thức $e^u \ge u + 1$ với mọi $u \in \mathbb{R}$, ta thu được:

$$e^{\ln f(x+a) - \ln f(x)} \ge \ln f(x+a) - \ln f(x) + 1, \quad \forall x \in \mathbb{R}$$

hay $\frac{f(x+a)}{f(x)} \ge \ln f(x+a) - \ln f(x) + 1, \forall x \in \mathbb{R}$. Suy ra:

$$\int_0^1 \frac{f(x+a)}{f(x)} dx \ge \int_0^1 \ln f(x+a) dx - \int_0^1 \ln f(x) dx + 1 \quad (1).$$

Vì hàm số $f(x)$ tuần hoàn với chu kỳ $1$ trên $\mathbb{R}$ nên hàm số $g(x) := \ln f(x + a)$ cũng tuần hoàn chu kỳ $1$ trên $\mathbb{R}$, do đó

$$\int_0^1 \ln f(x+a) dx = \int_a^{a+1} \ln f(x) dx = \int_0^1 \ln f(x) dx.$$

Thay vào (1) ta thu được $\displaystyle\int_0^1 \frac{f(x+a)}{f(x)} dx \ge 1$, ứng với mọi $a \in \mathbb{R}$.

*Nhận xét.* Các bạn có lời giải đúng: Lê Nguyễn Khánh Triều (Đà Nẵng), Nguyễn Viết Thế Tài (Hà Tĩnh), Hồ Đại Việt (Lâm Đồng).

*Nguyễn Văn Mậu*

## Bài T12/585

**Đề bài.** *Cho tam giác $ABC$ và điểm $M$ bất kỳ trong mặt phẳng. Chứng minh rằng:*

$$\frac{MA^2}{BC^2} + \frac{MB^2}{CA^2} + \frac{MC^2}{AB^2} \ge \frac{BC^2 + CA^2 + AB^2}{(MA + MB + MC)^2}.$$

**Lời giải.** Ta cần có ba bổ đề (kí hiệu $\sum$ ở phần dưới hiểu là $\sum_{\text{cyc}}$).

**Bổ đề 1.** *Cho tam giác $ABC$ và điểm $M$.*
1) *Nếu $\max\{\widehat{A}, \widehat{B}, \widehat{C}\} < 120^\circ$ thì tồn tại điểm $T$ nằm trong tam giác sao cho $\widehat{BTC} = \widehat{CTA} = \widehat{ATB} = 120^\circ$ và $MA + MB + MC$ nhỏ nhất $\Leftrightarrow M \equiv T$ (điểm Fermat).*
2) *Nếu $\max\{\widehat{A}, \widehat{B}, \widehat{C}\} \ge 120^\circ$ (ví dụ $\widehat{A} \ge 120^\circ$) thì $MA + MB + MC$ nhỏ nhất $\Leftrightarrow M \equiv A$.*

**Bổ đề 2.** *Cho tam giác $ABC$ và điểm $M$, ta có*

$$\sum \frac{MA^2}{a^2} \ge \frac{\sum a^4}{\sum b^2 c^2} \quad \text{(tức } \sum \frac{MA^2}{a^2} \ge \frac{a^4 + b^4 + c^4}{a^2 b^2 + b^2 c^2 + c^2 a^2}\text{ — tạp chí viết gọn }\sum \frac{a^4}{b^2c^2}\text{ trong bối cảnh }\frac{\sum a^4}{\sum b^2c^2}\text{)}.$$

*Chứng minh.* Với $\forall x, y, z \in \mathbb{R}$ và $\forall M$, ta có:

$$\begin{aligned}
\left(\sum x\overrightarrow{MA}\right)^2 &= \sum x^2 MA^2 + 2\sum yz \overrightarrow{MB} \cdot \overrightarrow{MC} \\
&= \sum x^2 MA^2 + \sum yz (MB^2 + MC^2 - a^2) \\
&= \left(\sum x\right)\left(\sum x MA^2\right) - \sum yz a^2 \ge 0.
\end{aligned}$$

Do đó $\left(\sum x\right)\left(\sum x MA^2\right) \ge \sum yz a^2$. Đặt $x = \frac{1}{a^2}, y = \frac{1}{b^2}, z = \frac{1}{c^2}$, suy ra:

$$\sum \frac{MA^2}{a^2} \ge \frac{\sum a^4}{\sum b^2 c^2}.$$

**Bổ đề 3.** *Cho tam giác $ABC$ và điểm $M$, ta có*

$$\frac{\sum a^4}{\sum b^2 c^2} \ge \frac{\sum a^2}{(\sum MA)^2}.$$

*Chứng minh.* Có hai trường hợp xảy ra.
- **Trường hợp 1:** $\max\{\widehat{A}, \widehat{B}, \widehat{C}\} < 120^\circ$. Gọi $T$ là điểm Fermat của tam giác $ABC$. Theo bổ đề 1, ta có $\sum MA \ge \sum TA$ (1). Đặt $TA = x, TB = y, TC = z$. Không mất tính tổng quát giả sử $x + y + z = 1$ (2). Đặt $\sum yz = m$. Vì $\widehat{BTC} = 120^\circ$ nên theo định lí côsin, ta có:

$$a^2 = y^2 + yz + z^2 = \left(\sum x\right)^2 - \left(\sum yz\right) - x\left(\sum x\right) = 1 - m - x.$$

Tương tự $b^2 = 1 - m - y$, $c^2 = 1 - m - z$. Vậy:
  - $\sum a^2 = \sum (1 - m - x) = 2 - 3m$.
  - $\sum a^4 = \sum (1 - m - x)^2 = 3(1 - m)^2 - 2(1 - m)\left(\sum x\right) + \sum x^2 = 3(1 - m)^2 - 2(1 - m) + (1 - 2m) = 2 - 6m + 3m^2$.
  - $\sum b^2 c^2 = \frac{(\sum a^2)^2 - (\sum a^4)}{2} = \frac{(2 - 3m)^2 - (2 - 6m + 3m^2)}{2} = 1 - 3m + 3m^2$.

Từ đó, chú ý rằng $0 < m = \sum yz \le \frac{1}{3}\left(\sum x\right)^2 = \frac{1}{3}$, suy ra:

$$\left(\sum a^4\right) - \left(\sum a^2\right)\left(\sum b^2 c^2\right) = (2 - 6m + 3m^2) - (2 - 3m)(1 - 3m + 3m^2) = 3m - 12m^2 + 9m^3 = 3m(1 - m)(1 - 3m) \ge 0.$$

Do đó $\frac{\sum a^4}{\sum b^2 c^2} \ge \sum a^2$. Kết hợp với (1) và (2) suy ra $\frac{\sum a^4}{\sum b^2 c^2} \ge \frac{\sum a^2}{(\sum MA)^2}$.

- **Trường hợp 2:** $\max\{\widehat{A}, \widehat{B}, \widehat{C}\} \ge 120^\circ$. Không mất tính tổng quát giả sử $A \ge 120^\circ$. Theo bổ đề 1, ta có $\sum MA \ge b + c$ (3). Ta sẽ chứng minh

$$\frac{\sum a^4}{\sum b^2 c^2} \ge \frac{\sum a^2}{(b + c)^2} \quad (4).$$

Đương nhiên (4) $\Leftrightarrow \frac{2(b+c)^2}{\sum a^2} \ge \frac{2\sum b^2c^2}{\sum a^4} \Leftrightarrow \frac{2(b+c)^2 - \sum a^2}{\sum a^2} \ge \frac{2\sum b^2c^2 - \sum a^4}{\sum a^4} \Leftrightarrow \left(\sum a^4\right)\left[2(b+c)^2 - \sum a^2\right] \ge \left(\sum a^2\right)\left(2\sum b^2c^2 - \sum a^4\right)$.

Dễ thấy $\sum a^4 \ge \frac{1}{3}\left(\sum a^2\right)^2 \ge 2\sum b^2c^2 - \sum a^4$. Do đó:

$$\sum a^4 \ge \frac{1}{\sqrt{3}}\left(\sum a^2\right)\sqrt{2\sum b^2c^2 - \sum a^4} \quad (5).$$

Mặt khác:

$$2(b + c)^2 - \sum a^2 = \frac{3\left[(b + c)^2 - a^2\right] + \left[a^2 - (b - c)^2\right]}{2} \ge \sqrt{3\left[(b + c)^2 - a^2\right]\left[a^2 - (b - c)^2\right]} = \sqrt{3\left(2\sum b^2c^2 - \sum a^4\right)} \quad (6).$$

Nhân vế với vế của (5) và (6) ta được (4).

*Trở lại giải bài toán T12/585.* Từ các bổ đề 2 và 3 suy ra $\sum \frac{MA^2}{BC^2} \ge \frac{\sum BC^2}{(\sum MA)^2}$.

*Nhận xét.* Bài toán khó, chỉ có $3$ bạn tham gia giải: Vũ Duy Mạnh (Thanh Hóa), Hồ Đại Việt (Lâm Đồng), Andrea Fanchini (Italy).

*Nguyễn Minh Hà*

## Bài L1/585

**Đề bài.** *Hai vật (1) và (2) có cùng khối lượng cho tiếp xúc và trao đổi nhiệt với nhau. Hình dưới là đồ thị biểu diễn sự thay đổi nhiệt độ của từng vật theo nhiệt lượng mà hai vật trao đổi cho nhau. Biết nhiệt độ tại giao điểm của hai đồ thị là $100\ ^\circ\text{C}$. Nhiệt độ ban đầu của vật (1) bằng bao nhiêu $^\circ\text{C}$? (Kết quả làm tròn đến chữ số hàng đơn vị).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/589/figures/art06-fig03.svg' | relative_url }}" alt="Đồ thị T(K) theo Q của hai vật trao đổi nhiệt — Bài L1/585">
</figure>

**Lời giải.** Gọi các điểm $A, B, C$ như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/589/figures/art06-fig04.svg' | relative_url }}" alt="Hình vẽ giải Bài L1/585 với các điểm A, B, C">
</figure>

Do nhiệt độ tại giao điểm của hai đồ thị là $100\ ^\circ\text{C}$ hay $373\text{ K}$ nên $AB = 373$.

$\triangle OAB$ vuông cân tại $A$ (góc $45^\circ$ tại $O$) $\Rightarrow OA = AB = 373 \Rightarrow B(373; 373)$. Đường thẳng (1) tạo với $Ox$ một góc là $180^\circ - 60^\circ = 120^\circ \Rightarrow$ phương trình đường thẳng (1) có dạng: $y = (\tan 120^\circ)x + b = -\sqrt{3}x + b$.

Mà đường thẳng (1) qua $B(373; 373)$

$$\Rightarrow -373\sqrt{3} + b = 373 \Rightarrow b = 373 + 373\sqrt{3} \Rightarrow C(0; 373\sqrt{3} + 373).$$

Suy ra nhiệt độ ban đầu của vật (1) là: $(373\sqrt{3} + 373)\text{ K}$ hay $746\ ^\circ\text{C}$.

*Nhận xét.* Chúc mừng hai bạn Trương Khánh Toàn, Đinh Văn Trường (11 Lý, THPT chuyên Hà Tĩnh, Hà Tĩnh) đã có lời giải đúng.

*Đinh Thị Thái Quỳnh*

## Bài L2/585

**Đề bài.** *Dòng điện xoay chiều chạy qua một đoạn mạch có biểu thức: $i = 2\cos(100\pi t)$, với $i$ có đơn vị (A) và $t$ có đơn vị (s). Xác định điện lượng chuyển qua tiết diện thẳng của dây dẫn đoạn mạch trong thời gian $\frac{1}{4}$ chu kì tính từ thời điểm ban đầu theo đơn vị (mC). (Kết quả làm tròn đến hàng phần mười).*

**Lời giải.** Điện lượng $q$ chuyển qua tiết diện thẳng của dây dẫn trong khoảng thời gian từ $t_1$ đến $t_2$ được tính bằng tích phân của cường độ dòng điện theo thời gian: $q = \displaystyle\int_{t_1}^{t_2} i(t)\,dt$ với $t_1 = 0$ và $t_2 = \frac{T}{4} = \frac{1}{4} \cdot \frac{2\pi}{\omega} = \frac{1}{4} \cdot \frac{2\pi}{100\pi} = 0{,}005\text{ s}$.

$$\begin{aligned}
q &= \int_0^{0{,}005} 2\cos(100\pi t)\,dt = \left[\frac{2}{100\pi}\sin(100\pi t)\right]_0^{0{,}005} \\
&= \frac{2}{100\pi}\sin(100\pi \cdot 0{,}005) - \frac{2}{100\pi}\sin(0) = \frac{1}{50\pi}\sin\frac{\pi}{2} = \frac{1}{50\pi} \approx 6{,}37 \cdot 10^{-3}\text{ C} \approx 6{,}4\text{ mC}.
\end{aligned}$$

*Nhận xét.* Chúc mừng các bạn giải đúng: Trương Khánh Toàn, Đinh Văn Trường, Nguyễn Lê Khánh Hà, Đặng Văn Lê Mạnh (Hà Tĩnh), Hồ Đại Việt (Lâm Đồng), Trần Mai Anh (Hưng Yên).

*Nguyễn Xuân Quang*
