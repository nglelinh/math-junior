---
layout: thtt_article
title: "Hướng dẫn giải đề thi tuyển sinh vào lớp 10 THPT chuyên, TP. Hà Nội, môn Toán (chuyên Toán), năm học 2023–2024"
slug: "02-huong-dan-giai-de-thi-lop-10-chuyen-ha-noi-toan-2023-2024"
section: "Đề thi & Lời giải"
author: "Trịnh Hoài Dương (GV THCS Giảng Võ, Hà Nội) giới thiệu"
issue: 561
month: 3
year: 2024
magazine_pages: "7–10"
pages: "7–10"
lang: vi
permalink: /thtt/561/02-huong-dan-giai-de-thi-lop-10-chuyen-ha-noi-toan-2023-2024/
---

*Môn: Toán (chuyên Toán); Thời gian làm bài: 150 phút*

## Câu I

1) *Giải phương trình* $\sqrt{x-3} - \sqrt{2x-7} = 2x - 8$.

2) *Cho $a, b$ và $c$ là các số thực khác $0$ thỏa mãn điều kiện $a^2 - c^2 = c$, $c^2 - b^2 = b$ và $b^2 - a^2 = a$. Chứng minh $(a-b)(b-c)(c-a) = 1$.*

### Lời giải

**1)** ĐKXĐ: $x \ge \dfrac{7}{2}$. Phương trình đã cho tương đương với:
$$(4 - x)\left(\frac{1}{\sqrt{x-3} + \sqrt{2x-7} } + 2\right) = 0.$$

- TH1: $4 - x = 0 \Leftrightarrow x = 4$.
- TH2: $\dfrac{1}{\sqrt{x-3} + \sqrt{2x-7} } + 2 = 0$ (vô nghiệm).

Kết hợp với ĐKXĐ ta được tập nghiệm phương trình là $S = \{4\}$.

**2)** Từ giả thiết, ta có:
$$a + b + c = a^2 - c^2 + c^2 - b^2 + b^2 - a^2 = 0.$$

Mặt khác:
$$b^2 - a^2 = a \Leftrightarrow (a - b)(a + b) = -a \Rightarrow (a - b)c = a.$$

Tương tự: $(b - c)a = b$, $(c - a)b = c$. Suy ra:
$$(a - b)(b - c)(c - a)abc = abc.$$

Do $a, b, c$ đều khác $0$, suy ra $(a - b)(b - c)(c - a) = 1$.

## Câu II

1) *Cho ba số nguyên $a, b$ và $c$ thỏa mãn $a^2 + b^2 + c^2 - 2abc$ chia hết cho $6$. Chứng minh $abc$ chia hết cho $54$.*

2) *Tìm tất cả cặp số nguyên dương $(x, y)$ thỏa mãn $x^3y - x^2y - 4x^2 + 5xy - y^2 = 0$.*

### Lời giải

**1)** Từ giả thiết ta thấy trong ba số $a, b, c$ có ít nhất một số chẵn $\Rightarrow abc \vdots 2$ (1).

Ta thấy trong ba số $a, b, c$ tồn tại ít nhất một số chia hết cho $3$. Thật vậy, nếu cả $3$ số $a, b, c$ đều không chia hết cho $3$, suy ra:
$$a^2 \equiv 1 \pmod 3,\quad b^2 \equiv 1 \pmod 3,\quad c^2 \equiv 1 \pmod 3$$
$$a^2 + b^2 + c^2 - 2abc \equiv 3 - 2abc \equiv -2abc \not\equiv 0 \pmod 3,$$
điều này mâu thuẫn với giả thiết $a^2 + b^2 + c^2 - 2abc \vdots 6$ nên $a^2 + b^2 + c^2 - 2abc \vdots 3$.

Giả sử $a \vdots 3 \Rightarrow b^2 + c^2 \vdots 3$. Do $b^2 \equiv 0, 1 \pmod 3$ và $c^2 \equiv 0, 1 \pmod 3$ nên $b$ và $c$ chia hết cho $3$. Suy ra $abc \vdots 27$ (2).

Do $(2, 27) = 1$ nên từ (1) và (2) suy ra $abc \vdots 54$.

**2)** Ta có:
$$x^3y - x^2y - 4x^2 + 5xy - y^2 = 0 \Leftrightarrow xy(x^2 - x + 1) = (2x - y)^2.$$

Giả sử $p$ là ước nguyên tố chung của $xy$ và $x^2 - x + 1 \Rightarrow p = 1$ (vô lí). Suy ra $(xy, x^2 - x + 1) = 1$.

Do đó $x^2 - x + 1$ và $xy$ là các số chính phương. Suy ra:
$$\begin{cases} x^2 - x + 1 = 1 \\ xy = (2x - y)^2 \end{cases} \quad \text{hoặc} \quad \begin{cases} x^2 - x + 1 = (2x - y)^2 \\ xy = 1. \end{cases}$$

Tìm được $x = 1$ và $y = 1$ hoặc $x = 1$ và $y = 4$. Thử lại ta có hai cặp số $(x, y)$ thỏa mãn bài toán là $(x, y) = (1, 1)$ và $(x, y) = (1, 4)$.

