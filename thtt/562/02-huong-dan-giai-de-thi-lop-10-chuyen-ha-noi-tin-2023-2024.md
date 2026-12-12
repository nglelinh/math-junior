---
layout: thtt_article
title: "Hướng dẫn giải đề thi tuyển sinh vào lớp 10 THPT chuyên, TP. Hà Nội, môn Toán (chuyên Tin), năm học 2023–2024"
slug: "02-huong-dan-giai-de-thi-lop-10-chuyen-ha-noi-tin-2023-2024"
section: "Đề thi & Lời giải"
author: "Trần Quang Thuận (GV Trung học Vinschool Ocean Park Hà Nội) giới thiệu"
issue: 562
month: 4
year: 2024
magazine_pages: "7–9"
pages: "7–9"
lang: vi
permalink: /thtt/562/02-huong-dan-giai-de-thi-lop-10-chuyen-ha-noi-tin-2023-2024/
---

*Môn: Toán (chuyên Tin); Thời gian làm bài: 150 phút*

## Câu I

1) *Giải phương trình* $2x + 2 = (5 - x)\sqrt{3x - 2}$. (1)

2) *Giải hệ phương trình*
$$\begin{cases} x + y + 3xy = 9 \\ x^3 + y^3 = 9. \end{cases}$$

### Lời giải

**1)** ĐKXĐ: $x \ge \dfrac{2}{3}$. Khi đó:
$$(1) \Leftrightarrow 5(x - \sqrt{3x - 2}) + \sqrt{3x - 2}(x - \sqrt{3x - 2}) = 0 \Leftrightarrow (x - \sqrt{3x - 2})(5 + \sqrt{3x - 2}) = 0.$$
- TH1: $x = \sqrt{3x - 2} \Rightarrow x^2 - 3x + 2 = 0 \Rightarrow x = 1$ hoặc $x = 2$ (thỏa mãn).
- TH2: $5 + \sqrt{3x - 2} = 0$ (vô nghiệm).

Tập nghiệm của phương trình là $S = \{1; 2\}$.

**2)** Đặt $S = x + y, P = xy$ ($S^2 \ge 4P$). Hệ trở thành $S + 3P = 9$ và $S^3 - 3PS = 9$. Thay $P = \dfrac{9 - S}{3}$ vào phương trình thứ hai:
$$S^3 + S^2 - 9S - 9 = 0 \Leftrightarrow (S + 1)(S - 3)(S + 3) = 0 \Leftrightarrow S \in \{-1, 3, -3\}.$$
- $S = -1 \Rightarrow P = \dfrac{10}{3}$ (loại vì $S^2 < 4P$).
- $S = -3 \Rightarrow P = 4$ (loại vì $S^2 < 4P$).
- $S = 3 \Rightarrow P = 2 \Rightarrow (x; y) \in \{(1; 2), (2; 1)\}$.

Vậy tập nghiệm của hệ là $\{(1; 2), (2; 1)\}$.

## Câu II

1) *Cho $p$ là số nguyên tố lớn hơn $3$. Chứng minh số $A = 2^{p^2 + 2} - 8$ chia hết cho $21$.*

2) *Tìm tất cả các số nguyên $x$ và $y$ thỏa mãn $x^3 - y^3 = 2(x - y)^2 + 17$.*

### Lời giải

**1)** Vì $p$ nguyên tố lớn hơn $3$ nên $p$ lẻ và $3 \nmid p$, suy ra $p^2 \equiv 1 \pmod 3 \Rightarrow p^2 + 2 = 3n\ (n \in \mathbb{N}^*)$. Khi đó $A = 2^{3n} - 8 = (8^n - 1) - 7 \vdots 7$.

Mặt khác $p^2 + 2 = 2k + 1\ (k \in \mathbb{N}^*)$ nên $A = 2^{2k+1} - 8 = 2(4^k - 1) - 6 \vdots 3$. Vì $\gcd(3, 7) = 1$ nên $A \vdots 21$.

