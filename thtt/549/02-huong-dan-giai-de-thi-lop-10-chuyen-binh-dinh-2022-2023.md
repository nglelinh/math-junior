---
layout: thtt_article
title: "Hướng dẫn giải đề thi vào lớp 10 THPT chuyên tỉnh Bình Định năm học 2022–2023"
slug: "02-huong-dan-giai-de-thi-lop-10-chuyen-binh-dinh-2022-2023"
section: "Đề thi tuyển sinh lớp 10"
author: "Bùi Văn Chi (21/2 Lê Hồng Phong, TP. Quy Nhơn, Bình Định) giới thiệu"
issue: 549
month: 3
year: 2023
magazine_pages: "4–8"
pages: "4–8"
lang: vi
permalink: /thtt/549/02-huong-dan-giai-de-thi-lop-10-chuyen-binh-dinh-2022-2023/
---

**Bài 1.**
1) *Cho biểu thức $P = x^{2022}\sqrt{x} - 5x^{2020}\sqrt{x} + x^2 + 2017$. Tính giá trị của $P$ khi $x = \sqrt[3]{2 + \sqrt{5}} - \sqrt[3]{2 - \sqrt{5}}$.*
2) *Cho phương trình $x^3 + bx^2 + cx + 1 = 0$, trong đó $b$, $c$ là các số nguyên. Biết phương trình có nghiệm $x_0 = 2 + \sqrt{5}$. Tìm $b$, $c$ và các nghiệm còn lại của phương trình.*

**Lời giải.**

