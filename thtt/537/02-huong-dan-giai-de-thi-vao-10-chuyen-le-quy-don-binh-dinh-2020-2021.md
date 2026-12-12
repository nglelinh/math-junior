---
layout: thtt_article
title: "Hướng dẫn giải đề thi vào lớp 10 THPT chuyên Lê Quý Đôn, tỉnh Bình Định, năm học 2020–2021"
slug: "02-huong-dan-giai-de-thi-vao-10-chuyen-le-quy-don-binh-dinh-2020-2021"
section: "Dành cho Trung học cơ sở"
author: "Bùi Văn Chi giới thiệu (21/2 Lê Hồng Phong, TP. Quy Nhơn, Bình Định)"
issue: 537
month: 3
year: 2022
magazine_pages: "8–11"
pages: "8–11"
lang: vi
permalink: /thtt/537/02-huong-dan-giai-de-thi-vao-10-chuyen-le-quy-don-binh-dinh-2020-2021/
---

**Bài 1.**

1) *Tìm tất cả các giá trị nguyên của $x$ để biểu thức $P = \dfrac{3x + 4\sqrt{x} - 7}{x + 2\sqrt{x} - 3} - \dfrac{\sqrt{x} + 1}{\sqrt{x} + 3} - \dfrac{\sqrt{x} - 3}{\sqrt{x} - 1}$ nhận giá trị nguyên.*

2) *Cho phương trình: $2x^2 - 3x + 2m = 0 \ (1)$. Tìm $m$ để phương trình trên có hai nghiệm phân biệt $x_1, x_2$ khác $0$ thỏa mãn $\left|\dfrac{1}{x_1} - \dfrac{1}{x_2}\right| = 1$.*

**Lời giải.**

1) ĐK: $x \ge 0,\ x \ne 1$.
$$P = \frac{(\sqrt{x} - 1)(3\sqrt{x} + 7)}{(\sqrt{x} - 1)(\sqrt{x} + 3)} - \frac{\sqrt{x} + 1}{\sqrt{x} + 3} - \frac{\sqrt{x} - 3}{\sqrt{x} - 1} = \frac{3\sqrt{x} + 7}{\sqrt{x} + 3} - \frac{\sqrt{x} + 1}{\sqrt{x} + 3} - \frac{\sqrt{x} - 3}{\sqrt{x} - 1}$$
$$= \frac{3\sqrt{x} + 7 - \sqrt{x} - 1}{\sqrt{x} + 3} - \frac{\sqrt{x} - 3}{\sqrt{x} - 1} = \frac{2(\sqrt{x} + 3)}{\sqrt{x} + 3} - \frac{\sqrt{x} - 3}{\sqrt{x} - 1} = 2 - \frac{\sqrt{x} - 3}{\sqrt{x} - 1}$$
$$= \frac{2\sqrt{x} - 2 - \sqrt{x} + 3}{\sqrt{x} - 1} = \frac{\sqrt{x} + 1}{\sqrt{x} - 1} = \frac{\sqrt{x} - 1 + 2}{\sqrt{x} - 1} = 1 + \frac{2}{\sqrt{x} - 1}.$$
Để $P \in \mathbb{Z}$ với $x \in \mathbb{N},\ x \ne 1$ thì $\sqrt{x} - 1 \in \text{Ư}(2) \Rightarrow \sqrt{x} - 1 \in \{-1; 1; 2\} \Rightarrow \sqrt{x} \in \{0; 2; 3\} \Rightarrow x \in \{0; 4; 9\}$.

Vậy $x \in \{0; 4; 9\}$ thì $P$ có giá trị nguyên.

2) Điều kiện để phương trình $(1)$ có hai nghiệm phân biệt $x_1, x_2$ khác $0$ là $\Delta > 0$ và $m \ne 0$:
$$\Delta = 9 - 16m > 0 \Leftrightarrow m < \frac{9}{16} \quad (m \ne 0).$$
Ta có:
$$\left|\frac{1}{x_1} - \frac{1}{x_2}\right| = 1 \Leftrightarrow \left|\frac{1}{x_1} - \frac{1}{x_2}\right|^2 = 1 \Leftrightarrow \frac{1}{x_1^2} + \frac{1}{x_2^2} - \frac{2}{x_1 x_2} = 1$$
$$\Leftrightarrow \frac{x_1^2 + x_2^2 - 2x_1 x_2}{(x_1 x_2)^2} = 1 \Leftrightarrow \frac{(x_1 + x_2)^2 - 4x_1 x_2}{(x_1 x_2)^2} = 1 \Leftrightarrow (x_1 + x_2)^2 - (x_1 x_2)^2 - 4x_1 x_2 = 0 \quad (2).$$
Theo hệ thức Viète ta có: $x_1 + x_2 = \dfrac{3}{2};\ x_1 x_2 = \dfrac{2m}{2} = m \ (3)$.