## Câu III

1) *Tìm tất cả cặp số nguyên $(x, y)$ sao cho $xy$ là số chính phương và $x^2 + xy + y^2$ là số nguyên tố.*

2) *Với các số thực không âm $a, b$ và $c$ thỏa mãn $a + 2b + 3c = 1$, tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức*
$$P = (a + 6b + 6c)(a + b + c).$$

### Lời giải

**1)** Đặt $xy = a^2$ ($a \in \mathbb{N}$). Suy ra:
$$x^2 + xy + y^2 = (x + y)^2 - a^2 = (x + y + a)(x + y - a).$$

Do $xy > 0$ nên $x$ và $y$ cùng dấu.

- TH1: $x > 0, y > 0 \Rightarrow x + y - a = 1 \Rightarrow x + y = a + 1 \Rightarrow (a + 1)^2 \ge 4a^2 \Rightarrow a = 1$. Tìm được $(x, y) = (1, 1)$.
- TH2: $x < 0, y < 0$. Tương tự TH1, tìm được $(x, y) = (-1, -1)$.

Kết luận: $(x, y) = (1, 1)$ hoặc $(x, y) = (-1, -1)$.

**2)** Theo bất đẳng thức Bunyakovsky, ta có:
$$\frac{3}{2}P = \left(\frac{3}{2}a + 9b + 9c\right)(a + b + c) \ge \left(\sqrt{\frac{3}{2} }a + 3b + 3c\right)^2 \ge (a + 2b + 3c)^2 = 1 \Rightarrow P \ge \frac{2}{3}.$$

Mặt khác, khi $a = 0, b = 0, c = \dfrac{1}{3}$ thì $P = \dfrac{2}{3}$. Suy ra $\min P = \dfrac{2}{3}$.

Áp dụng bất đẳng thức Cauchy, ta có:
$$4P = (a + 6b + 6c)(4a + 4b + 4c) \le \frac{(5a + 10b + 10c)^2}{4} \le \frac{(5a + 10b + 15c)^2}{4}$$
$$\Rightarrow 4P \le \frac{25(a + 2b + 3c)^2}{4} = \frac{25}{4} \Rightarrow P \le \frac{25}{16}.$$

Mặt khác, khi $a = \dfrac{1}{4}, b = \dfrac{3}{8}, c = 0$ thì $P = \dfrac{25}{16}$. Suy ra $\max P = \dfrac{25}{16}$.

## Câu IV

*Cho tam giác $ABC$ có ba góc nhọn ($AB < AC$), nội tiếp đường tròn $(O)$. Ba đường cao $AD, BE$ và $CF$ của tam giác $ABC$ cùng đi qua điểm $H$. Đường thẳng $EF$ cắt đường thẳng $AD$ tại điểm $Q$. Gọi $M$ và $I$ lần lượt là trung điểm của các đoạn thẳng $BC$ và $AH$. Đường thẳng $IM$ cắt đường thẳng $EF$ tại điểm $K$.*

1) *Chứng minh tam giác $AEK$ đồng dạng với tam giác $ABM$.*

2) *Đường thẳng $EF$ cắt đường thẳng $BC$ tại điểm $S$, đường thẳng $SI$ cắt đường thẳng $MQ$ tại điểm $T$. Chứng minh bốn điểm $A, T, H$ và $M$ cùng thuộc một đường tròn.*

3) *Tia $TH$ cắt đường tròn $(O)$ tại điểm $P$. Chứng minh ba điểm $A, K$ và $P$ là ba điểm thẳng hàng.*

### Lời giải

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/figures/fig-02-1.svg' | relative_url }}" alt="Hình vẽ minh họa Câu IV: Tam giác ABC nội tiếp (O)">
</figure>

**1)** Chứng minh được $\triangle AEF \sim \triangle ABC$. Suy ra $\widehat{AEK} = \widehat{ABM}$ (1).

Lại có $ME = MF = \dfrac{1}{2}BC$, $IE = IF$ nên $MI$ là trung trực của $EF$. Dẫn đến $K$ là trung điểm của đoạn thẳng $EF$. Suy ra $\dfrac{EA}{BA} = \dfrac{EK}{BM}$ (2).

Từ (1) và (2) suy ra $\triangle AEK \sim \triangle ABM$.

**2)** Ta có $ID \perp SM$, $SK \perp IM$ (do $MI$ là trung trực của $EF$) nên $Q$ là trực tâm tam giác $ISM$, suy ra $QI \cdot QD = QT \cdot QM$.

Do 4 điểm $I, F, D, E$ cùng thuộc đường tròn Euler của $\triangle ABC$ nên $QI \cdot QD = QE \cdot QF$.

Do 4 điểm $A, E, H, F$ cùng thuộc đường tròn nên $QE \cdot QF = QA \cdot QH$.

Suy ra $QT \cdot QM = QA \cdot QH \Rightarrow \triangle QTA \sim \triangle QHM$. Suy ra tứ giác $ATHM$ là tứ giác nội tiếp. Do đó 4 điểm $A, T, H$ và $M$ cùng thuộc một đường tròn.