**2)** Viết $(x - y)(x^2 + xy + y^2) = 2(x - y)^2 + 17$. Do vế phải dương nên $x - y > 0$ và $(x - y) \mid 17$, tức $x - y \in \{1, 17\}$.
- TH1: $x - y = 1 \Rightarrow x^3 - y^3 = 19 \Rightarrow (x; y) \in \{(3; 2), (-2; -3)\}$.
- TH2: $x - y = 17 \Rightarrow xy = -\dfrac{254}{3}$ (loại).

Vậy $(x; y) = (3; 2)$ hoặc $(x; y) = (-2; -3)$.

## Câu III

1) *Cho đa thức $f(x) = x^4 + 2x^3 + 3x^2 + 2022x + 2023$. Chứng minh đa thức $f(x)$ không có nghiệm hữu tỉ.*

2) *Với các số thực $a, b, c$ thỏa mãn $(a + 1)(b + 1)(c + 1) = (a - 1)(b - 1)(c - 1)$, tìm giá trị nhỏ nhất của $A = \lvert a \rvert + \lvert b \rvert + \lvert c \rvert$.*

### Lời giải

**1)** Đa thức $f(x)$ có hệ số nguyên và hệ số bậc cao nhất bằng $1$, nên nếu có nghiệm hữu tỉ $x = a$ thì $a \in \mathbb{Z}$ và $a \mid 2023$, suy ra $a$ lẻ. Khi đó $f(a) = a^4 + 2a^3 + 3a^2 + 2022a + 2023$ là số lẻ, mâu thuẫn với $f(a) = 0$. Vậy $f(x)$ không có nghiệm hữu tỉ.

**2)** Khai triển giả thiết thu được $ab + bc + ca = -1$. Ta có:
$$A^2 = (a + b + c)^2 + 2(\lvert ab \rvert + \lvert bc \rvert + \lvert ca \rvert) + 2 \ge 0 + 2\lvert ab + bc + ca \rvert + 2 = 4 \Rightarrow A \ge 2.$$
Dấu "=" xảy ra khi $a = 1, b = -1, c = 0$. Vậy $\min A = 2$.

## Câu IV

*Cho hai đường tròn $(O; R)$ và $(O'; R')$ cắt nhau tại hai điểm phân biệt $A$ và $B$ ($R < R' < OO'$). Gọi $PQ$ là tiếp tuyến chung của hai đường tròn $(O)$ và $(O')$ với $P \in (O), Q \in (O')$. Đường thẳng $PQ$ cắt đường thẳng $OO'$ tại $S$. Qua $S$ vẽ một đường thẳng cắt $(O)$ tại $E, F$ và cắt $(O')$ tại $G, H$ sao cho $SE < SF < SG < SH$.*

1) *Chứng minh $OE \parallel O'G$.*

2) *Chứng minh $SA^2 = SP \cdot SQ$.*

3) *Tiếp tuyến tại $A$ của $(O)$ cắt $OO'$ tại $M$. Tiếp tuyến tại $A$ của $(O')$ cắt $OO'$ tại $N$. Đường thẳng $ME$ cắt $AB$ tại $I$. Chứng minh $\dfrac{EA^2}{EB^2} = \dfrac{IA}{IB}$ và ba điểm $N, I, H$ thẳng hàng.*

### Lời giải

**1)** Gọi $K, K'$ lần lượt là hình chiếu của $O, O'$ trên $SE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-02-1.svg' | relative_url }}" alt="Hình vẽ Câu IV ý 1: Chứng minh OE song song O'G">
</figure>

Khi đó $\dfrac{OK}{O'K'} = \dfrac{SO}{SO'} = \dfrac{OP}{O'Q} = \dfrac{R}{R'} = \dfrac{OE}{O'G}$. Suy ra $\triangle OEK \sim \triangle O'GK'$ (cạnh huyền – cạnh góc vuông) $\Rightarrow \widehat{OEK} = \widehat{O'GK'} \Rightarrow OE \parallel O'G$.

