---
layout: thtt_article
title: "Đề thi tuyển sinh môn Toán 1996 trường Đại học Bách khoa Hà Nội"
slug: "06-de-thi-tuyen-sinh-mon-toan-1996-truong-dhbk-ha-noi"
section: "Các kì thi toán"
author: "Trần Xuân Hiển"
issue: 236
month: "02"
year: 1997
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/236/06-de-thi-tuyen-sinh-mon-toan-1996-truong-dhbk-ha-noi/
---

## I. Đề bài

**Câu I.** Cho hàm số $y = x + \dfrac{1}{x + 1}$.
a) Khảo sát sự biến thiên và vẽ đồ thị $(C)$ của hàm số.
b) Chứng minh rằng qua điểm $A(1, -1)$ bao giờ cũng kẻ được hai tiếp tuyến với đồ thị $(C)$ và hai tiếp tuyến ấy vuông góc với nhau.
c) Tìm số $k$ lớn nhất để bất phương trình sau được nghiệm đúng với mọi $x$:
$$k(|\sin x| + |\cos x| + 1) \le |\sin 2x| + |\sin x| + |\cos x| + 2.$$

**Câu II.**
a) Tìm nghiệm của phương trình:
$$\sin^4 x + \cos^4 x = \cos 2x \quad (1)$$
thỏa mãn bất phương trình:
$$1 + \log_{\frac{1}{2}}(2 + x - x^2) \ge 0 \quad (2).$$

b) Gọi $A, B, C$ là ba góc của $\triangle ABC$. Chứng minh rằng điều kiện cần và đủ để $\triangle ABC$ đều là ta có hệ thức:
$$\frac{\cos\dfrac{A}{2}}{1 + \cos A} + \frac{\cos\dfrac{B}{2}}{1 + \cos B} + \frac{\cos\dfrac{C}{2}}{1 + \cos C} = \sqrt{3}.$$

**Câu III.** Trong không gian với hệ tọa độ Đềcác trực chuẩn $Oxyz$ cho tứ diện $ABCD$ với $A(3, 2, 6)$, $B(3, -1, 0)$, $C(0, -7, 3)$, $D(-2, 1, -1)$.
a) Chứng minh rằng tứ diện $ABCD$ có các cặp cạnh đối vuông góc với nhau.
b) Tính góc giữa đường thẳng $(d)$ đi qua hai điểm $A, D$ và mặt phẳng $(\alpha)$ đi qua ba điểm $A, B, C$.
c) Thiết lập phương trình mặt cầu ngoại tiếp tứ diện $ABCD$.

**Câu IV.** Cho tích phân:
$$I(x) = \int_0^x (e^{2t} + e^{-2t})\,dt.$$
a) Tính giá trị của tích phân $I(x)$ khi $x = \ln 2$.
b) Giải và biện luận phương trình $I(x) = m$ ($m$ là tham số).

**Câu V.** Tìm giá trị lớn nhất của hàm số:
$$y = \cos^p x \sin^q x \quad \left(0 \le x \le \frac{\pi}{2};\ p, q \text{ là các số tự nhiên lớn hơn } 1\right).$$

## II. Đáp án

### Câu I

**a) Khảo sát và vẽ đồ thị $y = x + \dfrac{1}{x + 1}$:**

1. Tập xác định: $\forall x \ne -1$.
2. Tiệm cận:
   - $\lim\limits_{x \to -1} y = \infty \Rightarrow$ TCĐ: $x = -1$.
   - $\lim\limits_{x \to \infty} [y - x] = 0 \Rightarrow$ TCX: $y = x$.
3. Đạo hàm:
   $$y' = 1 - \frac{1}{(1 + x)^2} = 0 \Rightarrow \left[\begin{array}{l} x_1 = -2 \\ x_2 = 0 \end{array}\right.$$

Bảng biến thiên:

| $x$ | $-\infty$ | | $-2$ | | $-1$ | | $0$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $y'$ | | $+$ | $0$ | $-$ | $\Vert$ | $-$ | $0$ | $+$ | |
| $y$ | $-\infty$ | $\nearrow$ | $\text{CĐ } (-3)$ | $\searrow$ | $-\infty \;\Vert\; +\infty$ | $\searrow$ | $\text{CT } (1)$ | $\nearrow$ | $+\infty$ |

4. Đồ thị: bạn đọc tự vẽ.

**b) Tiếp tuyến qua $A(1, -1)$:**

Phương trình đường thẳng $(d)$ đi qua $A(1, -1)$ không song song với trục $Oy$ có dạng $y - (-1) = k(x - 1)$. $(d)$ tiếp xúc với $(C)$ khi và chỉ khi phương trình:
$$x + \frac{1}{x + 1} = kx - (k + 1)$$
có nghiệm kép $\Leftrightarrow t(x) = (k - 1)x^2 - 2x - (k + 2) = 0$ có nghiệm kép $x \ne -1$:
$$\Leftrightarrow \begin{cases} k \ne 1 \\ \Delta' = k^2 + k - 1 = 0 \\ t(-1) \ne 0 \end{cases}$$