**3)** Gọi $P'$ là giao điểm của $AK$ và $TH$. Do $A, T, H, M$ cùng thuộc một đường tròn nên:
$$\widehat{P'TM} = \widehat{MAH} \left(= \frac{1}{2}\operatorname{sđ}\widehat{HM}\right).$$

Xét tam giác vuông $IEM$ có $IE^2 = IK \cdot IM = IA^2 \Rightarrow \triangle IKA \sim \triangle IAM \Rightarrow \widehat{AKI} = \widehat{P'KM} = \widehat{MAH}$.

Suy ra $\widehat{P'TM} = \widehat{P'KM}$, dẫn đến tứ giác $TKMP'$ là tứ giác nội tiếp (*).

Kẻ đường kính $AN$ của $(O)$. $SA$ cắt $(O)$ tại điểm thứ hai $J$. Khi đó $BHCN$ là hình bình hành $\Rightarrow H, M, N$ thẳng hàng.

Mặt khác, từ $SJ \cdot SA = SB \cdot SC = SE \cdot SF$ suy ra $J$ thuộc đường tròn đường kính $AH \Rightarrow AJ \perp JM$, mà $AJ \perp JN \Rightarrow J, H, N$ thẳng hàng. Suy ra bốn điểm $N, M, H, J$ thẳng hàng.

Lại có $\widehat{SJM} = \widehat{STM} = \widehat{SKM} = 90^\circ$. Từ (*) suy ra $J, T, M, K, P'$ cùng thuộc một đường tròn. Dẫn tới tứ giác $JTMP'$ nội tiếp.

Ta có $\widehat{NJP'} = \widehat{P'TM} = \widehat{MAH} = \widehat{OAK} = \widehat{NAP'}$.

Suy ra tứ giác $JANP'$ nội tiếp. Suy ra $P' \in (O)$. Do đó $P' \equiv P$. Suy ra ba điểm $A, K, P$ là ba điểm thẳng hàng.

## Câu V

*Cho $2023$ điểm nằm trong một hình vuông cạnh $1$. Một tam giác đều được gọi là phủ điểm $M$ nếu điểm $M$ nằm trong tam giác hoặc nằm trên cạnh của tam giác.*

1) *Chứng minh tồn tại tam giác đều cạnh $\dfrac{1}{\sqrt{2} }$ phủ ít nhất $253$ điểm trong $2023$ điểm đã cho.*

2) *Chứng minh tồn tại tam giác đều cạnh $\dfrac{11}{12}$ phủ ít nhất $506$ điểm trong $2023$ điểm đã cho.*

### Lời giải

**1)** Chia hình vuông cạnh $1$ đã cho thành $8$ tam giác vuông cân như hình bên. Mỗi điểm trong $2023$ điểm đã cho sẽ thuộc một trong $8$ tam giác trên, suy ra một trong các tam giác sẽ chứa ít nhất $\left\lfloor \dfrac{2023}{8} \right\rfloor + 1 = 253$ (điểm).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/figures/fig-02-2.svg' | relative_url }}" alt="Chia hình vuông cạnh 1 thành 8 tam giác vuông cân">
</figure>

Gọi $ABC$ là tam giác vuông cân tại $A$ chứa $253$ điểm đó. Dựng tam giác đều $DBC$ như hình dưới.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/figures/fig-02-3.svg' | relative_url }}" alt="Dựng tam giác đều DBC chứa tam giác vuông cân ABC">
</figure>

Tam giác $DBC$ phủ ít nhất $253$ điểm và có độ dài cạnh là $\dfrac{1}{\sqrt{2} }$.

**2)** Gọi $O$ là tâm hình vuông đã cho. Chia hình vuông thành $4$ tứ giác như hình dưới (bởi hai đường thẳng vuông góc tại $O$ tạo góc $60^\circ$ với cạnh hình vuông). Một trong $4$ tứ giác này chứa ít nhất $\left\lfloor \dfrac{2023}{4} \right\rfloor + 1 = 506$ điểm trong $2023$ điểm đã cho.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/figures/fig-02-4.svg' | relative_url }}" alt="Chia hình vuông thành 4 tứ giác bằng nhau qua tâm O">
</figure>

Gọi $OABC$ là tứ giác chứa $506$ điểm đó.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/figures/fig-02-5.svg' | relative_url }}" alt="Tam giác đều AXY cạnh 11/12 chứa tứ giác OABC">
</figure>

Vì $AD = \dfrac{2}{\sqrt{3} } > \dfrac{11}{12}$ nên trên đoạn $AD$ có điểm $X$ sao cho $AX = \dfrac{11}{12}$. Trên tia $AB$ lấy điểm $Y$ sao cho $AY = \dfrac{11}{12}$. Khi đó tam giác $AXY$ là tam giác đều cạnh $\dfrac{11}{12}$ chứa tứ giác $OABC$ (vì $BC = \dfrac{3 - \sqrt{3} }{6} < \dfrac{5\sqrt{3} - 6}{12} = BE$).

Từ đó suy ra tam giác $AXY$ phủ ít nhất $506$ điểm đã cho.