**2)** Đường thẳng $SA$ cắt lại $(O)$ tại $C$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-02-2.svg' | relative_url }}" alt="Hình vẽ Câu IV ý 2: Chứng minh SA^2 = SP.SQ">
</figure>

Tương tự câu 1 ta có $OC \parallel O'A$, suy ra $\dfrac{SC}{SA} = \dfrac{R}{R'} = \dfrac{SP}{SQ} \Rightarrow CP \parallel AQ$. Do đó $\widehat{SQA} = \widehat{SPC} = \widehat{SAP} \Rightarrow \triangle SPA \sim \triangle SAQ \Rightarrow SA^2 = SP \cdot SQ$.

**3)** Gọi $X$ là giao điểm thứ hai của $ME$ và $(O)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-02-3.svg' | relative_url }}" alt="Hình vẽ Câu IV ý 3: Chứng minh N, I, H thẳng hàng">
</figure>

Ta có $\triangle MAE \sim \triangle MXA \Rightarrow \dfrac{AE}{XA} = \dfrac{MA}{MX}$ và $\triangle IAE \sim \triangle IXB \Rightarrow \dfrac{AE}{XB} = \dfrac{IA}{IX}$. Nhân vế theo vế được $\dfrac{AE^2}{XA \cdot XB} = \dfrac{IA \cdot MA}{IX \cdot MX}$. Tương tự $\dfrac{BE^2}{XA \cdot XB} = \dfrac{IB \cdot MB}{IX \cdot MX}$. Vì $MA = MB$ nên $\dfrac{EA^2}{EB^2} = \dfrac{IA}{IB}$.

Gọi $D$ là giao điểm thứ hai của $SA$ và $(O')$. Từ $\dfrac{AE}{GD} = \dfrac{R}{R'}$ và $\triangle SGD \sim \triangle SAH$ suy ra $\dfrac{AE}{AH} = \dfrac{R}{R'}\cdot\dfrac{SG}{SA}$. Tương tự $\dfrac{BE}{BH} = \dfrac{R}{R'}\cdot\dfrac{SG}{SB}$. Vì $SA = SB$ nên $\dfrac{EA}{EB} = \dfrac{HA}{HB}$.

Gọi $I' = NH \cap AB$. Tương tự trên ta có $\dfrac{HA^2}{HB^2} = \dfrac{I'A}{I'B} \Rightarrow \dfrac{IA}{IB} = \dfrac{I'A}{I'B} \Rightarrow I \equiv I'$. Vậy $N, I, H$ thẳng hàng.

## Câu V

*Trên bàn có hai túi kẹo: túi thứ nhất có $18$ viên, túi thứ hai có $21$ viên. An và Bình luân phiên lấy $1$ viên từ một túi bất kỳ hoặc mỗi túi $1$ viên. Người đầu tiên không đi được là thua. Nếu An đi trước, hãy chỉ ra chiến thuật để An thắng.*

### Lời giải

Định nghĩa **trạng thái chiến thắng** là trạng thái mà sau lượt đi, số viên kẹo còn lại trong **cả hai túi đều là số chẵn**.

- **Lượt đầu tiên:** An lấy $1$ viên ở túi thứ hai, đưa số kẹo hai túi về $(18; 20)$ (cả hai đều chẵn).
- **Lượt của Bình:** Dù Bình chọn một trong $3$ nước đi (lấy $1$ viên túi 1, lấy $1$ viên túi 2, hoặc mỗi túi $1$ viên), sau lượt của Bình luôn có ít nhất một túi có số kẹo lẻ.
- **Các lượt tiếp theo của An:** Nếu cả hai túi đều lẻ, An lấy mỗi túi $1$ viên; nếu chỉ một túi lẻ, An lấy $1$ viên ở túi lẻ đó. Khi ấy cả hai túi lại trở về số chẵn.

Vì số kẹo hữu hạn và giảm dần sau mỗi lượt, cuối cùng An sẽ đưa cả hai túi về $(0; 0)$, khiến Bình không thể đi tiếp và An thắng cuộc.