Theo định lí Viét $\Rightarrow k_1 k_2 = -1$ ($k_1, k_2 \ne 1$). Vậy qua $A(1, -1)$ luôn kẻ được hai tiếp tuyến với đồ thị $(C)$ và hai tiếp tuyến ấy vuông góc với nhau.

**c) Tìm $k$ lớn nhất:**

Đặt $t = |\sin x| + |\cos x| \Rightarrow t^2 = 1 + |\sin 2x| \Rightarrow 1 \le t^2 \le 2 \Rightarrow 1 \le t \le \sqrt{2}$.

Vậy bất phương trình xuất phát tương đương với:
$$\begin{cases} k(t + 1) \le t^2 + t + 1 \\ 1 \le t \le \sqrt{2} \end{cases} \Leftrightarrow \begin{cases} \dfrac{t^2 + t + 1}{t + 1} \ge k \\ 1 \le t \le \sqrt{2} \end{cases} \Rightarrow k \le \frac{3}{2}.$$
Vậy $k_{\max} = \dfrac{3}{2}$.

### Câu II

**a)** Ta có:
$$(1) \Leftrightarrow 1 - \frac{1}{2}\sin^2 2x = \cos 2x \Leftrightarrow \cos^2 2x - 2\cos 2x + 1 = 0 \Leftrightarrow \cos 2x = 1 \Leftrightarrow x = k\pi \quad (k \in \mathbb{Z}).$$

Bất phương trình $(2)$ tương đương với:
$$\begin{cases} -x^2 + x + 2 > 0 \\ \log_{\frac{1}{2}}(2 + x - x^2) \ge -1 = \log_{\frac{1}{2}} 2 \end{cases} \Leftrightarrow \begin{cases} -x^2 + x + 2 > 0 \\ -x^2 + x \le 0 \end{cases} \Leftrightarrow \left[\begin{array}{l} -1 < x \le 0 \\ 1 \le x < 2 \end{array}\right.$$

Nghiệm của $(1)$ thỏa mãn $(2)$ phải có:
$$\left[\begin{array}{l} -1 < k\pi \le 0 \Leftrightarrow k = 0 \\ 1 \le k\pi < 2 \Rightarrow \not\exists k \end{array}\right.$$
Vậy $x = 0$ là nghiệm cần tìm.

**b)** $\triangle ABC$ đều $\Leftrightarrow$
$$\frac{\cos\dfrac{A}{2}}{1 + \cos A} + \frac{\cos\dfrac{B}{2}}{1 + \cos B} + \frac{\cos\dfrac{C}{2}}{1 + \cos C} = \sqrt{3} \quad (3).$$

1. *Điều kiện cần:* $\triangle$ đều $\Rightarrow A = B = C = 60^\circ \Rightarrow \text{VT} = 3 \cdot \dfrac{\cos 30^\circ}{1 + \cos 60^\circ} = \sqrt{3} = \text{VP}$.
2. *Điều kiện đủ:*
$$(3) \Leftrightarrow \frac{1}{\cos\dfrac{A}{2}} + \frac{1}{\cos\dfrac{B}{2}} + \frac{1}{\cos\dfrac{C}{2}} = 2\sqrt{3} \quad (4).$$

Trong $\triangle ABC$ ta có các bất đẳng thức sau:
$$\cos A + \cos B + \cos C \le \frac{3}{2} \quad (5),$$
$$\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2} \le \frac{3\sqrt{3}}{2} \quad (6),$$
dấu "$=$" xảy ra $\Leftrightarrow \triangle$ là đều. Thực vậy:

- $(5) \Leftrightarrow 2\sin^2\dfrac{A}{2} - 2\cos\dfrac{B - C}{2}\sin\dfrac{A}{2} + \dfrac{1}{2} \ge 0$; có $\Delta' = \cos^2\dfrac{B - C}{2} - 1 \le 0 \Rightarrow (5)$ luôn luôn đúng và dấu "$=$" xảy ra $\Leftrightarrow \triangle$ đều.
- Áp dụng bất đẳng thức Bunhiacôpxki ta được:
$$\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2} \le \sqrt{3}\sqrt{\cos^2\frac{A}{2} + \cos^2\frac{B}{2} + \cos^2\frac{C}{2}} = \sqrt{3}\sqrt{\frac{3}{2} + \frac{1}{2}(\cos A + \cos B + \cos C)} \le \sqrt{3}\sqrt{\frac{3}{2} + \frac{3}{4}} = \frac{3\sqrt{3}}{2} \quad (\text{do } (5)).$$
Dấu "$=$" xảy ra $\Leftrightarrow \triangle$ là đều.