Thay $(3)$ vào $(2)$: $\left(\dfrac{3}{2}\right)^2 - m^2 - 4m = 0 \Leftrightarrow 4m^2 + 16m - 9 = 0$.

$\Delta' = 64 + 36 = 100$, do đó:
$$m_1 = \frac{-8 + 10}{4} = \frac{1}{2} \quad (\text{thỏa mãn ĐK}), \qquad m_2 = \frac{-8 - 10}{4} = \frac{-9}{2} \quad (\text{thỏa mãn ĐK}).$$
Vậy $m = \dfrac{1}{2};\ m = \dfrac{-9}{2}$.

---

**Bài 2.**

1) *Giải phương trình: $\dfrac{x^4 - x^2 + 1}{x^3 + 3x^2 - x} = \dfrac{1}{2} \ (1)$.*

2) *Giải hệ phương trình:*
$$\begin{cases} \sqrt{x + y} - \sqrt{3x + 2y} = -1 \\ \sqrt{x + y} = y - x. \end{cases}$$

**Lời giải.**

1) ĐK: $x^3 + 3x^2 - x \ne 0 \Leftrightarrow x(x^2 + 3x - 1) \ne 0 \Leftrightarrow x \ne 0;\ x \ne \dfrac{-3 \pm \sqrt{13}}{2}$.

Biến đổi: $(1) \Leftrightarrow 2(x^4 - x^2 + 1) = x^3 + 3x^2 - x \Leftrightarrow 2x^4 - x^3 - 5x^2 + x + 2 = 0 \ (2)$.

Vì $x = 0$ không phải là nghiệm của phương trình $(2)$ nên chia hai vế phương trình $(2)$ cho $x^2$ ta được:
$$(2) \Leftrightarrow 2\left(x^2 + \frac{1}{x^2}\right) - \left(x - \frac{1}{x}\right) - 5 = 0 \Leftrightarrow 2\left[\left(x - \frac{1}{x}\right)^2 + 2\right] - \left(x - \frac{1}{x}\right) - 5 = 0 \quad (3).$$
Đặt $t = x - \dfrac{1}{x}$, phương trình $(3)$ trở thành:
$$2(t^2 + 2) - t - 5 = 0 \Leftrightarrow 2t^2 - t - 1 = 0 \Leftrightarrow t_1 = 1;\ t_2 = \frac{-1}{2}.$$
- Với $t = 1$ thì $x - \dfrac{1}{x} = 1 \Leftrightarrow x^2 - x - 1 = 0 \Leftrightarrow x_{1,2} = \dfrac{1 \pm \sqrt{5}}{2}$ (thỏa mãn ĐK).
- Với $t = \dfrac{-1}{2}$ thì $x - \dfrac{1}{x} = \dfrac{-1}{2} \Leftrightarrow 2x^2 + x - 2 = 0 \Leftrightarrow x_{3,4} = \dfrac{-1 \pm \sqrt{17}}{4}$ (thỏa mãn ĐK).

Vậy phương trình $(1)$ có tập nghiệm: $S = \left\{\dfrac{1 \pm \sqrt{5}}{2}; \dfrac{-1 \pm \sqrt{17}}{4}\right\}$.

2) ĐK: $x + y \ge 0,\ y \ge x,\ 3x + 2y \ge 0$.

Đặt $a = x + y;\ b = 3x + 2y$ ($a \ge 0, b \ge 0$) $\Rightarrow x = b - 2a,\ y = 3a - b$.