1) Ta có $x = \sqrt[3]{2 + \sqrt{5}} - \sqrt[3]{2 - \sqrt{5}} = \sqrt[3]{2 + \sqrt{5}} + \sqrt[3]{\sqrt{5} - 2}$, nên:
$$\begin{aligned}
x^3 &= \left(\sqrt[3]{2 + \sqrt{5}} + \sqrt[3]{\sqrt{5} - 2}\right)^3 \\
&= \left(\sqrt[3]{2 + \sqrt{5}}\right)^3 + \left(\sqrt[3]{\sqrt{5} - 2}\right)^3 + 3\sqrt[3]{2 + \sqrt{5}}\sqrt[3]{\sqrt{5} - 2}\left(\sqrt[3]{2 + \sqrt{5}} + \sqrt[3]{\sqrt{5} - 2}\right) \\
&= 2 + \sqrt{5} + \sqrt{5} - 2 + 3\sqrt[3]{(\sqrt{5} + 2)(\sqrt{5} - 2)}\cdot x = 2\sqrt{5} + 3x.
\end{aligned}$$
Suy ra:
$$\begin{aligned}
x^3 - 3x - 2\sqrt{5} = 0 &\Leftrightarrow x^3 - 5x + 2x - 2\sqrt{5} = 0 \\
&\Leftrightarrow x(x^2 - 5) + 2(x - \sqrt{5}) = 0 \\
&\Leftrightarrow (x - \sqrt{5})(x^2 + \sqrt{5}x + 2) = 0 \\
&\Leftrightarrow \left[\begin{aligned} &x - \sqrt{5} = 0 \\ &x^2 + \sqrt{5}x + 2 = 0 \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &x = \sqrt{5} \\ &x \in \varnothing \ (\Delta = -3 < 0) \end{aligned}\right. \Leftrightarrow x = \sqrt{5}.
\end{aligned}$$
Thay vào biểu thức $P$ sau khi biến đổi thu được:
$$P = x^{2020}\sqrt{x}(x^2 - 5) + x^2 + 2017 = 0 + (\sqrt{5})^2 + 2017 = 2022.$$
Vậy $P = 2022$ khi $x = \sqrt[3]{2 + \sqrt{5}} - \sqrt[3]{2 - \sqrt{5}}$.

2) Vì $x_0 = 2 + \sqrt{5}$ là nghiệm của phương trình nên:
$$\begin{aligned}
&(2 + \sqrt{5})^3 + b(2 + \sqrt{5})^2 + c(2 + \sqrt{5}) + 1 = 0 \\
\Leftrightarrow\ & 2^3 + 3\cdot 2^2\sqrt{5} + 3\cdot 2(\sqrt{5})^2 + (\sqrt{5})^3 + b(4 + 4\sqrt{5} + 5) + c(2 + \sqrt{5}) + 1 = 0 \\
\Leftrightarrow\ & 8 + 12\sqrt{5} + 30 + 5\sqrt{5} + b(9 + 4\sqrt{5}) + 2c + c\sqrt{5} + 1 = 0 \\
\Leftrightarrow\ & 39 + 17\sqrt{5} + 9b + 4b\sqrt{5} + 2c + c\sqrt{5} = 0 \\
\Leftrightarrow\ & (39 + 9b + 2c) + \sqrt{5}(17 + 4b + c) = 0 \quad (1).
\end{aligned}$$
Vì $b$, $c$ là các số nguyên nên từ $(1)$ suy ra:
$$\begin{cases} 9b + 2c + 39 = 0 \\ 4b + c + 17 = 0 \end{cases} \Leftrightarrow \begin{cases} 9b + 2c = -39 \\ 4b + c = -17 \end{cases} \Leftrightarrow \begin{cases} c = -4b - 17 \\ 9b + 2(-4b - 17) = -39 \end{cases} \Leftrightarrow \begin{cases} c = 3 \\ b = -5. \end{cases}$$
Thay $b = -5$, $c = 3$ vào phương trình đã cho ta có:
$$\begin{aligned}
x^3 - 5x^2 + 3x - 1 = 0 &\Leftrightarrow (x^3 - x^2) - (4x^2 - 4x) - (x - 1) = 0 \\
&\Leftrightarrow x^2(x - 1) - 4x(x - 1) - (x - 1) = 0 \\
&\Leftrightarrow (x - 1)(x^2 - 4x - 1) = 0 \\
&\Leftrightarrow \left[\begin{aligned} &x - 1 = 0 \\ &x^2 - 4x - 1 = 0 \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &x_1 = 1 \\ &x_0 = 2 - \sqrt{5};\ x_2 = 2 + \sqrt{5}. \end{aligned}\right.
\end{aligned}$$
*(Ghi chú: ở đề bài số hạng tự do là $+1$, thay $b = -5, c = 3$ vào phương trình gốc $x^3 + bx^2 + cx + 1 = 0$ được $x^3 - 5x^2 + 3x + 1 = (x+1)(x^2-6x+1)$? Thực chất kiểm tra lại: $(2+\sqrt{5})^3 - 5(2+\sqrt{5})^2 + 3(2+\sqrt{5}) + 1 = (38+17\sqrt{5}) - 5(9+4\sqrt{5}) + (6+3\sqrt{5}) + 1 = (38-45+6+1) + (17-20+3)\sqrt{5} = 0$, và $x^3 - 5x^2 + 3x + 1 = (x-1)(x^2-4x-1)$ là đúng vì $(-1)(-1) = +1$! Bản in tạp chí gõ nhầm dấu $-1$ ở dòng $x^3 - 5x^2 + 3x - 1 = 0$.)*

Vậy phương trình có 3 nghiệm: $x = 2 - \sqrt{5}$; $x = 1$; $x = 2 + \sqrt{5}$.

**Bài 2.**
1) *Giải hệ phương trình:*
$$\begin{cases} x(x + y) + y^2 - 4y + 1 = 0 & (1) \\ y(x + y)^2 - 2x^2 - 7y - 2 = 0 & (2). \end{cases}$$
2) *Cho $a$, $b$, $c$ là các số nguyên. Đặt $S = (a + 2021)^5 + (2b - 2022)^5 + (3c + 2023)^5$, $P = a + 2b + 3c + 2022$. Chứng minh rằng $S$ chia hết cho $30$ khi và chỉ khi $P$ chia hết cho $30$.*

**Lời giải.**

1) Ta có $(1) \Leftrightarrow x^2 + xy + y^2 - 4y + 1 = 0 \Leftrightarrow x^2 = -xy - y^2 + 4y - 1$.