Theo bất đẳng thức Cauchy:
$$9 \le \left(\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}\right)\left(\frac{1}{\cos\dfrac{A}{2}} + \frac{1}{\cos\dfrac{B}{2}} + \frac{1}{\cos\dfrac{C}{2}}\right) \le \frac{3\sqrt{3}}{2}\left(\frac{1}{\cos\dfrac{A}{2}} + \frac{1}{\cos\dfrac{B}{2}} + \frac{1}{\cos\dfrac{C}{2}}\right)$$
$$\Rightarrow \frac{1}{\cos\dfrac{A}{2}} + \frac{1}{\cos\dfrac{B}{2}} + \frac{1}{\cos\dfrac{C}{2}} \ge \frac{18}{3\sqrt{3}} = 2\sqrt{3}.$$
Dấu "$=$" xảy ra $\Leftrightarrow \triangle$ là đều.

### Câu III

**a)**
*Cách 1:* Ta có:
- $\overrightarrow{BA} = (0, 3, 6),\ \overrightarrow{CD} = (-2, 8, -4) \Rightarrow \overrightarrow{BA} \cdot \overrightarrow{CD} = 0 + 24 - 24 = 0 \Rightarrow AB \perp CD$.
- $\overrightarrow{BD} = (-5, 2, -1),\ \overrightarrow{AC} = (-3, -9, -3) \Rightarrow \overrightarrow{BD} \cdot \overrightarrow{AC} = 15 - 18 + 3 = 0 \Rightarrow AC \perp BD$.
- $\overrightarrow{AD} = (-5, -1, -7),\ \overrightarrow{BC} = (-3, -6, 3) \Rightarrow \overrightarrow{AD} \cdot \overrightarrow{BC} = 15 + 6 - 21 = 0 \Rightarrow AD \perp BC$.

*Cách 2:* Ta có $\overrightarrow{BD} \cdot \overrightarrow{BC} = \overrightarrow{BD} \cdot \overrightarrow{BA} = \overrightarrow{BA} \cdot \overrightarrow{BC} = 0 \Rightarrow 3$ vectơ $\overrightarrow{BA}, \overrightarrow{BC}, \overrightarrow{BD}$ vuông góc với nhau từng đôi một $\Rightarrow$ góc tam diện đỉnh $B$ có $3$ mặt vuông $\Rightarrow BD \perp \text{mp}(ABC) \Rightarrow BD \perp AC$. Tương tự $CD \perp AB$ và $BC \perp AD$.

**b)**
*Cách 1:* Vì $BD \perp \text{mp}(ABC) \Rightarrow \overrightarrow{BD}$ là vectơ pháp của $\text{mp}(ABC)$, vậy $\vec{n} = \overrightarrow{BD} = (-5, 2, -1)$. Vectơ chỉ phương của $AD$ là $\vec{l} = \overrightarrow{AD} = (-5, -1, -7)$, vậy:
$$\sin\varphi = \frac{|25 - 2 + 7|}{\sqrt{75} \cdot \sqrt{30}} = \frac{\sqrt{10}}{5}$$
($\varphi$ là góc giữa $AD$ và $\text{mp}(ABC)$).

*Cách 2:* Do $BD \perp \text{mp}(ABC)$ nên hình chiếu của $AD$ lên mặt phẳng $(ABC)$ là đoạn thẳng $AB \Rightarrow \varphi = \widehat{DAB} \Rightarrow \sin\varphi = \dfrac{BD}{AD} = \dfrac{\sqrt{30}}{\sqrt{75}} = \dfrac{\sqrt{10}}{5}$.

**c)**
*Cách 1:* Vì $\triangle BCD$ vuông tại $B$ và $AB \perp \text{mp}(BCD)$ nên tâm mặt cầu ngoại tiếp tứ diện $ABCD$ là giao điểm của trục đường tròn ngoại tiếp $\triangle BCD$ và đường trung trực của đoạn thẳng $AB$ nằm trong $\text{mp}(ABH)$ ($H$ là trung điểm của $CD$). Gọi $I$ là trung điểm của $AB$, $O$ là tâm mặt cầu $\Rightarrow$ tứ giác $OIBH$ là hình chữ nhật $\Rightarrow \overrightarrow{HO} = \dfrac{1}{2}\overrightarrow{BA}$.

Ta có $H(-1, -3, 1)$; $O(x_0, y_0, z_0) \Rightarrow \overrightarrow{HO} = (x_0 + 1, y_0 + 3, z_0 - 1)$ và $\dfrac{1}{2}\overrightarrow{BA} = \left(0, \dfrac{3}{2}, 3\right)$, suy ra:
$$\begin{cases} x_0 + 1 = 0 \\ y_0 + 3 = \dfrac{3}{2} \\ z_0 - 1 = 3 \end{cases} \Rightarrow O\left(-1, -\frac{3}{2}, 4\right).$$