Khi đó hệ phương trình trở thành:
$$\begin{cases} \sqrt{a} - \sqrt{b} = -1 \\ \sqrt{a} = (3a - b) - (b - 2a) \end{cases} \Leftrightarrow \begin{cases} \sqrt{a} - \sqrt{b} = -1 \\ \sqrt{a} = 5a - 2b \end{cases} \Leftrightarrow \begin{cases} \sqrt{b} = \sqrt{a} + 1 \\ b = \dfrac{5a - \sqrt{a}}{2} \end{cases}$$
$$\Rightarrow (\sqrt{a} + 1)^2 = \frac{5a - \sqrt{a}}{2} \Leftrightarrow 2a + 4\sqrt{a} + 2 = 5a - \sqrt{a} \Leftrightarrow 3a - 5\sqrt{a} - 2 = 0 \quad (1).$$
Đặt $t = \sqrt{a}$ ($t \ge 0$), khi đó $(1) \Leftrightarrow 3t^2 - 5t - 2 = 0$, có $\Delta = 49 \Rightarrow t_1 = 2$ (chọn); $t_2 = \dfrac{-1}{3}$ (loại).

- Với $t = 2$ thì $\sqrt{a} = 2 \Leftrightarrow a = 4 \Rightarrow b = \dfrac{5 \cdot 4 - \sqrt{4}}{2} = 9$.

Khi đó: $x = b - 2a = 9 - 2 \cdot 4 = 1;\ y = 3a - b = 3 \cdot 4 - 9 = 3$.

Vậy hệ phương trình có nghiệm: $(x, y) = (1; 3)$.

---

**Bài 3.** *Tìm tất cả các số nguyên tố $p$ và $q$ sao cho $p^2 + 3pq + q^2$ là một số chính phương.*

**Lời giải.** Đặt $p^2 + 3pq + q^2 = a^2$ ($a \in \mathbb{N}$), ta có:
$$(p + q)^2 + pq = a^2 \Leftrightarrow a^2 - (p + q)^2 = pq \Leftrightarrow (a - p - q)(a + p + q) = pq \quad (1).$$
Vì $p, q$ là các số nguyên tố và hai thừa số ở vế trái của $(1)$ là hai số nguyên dương phân biệt nên suy ra các trường hợp:
- $\begin{cases} a - p - q = q \\ a + p + q = p \end{cases} \Rightarrow 2p + 2q = p - q \Leftrightarrow p = -3q < 0$: loại.
- $\begin{cases} a - p - q = p \\ a + p + q = q \end{cases} \Rightarrow 2p + 2q = q - p \Leftrightarrow q = -3p < 0$: loại.
- $\begin{cases} a - p - q = 1 \\ a + p + q = pq \end{cases} \Rightarrow 2p + 2q = pq - 1 \Leftrightarrow pq - 2p - 2q = 1 \Leftrightarrow p(q - 2) - 2(q - 2) = 5 \Leftrightarrow (q - 2)(p - 2) = 5$
$$\Leftrightarrow \left[\begin{aligned} &\begin{cases} q - 2 = 1 \\ p - 2 = 5 \end{cases} \\ &\begin{cases} q - 2 = 5 \\ p - 2 = 1 \end{cases} \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &\begin{cases} q = 3 \\ p = 7 \end{cases} \\ &\begin{cases} q = 7 \\ p = 3. \end{cases} \end{aligned}\right.$$
Vậy $p = 3; q = 7$ hoặc $p = 7; q = 3$. Khi đó $p^2 + 3pq + q^2 = 3^2 + 3 \cdot 3 \cdot 7 + 7^2 = 121 = 11^2$ (thỏa mãn ĐK).

---

**Bài 4.**

1) *Cho tam giác $ABC$ cân tại $A$ (với $\widehat{BAC} < 60^\circ$) nội tiếp đường tròn $(O)$. Gọi $M$ là điểm bất kỳ trên cung nhỏ $\overset{\frown}{BC}$. Chứng minh rằng $MA > MB + MC$.*

2) *Cho tam giác $ABC$ nhọn ($AB < AC$) nội tiếp trong đường tròn tâm $O$. Gọi $D$ là trung điểm cạnh $BC$ và $E, F$ tương ứng là hình chiếu vuông góc của $D$ lên $AC$ và $AB$. Đường thẳng $EF$ cắt các đường thẳng $AO$ và $BC$ theo thứ tự tại $M$ và $N$.*
- a) *Chứng minh tứ giác $AMDN$ nội tiếp.*
- b) *Gọi $K$ là giao điểm của $AB$ và $ED$, $L$ là giao điểm của $AC$ và $FD$, $H$ là trung điểm của $KL$ và $I$ là tâm đường tròn ngoại tiếp tam giác $AEF$. Chứng minh $HI \perp EF$.*