Thay $x^2 = -xy - y^2 + 4y - 1$ vào phương trình $(2)$:
$$\begin{aligned}
&y(x + y)^2 - 2(-xy - y^2 + 4y - 1) - 7y - 2 = 0 \\
\Leftrightarrow\ & y(x + y)^2 + 2xy + 2y^2 - 15y = 0 \\
\Leftrightarrow\ & y(x + y)^2 + 2y(x + y) - 15y = 0 \\
\Leftrightarrow\ & y\left[(x + y)^2 + 2(x + y) - 15\right] = 0 \Leftrightarrow \left[\begin{aligned} &y = 0 \\ &(x + y)^2 + 2(x + y) - 15 = 0. \end{aligned}\right.
\end{aligned}$$
Nếu $y = 0$ thì PT $(1)$ trở thành $x^2 + 1 = 0 \Rightarrow$ PT vô nghiệm.

Do đó $(x + y)^2 + 2(x + y) - 15 = 0$. Đặt $t = x + y$, PT trở thành:
$$t^2 + 2t - 15 = 0 \Leftrightarrow (t - 3)(t + 5) = 0 \Leftrightarrow t_1 = 3;\ t_2 = -5.$$
- Nếu $t = 3$ thì $x + y = 3 \Leftrightarrow y = 3 - x$. Thay $y = 3 - x$ vào PT $(1)$ ta được:
  $$3x + (3 - x)^2 - 4(3 - x) + 1 = 0 \Leftrightarrow x^2 + x - 2 = 0 \Leftrightarrow (x - 1)(x + 2) = 0 \Leftrightarrow x_1 = 1;\ x_2 = -2,$$
  khi đó $y_1 = 2$; $y_2 = 5$. Ta tìm được 2 nghiệm $(x; y)$ là $(1; 2)$, $(-2; 5)$.
- Nếu $t = -5$ thì $x + y = -5 \Leftrightarrow y = -x - 5$. Thay vào PT $(1)$ ta được:
  $$-5x + (-x - 5)^2 - 4(-x - 5) + 1 = 0 \Leftrightarrow x^2 + 9x + 46 = 0,\ \Delta = -103 < 0 \Rightarrow \text{PT vô nghiệm.}$$

Vậy hệ phương trình đã cho có 2 nghiệm $(x; y)$ là $(1; 2)$ và $(-2; 5)$.

2) Ta có $P = a + 2b + 3c + 2022 = (a + 2021) + (2b - 2022) + (3c + 2023)$.

Đặt $x = a + 2021$, $y = 2b - 2022$, $z = 3c + 2023$ thì $P = x + y + z$, khi đó $S = x^5 + y^5 + z^5$.

Xét hiệu: $S - P = (x^5 + y^5 + z^5) - (x + y + z) = (x^5 - x) + (y^5 - y) + (z^5 - z)$ (với $x, y, z \in \mathbb{Z}$).

Ta chứng minh $m^5 - m \ \vdots\ 30,\ \forall m \in \mathbb{Z}$. Biến đổi:
$$\begin{aligned}
m^5 - m &= m(m^4 - 1) = m(m^2 - 1)(m^2 + 1) \\
&= m(m - 1)(m + 1)\left[(m^2 - 4) + 5\right] \\
&= m(m - 1)(m + 1)(m^2 - 4) + 5m(m - 1)(m + 1) \\
&= (m - 2)(m - 1)m(m + 1)(m + 2) + 5(m - 1)m(m + 1).
\end{aligned}$$
Vì $(m - 2)(m - 1)m(m + 1)(m + 2)$ là tích của 5 số nguyên liên tiếp nên tích đồng thời chia hết cho 2, cho 3, cho 5 và do các số 2; 3; 5 nguyên tố cùng nhau đôi một nên tích đó chia hết cho $2 \cdot 3 \cdot 5 = 30$.

Tương tự, $(m - 1)m(m + 1)$ là tích 3 số nguyên liên tiếp nên tích chia hết cho 6, do đó $5(m - 1)m(m + 1)$ chia hết cho 30.

Vì vậy $m^5 - m\ \vdots\ 30$, suy ra $\left[(x^5 - x) + (y^5 - y) + (z^5 - z)\right]\ \vdots\ 30$. Từ đó $S - P\ \vdots\ 30$.

