---
layout: thtt_article
title: "Hướng dẫn giải đề thi tuyển sinh vào lớp 10, Chuyên Toán TP. Hồ Chí Minh, năm học 2024 – 2025"
slug: "huong-dan-giai-de-thi-tuyen-sinh-lop-10-chuyen-toan-tphcm-2024-2025"
section: "Chuẩn bị thi vào lớp 10 THPT"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh) – Võ Mộng Trình (Bình Định) giới thiệu"
issue: 568
month: 10
year: 2024
magazine_pages: "5–8"
pages: "5–8"
lang: vi
permalink: /thtt/568/huong-dan-giai-de-thi-tuyen-sinh-lop-10-chuyen-toan-tphcm-2024-2025/
---

**Bài 1.** *Cho tập nghiệm của phương trình*
$$(x^2 + ax + b)(x^2 + cx + d)(x^2 + ex + f) = 0$$
*là $\{1; 2; 3; 4; 5; 6\}$. Tính giá trị của biểu thức*
$$T = a^2 + c^2 + e^2 - 2(b + d + f).$$

**Lời giải.** Gọi $x_1, x_2$ là nghiệm của phương trình $x^2 + ax + b = 0$.

Theo định lí Viète, ta có: $x_1 + x_2 = -a$; $x_1 x_2 = b$. Khi đó: $a^2 - 2b = x_1^2 + x_2^2$.

Tương tự: $c^2 - 2d = x_3^2 + x_4^2$; $e^2 - 2f = x_5^2 + x_6^2$.

Do đó:
$$T = a^2 + c^2 + e^2 - 2(b + d + f) = x_1^2 + x_2^2 + x_3^2 + x_4^2 + x_5^2 + x_6^2 = 1^2 + 2^2 + 3^2 + 4^2 + 5^2 + 6^2 = 91.$$

**Bài 2.** *Giải các phương trình sau:*
a) $(\sqrt{x + 5})^3 = 6x + 5$.
b) $\sqrt[3]{3x + 6} + \sqrt{23 - x} = 7$.

**Lời giải.**
a) Đặt $\sqrt{x + 5} = t$ ($t \ge 0$), phương trình đã cho trở thành: $t^3 = 6t^2 - 25$.

Suy ra: $(t - 5)(t^2 - t - 5) = 0 \Leftrightarrow \left[\begin{aligned} &t = 5 \\ &t = \frac{1 + \sqrt{21} }{2} \\ &t = \frac{1 - \sqrt{21} }{2} \quad (\text{loại}) \end{aligned}\right.$

Với $t = 5$, ta có: $\sqrt{x + 5} = 5 \Leftrightarrow x = 20$.

Với $t = \dfrac{1 + \sqrt{21} }{2}$, ta có: $\sqrt{x + 5} = \dfrac{1 + \sqrt{21} }{2} \Leftrightarrow x = \dfrac{1 + \sqrt{21} }{2}$.

Vậy phương trình đã cho có tập nghiệm $S = \left\{20;\, \dfrac{1 + \sqrt{21} }{2}\right\}$.

b) Điều kiện: $x \le 23$. Đặt $a = \sqrt[3]{3x + 6}$; $b = \sqrt{23 - x}$ ($b \ge 0$).

Khi đó ta có:
$$\begin{cases} a + b = 7 \\ a^3 + 3b^2 = 75 \end{cases} \Leftrightarrow \begin{cases} b = 7 - a \\ a^3 + 3b^2 = 75. \end{cases}$$

Thay $b = 7 - a$ vào phương trình $a^3 + 3b^2 = 75$ ta được:
$$a^3 + 3(7 - a)^2 = 75 \Leftrightarrow a^3 + 3a^2 - 42a + 72 = 0$$
$$\Leftrightarrow a^3 - 3a^2 + 6a^2 - 18a - 24a + 72 = 0 \Leftrightarrow (a - 3)(a^2 + 6a - 24) = 0 \Leftrightarrow \left[\begin{aligned} &a = 3 \\ &a = -3 + \sqrt{33} \\ &a = -3 - \sqrt{33}. \end{aligned}\right.$$

- Với $a = 3$, ta có: $\sqrt[3]{3x + 6} = 3 \Leftrightarrow x = 7$ (nhận).
- Với $a = -3 + \sqrt{33}$, ta có: $\sqrt[3]{3x + 6} = -3 + \sqrt{33} \Leftrightarrow x = -110 + 20\sqrt{33}$ (nhận).
- Với $a = -3 - \sqrt{33}$, ta có: $\sqrt[3]{3x + 6} = -3 - \sqrt{33} \Leftrightarrow x = -110 - 20\sqrt{33}$ (nhận).

Vậy phương trình đã cho có tập nghiệm là:
$$S = \left\{7;\, -110 + 20\sqrt{33};\, -110 - 20\sqrt{33}\right\}.$$

**Bài 3.** *Cho tam giác nhọn $ABC$ có các đường cao $BE, CF$ cắt nhau tại $H$ và $M$ là trung điểm của $BC$. Đường thẳng qua $A$ và vuông góc với $EF$ cắt đường trung trực của $BC$ tại $O$.*
a) *Chứng minh $AH = 2OM$.*
b) *Chứng minh $O$ là tâm đường tròn ngoại tiếp tam giác $ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/figures/fig-02-bai3.svg' | relative_url }}" alt="Hình vẽ Bài 3 đề thi Chuyên Toán TP.HCM 2024–2025">
</figure>