**Lời giải.**

1) Trên nửa mặt phẳng bờ là $AB$ có điểm $C$, vẽ tia $Ax$ sao cho $\widehat{MAx} = \widehat{BAC}$ và trên tia $Ax$ lấy điểm $N$ sao cho $AN = AM$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-02-1.svg' | relative_url }}" alt="Hình vẽ Bài 4.1 đề chuyên Lê Quý Đôn Bình Định 2020-2021">
</figure>

Ta có: $\triangle ACN = \triangle ABM$ (c.g.c) $\Rightarrow CN = MB;\ \widehat{ACN} = \widehat{ABM}$. Mặt khác tứ giác $ABMC$ nội tiếp nên $\widehat{ABM} + \widehat{ACM} = 180^\circ$, do đó:
$$\widehat{ACN} + \widehat{ACM} = 180^\circ \Leftrightarrow M, C, N \text{ thẳng hàng},$$
suy ra: $MN = MC + CN \Leftrightarrow MN = MC + MB$.

Xét $\triangle AMN$ cân tại $A$ có $\widehat{MAN} = \widehat{BAC} < 60^\circ$ nên $\widehat{AMN} = \widehat{ANM} > 60^\circ \Rightarrow \widehat{ANM} > \widehat{MAN} \Leftrightarrow MA > MN \Leftrightarrow MA > MB + MC$.

Vậy $MA > MB + MC$.

2) a) Vẽ đường kính $AJ$ của $(O)$, ta có $\widehat{ACJ} = 90^\circ$. Mặt khác, $\widehat{AJC} = \widehat{ABD} \left(= \dfrac{1}{2}\text{sđ}\overset{\frown}{AC}\right)$ nên $\triangle ACJ \sim \triangle DFB$ (g.g) $\Rightarrow \widehat{CAJ} = \widehat{BDF} \ (1)$.

Ta lại có:
$$\widehat{AMF} = \widehat{CAJ} + \widehat{AEF} \quad (2),$$
$$\widehat{ADB} = \widehat{ADF} + \widehat{BDF} \quad (3).$$

Vì $\widehat{AED} + \widehat{AFD} = 90^\circ + 90^\circ = 180^\circ$ nên tứ giác $AEDF$ nội tiếp, do đó $\widehat{AEF} = \widehat{ADF} \ (4)$.

Từ $(1), (2), (3), (4)$ suy ra $\widehat{AMF} = \widehat{ADB} \Leftrightarrow$ tứ giác $AMDN$ nội tiếp.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-02-2.svg' | relative_url }}" alt="Hình vẽ Bài 4.2 đề chuyên Lê Quý Đôn Bình Định 2020-2021">
</figure>

b) Ta có: $IE = IF \ (1)$. Tứ giác $EFKL$ có $\widehat{KEL} = \widehat{KFL} = 90^\circ$ nên nội tiếp đường tròn tâm $H$ đường kính $KL \Rightarrow HE = HF \ (2)$.

Từ $(1), (2)$ suy ra $IH$ là đường trung trực của $EF$, do đó $HI \perp EF$.

---

**Bài 5.** *Cho $x, y$ là hai số thực dương. Tìm giá trị nhỏ nhất của biểu thức*
$$A = \frac{(x + y)^2}{x^2 + y^2} + \frac{(x + y)^2}{xy}.$$

**Lời giải.** Biến đổi:
$$A = \frac{x^2 + y^2 + 2xy}{x^2 + y^2} + \frac{x^2 + y^2 + 2xy}{xy} = 1 + \frac{2xy}{x^2 + y^2} + 2 + \frac{x^2 + y^2}{xy}$$
$$= 3 + \frac{2xy}{x^2 + y^2} + \frac{1}{2} \cdot \frac{x^2 + y^2}{xy} + \frac{1}{2} \cdot \frac{x^2 + y^2}{xy}.$$
Áp dụng BĐT Cauchy cho hai số dương, ta có:
$$A \ge 3 + 2\sqrt{\frac{2xy}{x^2 + y^2} \cdot \frac{1}{2} \cdot \frac{x^2 + y^2}{xy}} + \frac{x^2 + y^2}{2xy} \ge 3 + 2 + 1 = 6.$$
Dấu "$=$" xảy ra khi $x = y$.

Vậy $A$ đạt giá trị nhỏ nhất là $6$ khi $x = y$.