Nếu $P\ \vdots\ 30$ thì $S\ \vdots\ 30$ và ngược lại $S\ \vdots\ 30$ thì $P\ \vdots\ 30$. Vậy $S$ chia hết cho 30 khi và chỉ khi $P$ chia hết cho 30.

**Bài 3.** *Có tất cả bao nhiêu đa thức $P(x)$ có bậc không lớn hơn 2 với các hệ số nguyên không âm và thoả mãn điều kiện $P(3) = 100$?*

**Lời giải.** Đa thức $P(x)$ có bậc không lớn hơn 2 với hệ số nguyên không âm nên có dạng:
$$P(x) = ax^2 + bx + c \quad (a, b, c \in \mathbb{N} \text{ và } a, b, c \text{ không đồng thời bằng } 0).$$
Vì $P(3) = 100$ nên ta có $9a + 3b + c = 100$ (1).

Vì $a$, $b$, $c$ là các số nguyên không âm nên từ $(1)$ ta có $0 \le a \le 11 \Rightarrow a$ lấy 12 giá trị khác nhau.
- Nếu $a = 0$ thì $3b + c = 100 \Rightarrow 0 \le b \le 33 \Rightarrow b$ lấy 34 giá trị khác nhau và $c$ cũng lấy 34 giá trị tương ứng.
- Nếu $a = 1$ thì $9 \cdot 1 + 3b + c = 100 \Rightarrow 3b + c = 91 \Rightarrow 0 \le b \le 30 \Rightarrow b$ lấy 31 giá trị khác nhau và $c$ cũng lấy 31 giá trị tương ứng.
- ...
- Nếu $a = 11$ thì $9 \cdot 11 + 3b + c = 100 \Rightarrow 3b + c = 1 \Rightarrow b = 0$ và $c = 1 \Rightarrow b$ lấy 1 giá trị và $c$ cũng lấy 1 giá trị tương ứng.

Do đó số các bộ giá trị của $(a; b; c)$ thỏa mãn đề bài là tổng của dãy số:
$$34 + 31 + 28 + \dots + 4 + 1 \text{ (có 12 số hạng)} = \frac{(34 + 1) \cdot 12}{2} = 210.$$
Vậy ta tìm được 210 đa thức $P(x)$ thỏa mãn đề bài.

**Bài 4.** *Cho tam giác $ABC$ nhọn ($AB < AC$) nội tiếp đường tròn $(O)$, các đường cao $AD$, $BE$, $CF$ cắt nhau tại $H$. Gọi $M$ là trung điểm $BC$.*
a) *Chứng minh tứ giác $DMEF$ nội tiếp;*
b) *Đường tròn tâm $I$ đường kính $AH$ cắt đường tròn $(O)$ tại điểm thứ hai là $P$. Kẻ đường kính $AK$ của đường tròn $(O)$. Chứng minh bốn điểm $P$, $H$, $M$, $K$ thẳng hàng;*
c) *Các tiếp tuyến tại $A$ và $P$ của đường tròn $(I)$ cắt nhau tại $N$. Chứng minh ba đường thẳng $MN$, $EF$, $AH$ đồng quy.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-02-1.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 4 câu a, b: Đường tròn (O), (I) và tứ giác DMEF">
</figure>

a) Ta có $AD \perp BC \Rightarrow \widehat{BDH} = 90^\circ$; $CF \perp AB \Rightarrow \widehat{BFH} = 90^\circ$.

Do đó $\widehat{BDH} + \widehat{BFH} = 90^\circ + 90^\circ = 180^\circ \Rightarrow$ tứ giác $BDHF$ nội tiếp $\Rightarrow \widehat{DFH} = \widehat{DBH}$ (cùng chắn cung $DH$) (1).

Chứng minh tương tự, tứ giác $AEHF$ nội tiếp $\Rightarrow \widehat{EFH} = \widehat{EAH}$ (2).

Tứ giác $ABDE$ nội tiếp $\Rightarrow \widehat{EAH} = \widehat{DBH}$ (3).

