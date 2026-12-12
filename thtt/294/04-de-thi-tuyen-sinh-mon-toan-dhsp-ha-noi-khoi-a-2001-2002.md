---
layout: thtt_article
title: "Đề thi tuyển sinh môn Toán ĐHSP Hà Nội – khối A – năm học 2001–2002"
slug: "04-de-thi-tuyen-sinh-mon-toan-dhsp-ha-noi-khoi-a-2001-2002"
section: "Các kì thi toán"
author: "Hướng dẫn giải: Doãn Minh Cường"
issue: 294
month: "12"
year: 2001
magazine_pages: "4–5, 7"
pages: "4–5, 7"
lang: vi
permalink: /thtt/294/04-de-thi-tuyen-sinh-mon-toan-dhsp-ha-noi-khoi-a-2001-2002/
---

## Đề thi

**Câu I.** Cho hàm số $y = \dfrac{x^2 + 2mx + 2}{x + 1}$ ($m$ là tham số).
1. Khảo sát sự biến thiên và vẽ đồ thị của hàm số với $m = 1$.
2. Tìm giá trị của $m$ để đồ thị hàm số có điểm cực đại, điểm cực tiểu và khoảng cách từ hai điểm đó đến đường thẳng $x + y + 2 = 0$ bằng nhau.

**Câu II.**
1. Tìm tất cả các giá trị của tham số $a$ để hệ sau có nghiệm $(x, y)$ thỏa mãn điều kiện $x \ge 4$:
$$\begin{cases} \sqrt{x} + \sqrt{y} = 3 \\ \sqrt{x + 5} + \sqrt{y + 3} \le a. \end{cases}$$
2. Giải phương trình $3^x + 5^x = 6x + 2$.

**Câu III.**
1. Tìm giá trị lớn nhất và giá trị nhỏ nhất của hàm số:
$$y = \frac{3\cos^4 x + 4\sin^2 x}{3\sin^4 x + 2\cos^2 x}.$$
2. Cho tam giác $ABC$ có các góc $A, B, C$ thỏa mãn hệ thức:
$$\frac{1}{\sin^2 2A} + \frac{1}{\sin^2 2B} + \frac{1}{\sin^2 2C} = \frac{1}{2\cos A \cos B \cos C}.$$
Chứng minh rằng tam giác $ABC$ là tam giác đều.

**Câu IV.** Cho hai hình chữ nhật $ABCD$ ($AC$ là đường chéo) và $ABEF$ ($AE$ là đường chéo) không cùng nằm trong một mặt phẳng và thỏa mãn các điều kiện: $AB = a;\; AD = AF = a\sqrt{2}$; đường thẳng $AC$ vuông góc với đường thẳng $BF$. Gọi $HK$ là đường vuông góc chung của $AC$ và $BF$ ($H$ thuộc $AC$, $K$ thuộc $BF$).
1. Gọi $I$ là giao điểm của đường thẳng $DF$ với mặt phẳng chứa $AC$ và song song với $BF$. Tính tỉ số $\dfrac{DI}{DF}$.
2. Tính độ dài đoạn $HK$.
3. Tính bán kính mặt cầu nội tiếp tứ diện $ABHK$.

**Câu V.** Trong khai triển của $\left(\dfrac{1}{3} + \dfrac{2}{3}x\right)^{10}$ thành đa thức $a_0 + a_1 x + \dots + a_9 x^9 + a_{10} x^{10}$ ($a_k \in \mathbb{R}$), hãy tìm hệ số $a_k$ lớn nhất ($0 \le k \le 10$).

## Hướng dẫn giải

**Câu I.**
1) Bạn đọc tự giải.
2) Hàm số có cực đại, cực tiểu $\iff y' = \dfrac{x^2 + 2x + 2m - 2}{(x + 1)^2}$ có $2$ nghiệm phân biệt và đổi dấu qua mỗi nghiệm $\iff m < 3/2$ $(*)$.

Các điểm cực đại, cực tiểu $A_1(x_1, y_1)$ và $A_2(x_2, y_2)$ có $x_1, x_2$ là $2$ nghiệm của $x^2 + 2x + 2m - 2 = 0$ và có $y_1 = 2x_1 + 2m,\; y_2 = 2x_2 + 2m$. Khoảng cách từ $A_1$ và $A_2$ tới đường thẳng $x + y + 2 = 0$ sẽ bằng nhau $\iff |x_1 + y_1 + 2| = |x_2 + y_2 + 2| \iff |3x_1 + 2m + 2| = |3x_2 + 2m + 2| \iff 3(x_1 + x_2) = -(4m + 4) \iff 3 \cdot (-2) = -(4m + 4) \iff m = \dfrac{1}{2}$ (thỏa mãn $(*)$).