**Lời giải.**
a) Gọi $K$ là điểm đối xứng với $H$ qua $M$. Khi đó tứ giác $BHCK$ là hình bình hành, do đó $\widehat{ABK} = \widehat{ACK} = 90^\circ$, suy ra $ABKC$ là tứ giác nội tiếp. Suy ra: $\widehat{KAC} = \widehat{KBC}$ $(1)$.

Tứ giác $BFEC$ nội tiếp (vì $\widehat{BFC} = \widehat{BEC} = 90^\circ$), suy ra: $\widehat{FCB} = \widehat{FEB}$ $(2)$.

Ta lại có: $\widehat{KBC} = \widehat{FCB}$ (vì $CH \parallel BK$) $(3)$.

Từ $(1)$, $(2)$ và $(3)$ suy ra:
$$\widehat{KAC} = \widehat{FEB} = 90^\circ - \widehat{AEF} = \widehat{OAC}.$$

Suy ra ba điểm $A, O, K$ thẳng hàng.

Tam giác $AHK$ có $MH = MK$ và $MO \parallel AH$ nên $OA = OK$. Do đó $OM$ là đường trung bình của tam giác $AHK$, nên $AH = 2OM$.

b) Ta có $OA = OK = OB = OC$ nên $O$ là tâm đường tròn ngoại tiếp tam giác $ABC$.

**Bài 4.** *Với các số thực dương $a, b$ thỏa mãn $a^2 + b^2 \le 2$.*
a) *Chứng minh $a + b \le 2$.*
b) *Tìm giá trị nhỏ nhất của biểu thức*
$$P = \sqrt{a^2 + b^2} + \frac{2024}{a + b + 2}.$$

**Lời giải.**
a) Ta có:
$$a + b = \sqrt{(a + b)^2} \le \sqrt{(a + b)^2 + (a - b)^2} = \sqrt{2(a^2 + b^2)}.$$
Do đó: $a + b \le \sqrt{2(a^2 + b^2)} \le \sqrt{2 \cdot 2} = 2$.

b) Áp dụng bất đẳng thức ở câu a) ta được:
$$P = \sqrt{a^2 + b^2} + \frac{2024}{a + b + 2} \ge \frac{\sqrt{2} }{2}(a + b) + \frac{2024}{a + b + 2}$$
$$= \frac{\sqrt{2} }{2}(a + b + 2) + \frac{8\sqrt{2} }{a + b + 2} + \frac{2024 - 8\sqrt{2} }{a + b + 2} - \sqrt{2}$$
$$\ge 2\sqrt{\frac{\sqrt{2} }{2}(a + b + 2) \cdot \frac{8\sqrt{2} }{a + b + 2} } + \frac{2024 - 8\sqrt{2} }{4} - \sqrt{2} = 4\sqrt{2} + \frac{2024 - 8\sqrt{2} }{4} - \sqrt{2} = \sqrt{2} + 506.$$

Dấu "=" xảy ra khi
$$\begin{cases} a = b \\ a + b = 2 \\ a^2 + b^2 \le 2 \\ \dfrac{\sqrt{2} }{2}(a + b + 2) = \dfrac{8\sqrt{2} }{a + b + 2} \end{cases} \Leftrightarrow a = b = 1.$$

Vậy giá trị nhỏ nhất của $P$ là $\sqrt{2} + 506$ khi $a = b = 1$.

**Bài 5.** *Cho tam giác nhọn $ABC$ ($AB < AC$) nội tiếp đường tròn $(O)$. Gọi $E$ là điểm bất kì trên cung nhỏ $BC$ của $(O)$ ($BE < BA$). Trên các cạnh $AB, AC$ lần lượt lấy các điểm $K, L$ sao cho $BK = BE$, $CL = CE$. Gọi $M, N$ lần lượt là trung điểm của $BC$ và $KL$.*
a) *Chứng minh $\widehat{BNC} = 90^\circ$.*
b) *Gọi $F$ là điểm thuộc $(O)$ sao cho $EF$ song song với $BC$. Chứng minh $MN$ song song với $AF$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/figures/fig-02-bai5.svg' | relative_url }}" alt="Hình vẽ Bài 5 đề thi Chuyên Toán TP.HCM 2024–2025">
</figure>

**Lời giải.**
a) Gọi $P$ là điểm đối xứng với $B$ qua $N$, khi đó tứ giác $BKPL$ là hình bình hành. Suy ra $BK \parallel LP$. Do đó:
$$\widehat{BAC} = \widehat{ALP} \Rightarrow 180^\circ - \widehat{BAC} = 180^\circ - \widehat{ALP} \Rightarrow \widehat{BEC} = \widehat{PLC}.$$