Từ (1), (2), (3) suy ra $\widehat{DFH} = \widehat{EFH} \Rightarrow FH$ là phân giác góc $\widehat{EFD} \Rightarrow \widehat{DFE} = 2\widehat{DFH} = 2\widehat{DBH} = 2\widehat{MBE}$.

Chứng minh tương tự ta có $H$ là giao điểm ba đường phân giác trong của tam giác $DEF$.

Tam giác $BEC$ vuông tại $E$ có $EM$ là đường trung tuyến ứng với cạnh huyền $BC$ nên $EM = MB = MC \Rightarrow \triangle MBE$ cân tại $M \Rightarrow \widehat{MBE} = \widehat{MEB}$.

$\triangle MBE$ cho ta $\widehat{MBE} + \widehat{MEB} + \widehat{BME} = 180^\circ \Rightarrow 2\widehat{MBE} + \widehat{BME} = 180^\circ$ hay $\widehat{DFE} + \widehat{BME} = 180^\circ$. Vậy tứ giác $DMEF$ nội tiếp.

*Lưu ý:* Đường tròn $(DMEF)$ là đường tròn Euler của $\triangle ABC$.

b) Ta có $\widehat{APK} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn $(O)$) $\Rightarrow KP \perp AP$ (4).

$\widehat{APH} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn $(I)$) $\Rightarrow HP \perp AP$ (5).

Từ (4), (5) $\Rightarrow KP$ và $HP$ trùng nhau, do đó $P$, $H$, $K$ thẳng hàng (6).

Mặt khác, $\widehat{ABK} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn $(O)$) $\Rightarrow KB \perp AB$, vì $CH \perp AB$ nên $BK \parallel CH$. Chứng minh tương tự ta có $CK \parallel BH$.

Vậy tứ giác $BHCK$ là hình bình hành, nên hai đường chéo $BC$ và $HK$ cắt nhau tại trung điểm của mỗi đường. Vì $M$ là trung điểm của $BC$ nên $M$ là trung điểm $HK$. Vậy từ (6) suy ra các điểm $P$, $H$, $M$, $K$ thẳng hàng.

c)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-02-2.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 4 câu c: Tiếp tuyến tại A và P cắt nhau tại N">
</figure>

Gọi $Q$ là giao điểm của $AH$ và $EF$. Ta chứng minh $M$, $Q$, $N$ thẳng hàng.

Ta có $NA = NP$ (tính chất hai tiếp tuyến cắt nhau của $(I)$), $OA = OP$ (bán kính của $(O)$), do đó $ON$ là đường trung trực của $AP \Rightarrow ON \perp AP$. Mặt khác, $OI$ là đường nối tâm của hai đường tròn $(O)$ và $(I)$ với dây chung là $AP$ nên $OI \perp AP$. Do đó $O$, $I$, $N$ thẳng hàng.

Tương tự như trên, ta chứng minh được $EH$ là phân giác góc $\widehat{FED}$. Vì $EA \perp EH$ nên $EA$ là phân giác ngoài tại $E$ của góc $\widehat{FED}$. Theo tính chất đường phân giác trong và ngoài của tam giác $QED$ ta có:
$$\frac{HQ}{HD} = \frac{AQ}{AD} \left(= \frac{EQ}{ED}\right) \Rightarrow \frac{IH - IQ}{ID - IH} = \frac{IQ + IA}{IA + ID} \Rightarrow (IH - IQ)(IA + ID) = (ID - IH)(IQ + IA) \quad (7).$$
Vì $I$ là trung điểm của $AH$ nên $IA = IH$, do đó:
$$\begin{aligned}
(7) &\Leftrightarrow (IA - IQ)(IA + ID) = (ID - IA)(IQ + IA) \\
&\Leftrightarrow IA^2 + IA \cdot ID - IA \cdot IQ - ID \cdot IQ = ID \cdot IQ + IA \cdot ID - IA \cdot IQ - IA^2 \\
&\Leftrightarrow 2IA^2 - 2ID \cdot IQ = 0 \Leftrightarrow IA^2 = ID \cdot IQ \\
&\Leftrightarrow IA \cdot IH = ID \cdot IQ \Leftrightarrow \frac{IA}{ID} = \frac{IQ}{IH} \\
&\Rightarrow \frac{IA}{ID - IA} = \frac{IQ}{IH - IQ} \Leftrightarrow \frac{IA}{HD} = \frac{IQ}{HQ} \quad (8).
\end{aligned}$$
Mặt khác, $OM$ là đường trung bình của $\triangle AHK$ nên $OM \parallel AH$ và $OM = \dfrac{AH}{2} = AI = IH \Rightarrow$ tứ giác $OIHM$ là hình bình hành $\Rightarrow OI \parallel HM \Rightarrow \widehat{AIN} = \widehat{DHM}$ (so le ngoài).