**Câu II.**
1) Đặt $\sqrt{x} = t$ thì điều kiện $x \ge 4 \iff t \ge 2$ và phương trình thứ nhất trở thành:
$$t + \sqrt{y} = 3 \iff \begin{cases} y = t^2 - 6t + 9 \\ 2 \le t \le 3. \end{cases}$$
Bất phương trình thứ hai trở thành $\sqrt{t^2 + 5} + \sqrt{t^2 - 6t + 12} \le a$ $(1)$.
Hệ đã cho sẽ có nghiệm thỏa mãn điều kiện $x \ge 4$ khi và chỉ khi $(1)$ có nghiệm $t \in [2; 3] \iff \min_{2 \le t \le 3} f(t) \le a$, trong đó $f(t) = \sqrt{t^2 + 5} + \sqrt{t^2 - 6t + 12}$.
Ta có $f'(t) = \dfrac{t}{\sqrt{t^2 + 5}} + \dfrac{t - 3}{\sqrt{t^2 - 6t + 12}}$; $f'(t) = 0$ với $t_1 = \dfrac{15 - \sqrt{135}}{2}$ và $t_2 = \dfrac{15 + \sqrt{135}}{2}$.
Chú ý rằng $t_1 < 2 < 3 < t_2$ và $f'(t) > 0$ với mọi $t \in (t_1, t_2)$ nên $f(t)$ đồng biến trong $[2, 3]$. Từ đó $\min_{2 \le t \le 3} f(t) = f(2) = 5$ với $x = 4, y = 1$.
*Đáp số:* $a \ge 5$.

2) $3^x + 5^x = 6x + 2 \iff 3^x + 5^x - 6x - 2 = 0$.
Xét $f(x) = 3^x + 5^x - 6x - 2$. Ta có $f'(x) = 3^x \ln 3 + 5^x \ln 5 - 6$ là hàm số liên tục, đồng biến trên toàn trục số, có $\lim_{x \to +\infty} f'(x) = +\infty$ và $\lim_{x \to -\infty} f'(x) = -6$, do đó phương trình $f'(x) = 0$ có nghiệm duy nhất $x_0$. Từ đó $f(x)$ nghịch biến trong khoảng $(-\infty; x_0)$ và đồng biến trong khoảng $(x_0; +\infty)$ suy ra phương trình $f(x) = 0$ có không quá $2$ nghiệm. Mặt khác, dễ thấy $f(0) = 0$ và $f(1) = 0$ nên $x = 0$ và $x = 1$ là tất cả các nghiệm của phương trình đã cho.
*Đáp số:* $x = 0, x = 1$.

**Câu III.**
1) Đặt $t = \sin^2 x,\; 0 \le t \le 1$ thì:
$$y = \frac{3t^2 - 2t + 3}{3t^2 - 2t + 2} = 1 + \frac{1}{3t^2 - 2t + 2}, \qquad y'(t) = \frac{-(6t - 2)}{(3t^2 - 2t + 2)^2}.$$
Lập bảng biến thiên trên $[0, 1]$: $y(0) = 3/2$, đạt cực đại tại $t = 1/3$ với $y(1/3) = 8/5$, và $y(1) = 4/3$.
Vậy $\max y = \dfrac{8}{5}$ và $\min y = \dfrac{4}{3}$.

2) Từ giả thiết suy ra tam giác $ABC$ nhọn. Áp dụng $x^2 + y^2 + z^2 \ge xy + yz + zx$ được:
$$\begin{aligned}
\frac{1}{\sin^2 2A} + \frac{1}{\sin^2 2B} + \frac{1}{\sin^2 2C} &\ge \frac{1}{\sin 2A \sin 2B} + \frac{1}{\sin 2B \sin 2C} + \frac{1}{\sin 2C \sin 2A} \\
&= \frac{\sin 2A + \sin 2B + \sin 2C}{\sin 2A \sin 2B \sin 2C} = \frac{4\sin A \sin B \sin C}{\sin 2A \sin 2B \sin 2C} = \frac{1}{2\cos A \cos B \cos C}.
\end{aligned}$$
Từ giả thiết suy ra trong biến đổi trên phải luôn xảy ra dấu đẳng thức, tức là $\sin^2 2A = \sin^2 2B = \sin^2 2C \implies \sin 2A = \sin 2B = \sin 2C$ (do $\triangle ABC$ nhọn $\implies 2A, 2B, 2C \in (0; \pi)$) $\implies A = B = C \implies \triangle ABC$ đều.

**Câu IV.** Chọn hệ tọa độ Đềcác vuông góc trong không gian sao cho $A(0; 0; 0)$, $D(0; a\sqrt{2}; 0)$, $B(0; 0; a)$, $F(x; y; 0)$ với $x > 0$ và $x^2 + y^2 = AF^2 = 2a^2$. Có $\overrightarrow{AC} = (0; a\sqrt{2}; a)$, $\overrightarrow{BF} = (x; y; -a)$ nên $\overrightarrow{AC} \cdot \overrightarrow{BF} = 0 \iff y = \dfrac{a\sqrt{2}}{2}$, từ đó $x = \dfrac{a\sqrt{6}}{2}$. Vậy $F\left(\dfrac{a\sqrt{6}}{2}; \dfrac{a\sqrt{2}}{2}; 0\right)$.