Xét $\triangle BEC$ và $\triangle PLC$ có: $CE = CL$ (giả thiết); $\widehat{BEC} = \widehat{PLC}$ (chứng minh trên); $BE = LP$ ($= BK$).

Do đó $\triangle BEC = \triangle PLC$ (c.g.c) nên $CB = CP$.

$\triangle BCP$ cân tại $C$ có $CN$ là đường trung tuyến nên $CN$ cũng là đường cao. Suy ra: $CN \perp BL$ (tức $CN \perp BP$) nên $\widehat{BNC} = 90^\circ$.

b) Ta có: $\widehat{ACP} = \widehat{BCE}$ (vì $\triangle BEC = \triangle PLC$); $\widehat{BCE} = \widehat{CEF}$ (vì $EF \parallel BC$); $\widehat{CEF} = \widehat{CAF}$ (cùng chắn cung $\overset{\frown}{CF}$).

Do đó: $\widehat{ACP} = \widehat{CAF} \Rightarrow AF \parallel CP$.

Lại có: $MN \parallel CP$ (vì $MN$ là đường trung bình của $\triangle BCP$), suy ra $MN \parallel AF$ (đpcm).

**Bài 6.**
a) *Cho một hình vuông cạnh $8\text{ cm}$ có chứa bên trong $2024$ điểm phân biệt. Chứng minh rằng có thể vẽ được một đường tròn bán kính $1{,}5\text{ cm}$ có chứa bên trong ít nhất $127$ điểm trên.*
b) *Cặp số nguyên dương $(a; b)$ được gọi là cặp số "may mắn" của số $n$ nếu $a + b = n$ và tồn tại số nguyên tố $p$ thỏa mãn đẳng thức $\dfrac{4}{a} + \dfrac{4}{b} = \dfrac{1}{p}$. Tìm tất cả các cặp số "may mắn" của số $2025$.*

**Lời giải.**
a) Chia hình vuông trên thành $16$ hình vuông nhỏ (mỗi hình vuông nhỏ có cạnh $2\text{ cm}$). Theo nguyên lý Dirichlet tồn tại ít nhất $\left\lceil\dfrac{2024}{16}\right\rceil = 127$ điểm cùng thuộc một hình vuông nhỏ.

Với hình vuông nhỏ cạnh $2\text{ cm}$, ta vẽ một đường tròn bán kính $1{,}5\text{ cm}$ có tâm tại tâm $O$ của hình vuông nhỏ đó. Ta dễ thấy khoảng cách từ $O$ đến mọi điểm $C$ bất kỳ trong hình vuông nhỏ luôn bé hơn hoặc bằng $\sqrt{2} < 1{,}5\text{ cm}$. Khi đó đường tròn này phủ hết hình vuông nhỏ, do vậy có ngay điều phải chứng minh.

b) Với $n = 2025$ thì $\begin{cases} a + b = 2025 \\ \dfrac{4}{a} + \dfrac{4}{b} = \dfrac{1}{p}. \end{cases}$

Do đó $\dfrac{4(a + b)}{ab} = \dfrac{1}{p} \Rightarrow ab = 8100p$.

Khi đó $(a; b)$ là nghiệm nguyên dương của phương trình $x^2 - 2025x + 8100p = 0$.

Do đó yêu cầu bài toán tương đương với $\Delta$ là số chính phương, $S = 2025 > 0$, $P = 8100p > 0$.

Ta có $\Delta = 2025^2 - 4 \cdot 8100p$ là số chính phương $\Rightarrow 2025^2 - 2025 \cdot 16p$ là số chính phương $\Rightarrow 2025 - 16p$ là số chính phương (vì $2025 = 45^2$ là số chính phương).

Đặt $2025 - 16p = q^2$ ($q$ lẻ) $\Rightarrow (45 - q)(45 + q) = 16p$.

Ta có $45 + q > 45 - q$ và $45 + q$, $45 - q$ đều là số chẵn. Vì $45 - q \ge 1$, $45 + q \ge 45 \Rightarrow 16p \ge 45 \Rightarrow p > 2 \Rightarrow p$ lẻ. Vậy ta xét các trường hợp sau:
- $45 - q = 2;\; 45 + q = 8p \Rightarrow q = 43;\; p = 11$.
- $45 - q = 4;\; 45 + q = 4p \Rightarrow q = 41;\; p = \dfrac{43}{2}$ (loại).
- $45 - q = 8;\; 45 + q = 2p \Rightarrow q = 37;\; p = 41$.

Vậy $p = 11$; $p = 41$.
- Với $p = 11$ thì ta tìm được $(a; b) \in \{(1980; 45),\, (45; 1980)\}$.
- Với $p = 41$ thì ta tìm được $(a; b) \in \{(180; 1845),\, (1845; 180)\}$.

Vậy các cặp số "may mắn" của $2025$ là:
$$(1980; 45),\; (45; 1980),\; (180; 1845),\; (1845; 180).$$