Ta lại có $NA$ là tiếp tuyến của $(I)$ tại $A$ và $AD$ là đường cao của $\triangle ABC$ nên $\widehat{NAI} = \widehat{MDH} = 90^\circ$. Do đó $\triangle NAI \sim \triangle MDH$ (g.g) $\Rightarrow \dfrac{IA}{HD} = \dfrac{NI}{MH}$ (9).

Từ (8), (9) suy ra $\dfrac{IQ}{HQ} = \dfrac{NI}{MH}$ (10).

Vì $NI \parallel HM$ nên $\widehat{NIQ} = \widehat{MHQ}$ (so le trong) (11).

Từ (10), (11) suy ra $\triangle NIQ \sim \triangle MHQ$ (c.g.c) $\Rightarrow \widehat{IQN} = \widehat{HQM}$.

Ta lại có $\widehat{HQM} + \widehat{AQM} = 180^\circ$ (kề bù) nên $\widehat{IQN} + \widehat{AQM} = 180^\circ \Rightarrow M$, $Q$, $N$ thẳng hàng. Vậy ba đường thẳng $MN$, $EF$, $AH$ đồng quy.

**Bài 5.** *Cho 2 số $x$, $y$ thỏa mãn:*
$$\begin{cases} x + y \le 2 \\ x^2 + y^2 + xy = 3 & (1). \end{cases}$$
*Tìm giá trị lớn nhất, giá trị nhỏ nhất của biểu thức $T = x^2 + y^2 - xy$.*

**Lời giải.**

- Biến đổi:
$$(1) \Leftrightarrow x^2 + y^2 + xy = 3 \Leftrightarrow x^2 + y^2 - xy + 2xy = 3 \Rightarrow T + 2xy = 3 \Leftrightarrow T = 3 - 2xy.$$
Từ $x^2 + y^2 + xy = 3 \Leftrightarrow (x + y)^2 - xy = 3 \Leftrightarrow -xy = 3 - (x + y)^2 \le 3$, suy ra:
$$3 - 2xy \le 3 + 2 \cdot 3 = 9 \Leftrightarrow T \le 9.$$
Dấu "=" xảy ra khi $x + y = 0 \Leftrightarrow y = -x$. Thay vào $(1)$ ta có $x^2 + x^2 - x^2 = 3 \Leftrightarrow x^2 = 3 \Leftrightarrow x = \pm \sqrt{3} \Rightarrow y = \mp \sqrt{3}$. Do đó $\max T = 9$ khi $(x; y) \in \{(\sqrt{3}; -\sqrt{3}), (-\sqrt{3}; \sqrt{3})\}$.

- Biến đổi:
$$(1) \Leftrightarrow x^2 + y^2 + xy = 3 \Leftrightarrow (x - y)^2 + 3xy = 3 \Leftrightarrow xy = \frac{3 - (x - y)^2}{3} = 1 - \frac{(x - y)^2}{3} \le 1.$$
Suy ra $3 - 2xy \ge 3 - 2 \cdot 1 = 1 \Leftrightarrow T \ge 1$. Dấu "=" xảy ra khi $(x - y)^2 = 0 \Leftrightarrow x = y$. Thay vào $(1)$ ta được $x^2 + x^2 + x^2 = 3 \Leftrightarrow x^2 = 1 \Leftrightarrow x = \pm 1 \Rightarrow y = \pm 1$, thỏa mãn điều kiện $x + y \le 2$.

Do đó $\min T = 1$ khi $(x; y) \in \{(1; 1), (-1; -1)\}$.