1) $I$ là điểm thuộc đường thẳng $DF$ sao cho mặt phẳng $(ACI)$ song song với $BF$, tức vectơ vuông góc với $\overrightarrow{AC}$ và $\overrightarrow{CI}$ phải vuông góc với $\overrightarrow{BF}$. Đặt $\overrightarrow{DI} = t\overrightarrow{DF}$ thì $\overrightarrow{CI} = \dfrac{a\sqrt{2}}{2}\left(\sqrt{3}t;\; -t;\; -\sqrt{2}\right)$, $\overrightarrow{AC} = a(0; \sqrt{2}; 1)$ nên một vectơ khác $\vec{0}$ vuông góc với hai vectơ đó là $(-2 + t;\; \sqrt{3}t;\; -\sqrt{6}t)$. Vectơ này vuông góc với $\overrightarrow{BF} = \dfrac{a\sqrt{2}}{2}(\sqrt{3}; 1; -\sqrt{2}) \iff t = \dfrac{1}{2}$. Vậy $\overrightarrow{DI} = \dfrac{1}{2}\overrightarrow{DF} \implies \dfrac{DI}{DF} = \dfrac{1}{2}$.

2) Đặt $\overrightarrow{AH} = u\overrightarrow{AC},\; \overrightarrow{BK} = v\overrightarrow{BF}$ thì $\overrightarrow{HK} = \overrightarrow{AB} + \overrightarrow{BK} - \overrightarrow{AH}$ song song với vectơ $\left(\dfrac{v\sqrt{6}}{2};\; \dfrac{v\sqrt{2}}{2} - u\sqrt{2};\; -u + 1 - v\right)$. Đường thẳng $HK$ là đường vuông góc chung của $AC, BF$ khi và chỉ khi:
$$\begin{cases} \overrightarrow{HK} \cdot \overrightarrow{AC} = 0 \\ \overrightarrow{HK} \cdot \overrightarrow{BF} = 0 \end{cases} \iff \begin{cases} u = 1/3 \\ v = 1/3 \end{cases} \iff \begin{cases} \overrightarrow{AH} = \dfrac{a}{3}(0; \sqrt{2}; 1) \\ \overrightarrow{AK} = \dfrac{a}{6}(\sqrt{6}; \sqrt{2}; 4) \end{cases} \iff \overrightarrow{HK} = \dfrac{a}{6}(\sqrt{6}; -\sqrt{2}; 2).$$
Vậy $\overrightarrow{HK}^2 = \dfrac{a^2}{3} \implies HK = \dfrac{a\sqrt{3}}{3}$.

3) Đã có $\overrightarrow{AB} = a(0; 0; 1);\; \overrightarrow{AH} = \dfrac{a}{3}(0; \sqrt{2}; 1);\; \overrightarrow{AK} = \dfrac{a}{6}(\sqrt{6}; \sqrt{2}; 4);\; \overrightarrow{HK} = \dfrac{a}{6}(\sqrt{6}; -\sqrt{2}; 2);\; \overrightarrow{BH} = \dfrac{a}{3}(0; \sqrt{2}; -2)$ nên:
$$V = \frac{1}{6}\left|\left[\overrightarrow{AB}, \overrightarrow{AH}\right] \cdot \overrightarrow{AK}\right| = \frac{a^3\sqrt{3}}{54} \quad \text{(bản in ghi } \frac{a^3\sqrt{3}}{3} \text{ là in sót mẫu 18)}.$$
Diện tích các mặt:
$$S(AHK) = \frac{1}{2}\left|\left[\overrightarrow{AH}, \overrightarrow{AK}\right]\right| = \frac{a^2}{6} = \frac{1}{2}\left|\left[\overrightarrow{HK}, \overrightarrow{BH}\right]\right| = S(BHK),$$
$$S(ABH) = \frac{1}{2}\left|\left[\overrightarrow{AB}, \overrightarrow{AH}\right]\right| = \frac{a^2\sqrt{2}}{6} = \frac{1}{2}\left|\left[\overrightarrow{AB}, \overrightarrow{AK}\right]\right| = S(ABK),$$
từ đó $S_{tp} = \dfrac{a^2(1 + \sqrt{2})}{3}$ và $r = \dfrac{3V}{S_{tp}} = \dfrac{a\sqrt{3}}{6(1 + \sqrt{2})}$.

**Câu V.** $a_{k-1} \le a_k \iff C_{10}^{k-1} \cdot 2^{k-1} \le C_{10}^k \cdot 2^k \iff \dfrac{1}{(k-1)!(11-k)!} \le \dfrac{2}{k!(10-k)!} \iff k \le 2(11-k) \iff k \le \dfrac{22}{3}$.
Vậy $a_7$ là hệ số lớn nhất:
$$a_7 = \frac{1}{3^{10}} \cdot C_{10}^7 \cdot 2^7.$$

*Hướng dẫn giải: DOÃN MINH CƯỜNG*