Vì $R^2 = OA^2 = \dfrac{129}{4}$ nên phương trình mặt cầu có dạng:
$$(x + 1)^2 + \left(y + \frac{3}{2}\right)^2 + (z - 4)^2 = \frac{129}{4} \Leftrightarrow x^2 + y^2 + z^2 + 2x + 3y - 8z - 13 = 0.$$

*Cách 2:* Ta tìm phương trình mặt cầu $(S)$ dưới dạng $x^2 + y^2 + z^2 - 2ax - 2by - 2cz + d = 0$:
1. $A(3, 2, 6) \in (S) \Leftrightarrow 49 - 6a - 4b - 12c + d = 0$ $(1)$
2. $B(3, -1, 0) \in (S) \Leftrightarrow 10 - 6a + 2b + d = 0$ $(2)$
3. $C(0, -7, 3) \in (S) \Leftrightarrow 58 + 14b - 6c + d = 0$ $(3)$
4. $D(-2, 1, -1) \in (S) \Leftrightarrow 6 + 4a - 2b + 2c + d = 0$ $(4)$

Lấy $(1)$ trừ $(2) \Rightarrow 2b + 4c = 13$ $(5)$; lấy $(3)$ trừ $(4) \Rightarrow a - 4b + 2c = 13$ $(6)$; lấy $(1)$ trừ $(4) \Rightarrow 10a + 2b + 14c = 43$ $(7)$. Nhân $(6)$ với $10$ và trừ $(7) \Rightarrow -42b + 6c = 87 \Leftrightarrow -14b + 2c = 29$ $(8)$.

Kết hợp $(5)$ và $(8)$ ta được:
$$\begin{cases} 2b + 4c = 13 \\ -14b + 2c = 29 \end{cases} \Rightarrow b = -\frac{3}{2},\ c = 4,\ a = -1,\ d = -13.$$
Vậy $(S)$ có dạng: $x^2 + y^2 + z^2 + 2x + 3y - 8z - 13 = 0$.

### Câu IV

**a)** Ta có $I(x) = \dfrac{1}{2}(e^{2x} - e^{-2x}) \Rightarrow I(\ln 2) = \dfrac{1}{2}(e^{2\ln 2} - e^{-2\ln 2}) = \dfrac{1}{2}\left(4 - \dfrac{1}{4}\right) = \dfrac{15}{8}$.

**b)** Phương trình $I(x) = m \Leftrightarrow \dfrac{1}{2}(e^{2x} - e^{-2x}) = m \Leftrightarrow \begin{cases} t^2 - 2mt - 1 = 0 \\ t = e^{2x} > 0 \end{cases}$.

Theo Viét: $t_1 t_2 = -1 < 0$, vậy với mọi $m$, phương trình luôn luôn có $1$ nghiệm dương:
$$t_2 = m + \sqrt{m^2 + 1} = e^{2x} \Leftrightarrow x = \frac{1}{2}\ln\left(m + \sqrt{m^2 + 1}\right) \quad \text{với mọi } m.$$

### Câu V

Vì $y \ge 0$ nên $y_{\max} \Leftrightarrow y_{\max}^2$. Ta có:
$$y^2 = (\cos^2 x)^p (\sin^2 x)^q = p^p \cdot q^q \underbrace{\left(\frac{\cos^2 x}{p} \cdots \frac{\cos^2 x}{p}\right)}_{p \text{ thừa số}} \cdot \underbrace{\left(\frac{\sin^2 x}{q} \cdots \frac{\sin^2 x}{q}\right)}_{q \text{ thừa số}}$$
$$\le p^p q^q \left(\frac{\dfrac{\cos^2 x}{p} + \dots + \dfrac{\cos^2 x}{p} + \dfrac{\sin^2 x}{q} + \dots + \dfrac{\sin^2 x}{q}}{p + q}\right)^{p+q} = \frac{p^p \cdot q^q}{(p + q)^{p+q}}$$
(áp dụng bất đẳng thức Cauchy cho $p + q$ số trong đó $p$ số có dạng $\dfrac{\cos^2 x}{p}$ và $q$ số có dạng $\dfrac{\sin^2 x}{q}$).

Vậy:
$$y_{\max} = \sqrt{\left(\frac{p}{p + q}\right)^p \cdot \left(\frac{q}{p + q}\right)^q}$$
đạt được khi và chỉ khi $\dfrac{\cos^2 x}{p} = \dfrac{\sin^2 x}{q} \Leftrightarrow \operatorname{tg} x = \sqrt{\dfrac{q}{p}}$ (do $0 \le x \le \dfrac{\pi}{2}$).

*Trần Xuân Hiển*
