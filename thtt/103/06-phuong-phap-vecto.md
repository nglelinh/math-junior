---
layout: thtt_article
title: "Trở lại vấn đề giải toán bằng phương pháp véctơ"
slug: "06-phuong-phap-vecto"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Vũ Tiến Việt"
issue: 103
month: "7-8"
year: 1978
magazine_pages: "10–12"
lang: vi
permalink: /thtt/103/06-phuong-phap-vecto/
---

Có khá nhiều bài toán giải bằng phương pháp véctơ rất thú vị và độc đáo. Tôi xin minh họa điều này bằng một số bài toán. Về những kiến thức cơ bản, xin mời các bạn xem các bài:

- *«Giải bằng phương pháp véctơ»* của Bá Cấp và Đỗ Thái Ngọ (THvTT số 54).
- *«Giải toán bằng phương pháp véctơ»* của Trần Thúc Trinh (THvTT số 74).
- *«Sử dụng đại số véctơ trong hình học không gian»* của Trần Thúc Trinh (THvTT số 83).

---

## Bài 1

Chứng minh bất đẳng thức

$$-\frac{1}{2} \le \frac{(x + y)(1 - xy)}{(1 + x^2)(1 + y^2)} \le \frac{1}{2}.$$

**Giải.** Đặt $\vec{a}$ là véctơ với các tọa độ $\dfrac{2x}{1 + x^2}$ và $\dfrac{1 - x^2}{1 + x^2}$, $\vec{b}$ là véctơ với các tọa độ $\dfrac{1 - y^2}{1 + y^2}$ và $\dfrac{2y}{1 + y^2}$.

Rõ ràng $|\vec{a}| = |\vec{b}| = 1$.

Từ định nghĩa tích vô hướng của $2$ véctơ suy ra rằng:

$$|\vec{a} \cdot \vec{b}| \le |\vec{a}| \cdot |\vec{b}|.$$

Nhưng

$$|\vec{a} \cdot \vec{b}| = \left|2\,\frac{x(1 - y^2) + y(1 - x^2)}{(1 + x^2)(1 + y^2)}\right| = 2\left|\frac{(x + y)(1 - xy)}{(1 + x^2)(1 + y^2)}\right|$$

và $|\vec{a}| \cdot |\vec{b}| = 1$, nên suy ra bất đẳng thức cần chứng minh.

---

## Bài 2

Chứng minh rằng đối với một tứ giác bất kỳ với các cạnh $a_1, a_2, a_3, a_4$ có bất đẳng thức

$$a_1^2 + a_2^2 + a_3^2 \ge \frac{a_4^2}{3}.$$

**Giải.** Đặt $\overrightarrow{AB} = \vec{a}_1$, $\overrightarrow{BC} = \vec{a}_2$, $\overrightarrow{CD} = \vec{a}_3$, $\overrightarrow{DA} = \vec{a}_4$, trong đó $|\overrightarrow{AB}| = a_1$, $|\overrightarrow{BC}| = a_2$, $|\overrightarrow{CD}| = a_3$, $|\overrightarrow{DA}| = a_4$ (hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/103/figures/fig-vecto-h1.svg' | relative_url }}" alt="Hình 1: Tứ giác ABCD với bốn véctơ cạnh a1, a2, a3, a4">
  <figcaption>Hình 1</figcaption>
</figure>

Theo quy tắc cộng các véctơ ta có $\vec{a}_1 + \vec{a}_2 + \vec{a}_3 = -\vec{a}_4$. Khi đó:

$$\vec{a}_4^2 = (\vec{a}_1 + \vec{a}_2 + \vec{a}_3)^2 = \vec{a}_1^2 + \vec{a}_2^2 + \vec{a}_3^2 + 2(\vec{a}_1\cdot\vec{a}_2 + \vec{a}_1\cdot\vec{a}_3 + \vec{a}_2\cdot\vec{a}_3).$$

Từ đây

$$3(\vec{a}_1^2 + \vec{a}_2^2 + \vec{a}_3^2) = \vec{a}_4^2 + (\vec{a}_1 - \vec{a}_2)^2 + (\vec{a}_1 - \vec{a}_3)^2 + (\vec{a}_2 - \vec{a}_3)^2.$$

Nhưng $(\vec{a}_1 - \vec{a}_2)^2 \ge 0$, $(\vec{a}_1 - \vec{a}_3)^2 \ge 0$, $(\vec{a}_2 - \vec{a}_3)^2 \ge 0$, nên $3(a_1^2 + a_2^2 + a_3^2) \ge a_4^2$ hay $a_1^2 + a_2^2 + a_3^2 \ge a_4^2/3$. Dễ thấy dấu «$=$» xảy ra chỉ khi $a_1 = a_2 = a_3 = a_4 = 0$ (tức $\vec{a}_1 = \vec{a}_2 = \vec{a}_3$).

---

## Bài 3

Chứng minh rằng nếu $a, b, c$ là độ dài các cạnh xuất phát từ cùng một đỉnh; $a_1, b_1, c_1$ là độ dài các cạnh còn lại và $R$ là bán kính hình cầu ngoại tiếp của một tứ diện, thì ta có

$$a_1^2 + b_1^2 + c_1^2 \le a^2 + b^2 + c^2 + 4R^2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/103/figures/fig-vecto-h2.svg' | relative_url }}" alt="Hình 2: Tứ diện ABCD với tâm mặt cầu ngoại tiếp O và bán kính R">
  <figcaption>Hình 2</figcaption>
</figure>

**Giải.** Đặt $\vec{S} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} - \overrightarrow{OD}$, trong đó $O$ là tâm hình cầu ngoại tiếp tứ diện $ABCD$ (hình 2). Ta có $\vec{S}^2 = (\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} - \overrightarrow{OD})^2 \ge 0$. Hay

$$4R^2 + 2\left(\overrightarrow{OA}\cdot\overrightarrow{OB} + \overrightarrow{OA}\cdot\overrightarrow{OC} - \overrightarrow{OA}\cdot\overrightarrow{OD} + \overrightarrow{OB}\cdot\overrightarrow{OC} - \overrightarrow{OB}\cdot\overrightarrow{OD} - \overrightarrow{OC}\cdot\overrightarrow{OD}\right) \ge 0.$$

Nhưng ta dễ thấy:

$$\begin{aligned}
2\overrightarrow{OA}\cdot\overrightarrow{OB} &= 2R^2 - c_1^2, & 2\overrightarrow{OA}\cdot\overrightarrow{OC} &= 2R^2 - b_1^2, \\
2\overrightarrow{OA}\cdot\overrightarrow{OD} &= 2R^2 - a^2, & 2\overrightarrow{OB}\cdot\overrightarrow{OC} &= 2R^2 - a_1^2, \\
2\overrightarrow{OB}\cdot\overrightarrow{OD} &= 2R^2 - b^2, & 2\overrightarrow{OC}\cdot\overrightarrow{OD} &= 2R^2 - c^2,
\end{aligned}$$

nên khi đó $4R^2 - a_1^2 - b_1^2 - c_1^2 + a^2 + b^2 + c^2 \ge 0$, hay là

$$a_1^2 + b_1^2 + c_1^2 \le a^2 + b^2 + c^2 + 4R^2.$$

Dễ thấy dấu «$=$» xảy ra chỉ khi $\overrightarrow{OD} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = 3\overrightarrow{OG}$, trong đó $G$ là trọng tâm của tam giác $ABC$.

---

## Bài 4

Tìm các giá trị lớn nhất và nhỏ nhất của hàm số

$$y = \sqrt{x} + 4\sqrt{1 - \frac{x}{2}}.$$

**Giải.** Xét véctơ $\vec{a}$ với các tọa độ là $1$ và $2\sqrt{2}$, véctơ $\vec{b}$ với các tọa độ là $\sqrt{x}$ và $\sqrt{2 - x}$.

Vì các tọa độ của các véctơ này đều không âm, nên nếu gọi góc giữa $\vec{a}$ và $\vec{b}$ là $\alpha$, thì ta dễ thấy $0 \le \alpha < 90^\circ \Rightarrow 0 < \cos\alpha \le 1$ (hình 3a).

Ta có:

$$|\vec{a}| = \sqrt{1^2 + (2\sqrt{2})^2} = 3, \qquad |\vec{b}| = \sqrt{(\sqrt{x})^2 + (\sqrt{2 - x})^2} = \sqrt{2},$$

$$\vec{a} \cdot \vec{b} = \sqrt{x} + 2\sqrt{2}\cdot\sqrt{2 - x} = \sqrt{x} + 4\sqrt{1 - \frac{x}{2}} = y.$$

Do đó $y = \vec{a}\cdot\vec{b} = |\vec{a}|\cdot|\vec{b}|\cdot\cos\alpha \le |\vec{a}|\cdot|\vec{b}| = 3\sqrt{2}$. Có nghĩa là $y_{\max} = 3\sqrt{2}$. Dễ thấy giá trị này của $y$ đạt được chỉ khi $\vec{a} = k\vec{b}$ ($k$ thực nào đó), hay là $k\sqrt{x} = 1$ và $k\sqrt{2 - x} = 2\sqrt{2} \Rightarrow x = 2/9$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/103/figures/fig-vecto-h3a.svg' | relative_url }}" alt="Hình 3a: Véctơ a(1, 2√2) và véctơ b(√x, √(2-x)) hợp góc α">
  <figcaption>Hình 3a</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/103/figures/fig-vecto-h3b.svg' | relative_url }}" alt="Hình 3b: Góc α lớn nhất khi b = (√2, 0)">
  <figcaption>Hình 3b</figcaption>
</figure>

Trong khuôn khổ $0 \le \alpha < 90^\circ$, ta thấy rằng $\alpha$ càng lớn thì $y$ càng nhỏ. Dễ thấy $\alpha$ lớn nhất khi $\vec{b}$ có các tọa độ là $\sqrt{2}$ và $0$ (hình 3b), suy ra $x = 2$ và $y_{\min} = y(2) = \sqrt{2}$ *(bản in ghi nhầm là $2$)*.

---

## Bài 5

Chứng minh bất đẳng thức

$$\sqrt{(a + c)^2 + b^2} + \sqrt{(a - c)^2 + b^2} \ge 2\sqrt{a^2 + b^2}.$$

**Giải.** Đặt $\vec{x}$ là véctơ có các tọa độ là $(a + c)$ và $b$, $\vec{y}$ là véctơ có các tọa độ là $(a - c)$ và $b$, $\vec{z}$ là véctơ có các tọa độ là $a$ và $b$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/103/figures/fig-vecto-h4.svg' | relative_url }}" alt="Hình 4: Ba véctơ y, z, x thỏa mãn x + y = 2z">
  <figcaption>Hình 4</figcaption>
</figure>

Dễ thấy $\vec{x} + \vec{y} = 2\vec{z}$ (hình 4). Do đó $|\vec{x}| + |\vec{y}| \ge 2|\vec{z}|$, hay là

$$\sqrt{(a + c)^2 + b^2} + \sqrt{(a - c)^2 + b^2} \ge 2\sqrt{a^2 + b^2}.$$

Dấu «$=$» chỉ xảy ra khi $\vec{x} = \vec{y} = \vec{z}$, hay $c = 0$.

---

## Bài 6

Cho tam giác cân $ABC$ với đáy $AB$. Kẻ đường cao $CD$ và kẻ $DE \perp BC$. Gọi $M$ là điểm giữa của $DE$. Chứng minh rằng $AE \perp CM$.

**Giải.** Gọi $\alpha = \widehat{CDE}$. Ta có:

$$\overrightarrow{CM} = \frac{\overrightarrow{CD} + \overrightarrow{CE}}{2}, \qquad \overrightarrow{AE} = \overrightarrow{AD} + \overrightarrow{DE}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/103/figures/fig-vecto-h5.svg' | relative_url }}" alt="Hình 5: Tam giác cân ABC, đường cao CD, DE vuông góc BC, M là trung điểm DE">
  <figcaption>Hình 5</figcaption>
</figure>

Do đó:

$$\begin{aligned}
\overrightarrow{CM}\cdot\overrightarrow{AE} &= \frac{1}{2}(\overrightarrow{CD} + \overrightarrow{CE})\cdot(\overrightarrow{AD} + \overrightarrow{DE}) \\
&= \frac{1}{2}\left(\overrightarrow{CD}\cdot\overrightarrow{AD} + \overrightarrow{CD}\cdot\overrightarrow{DE} + \overrightarrow{CE}\cdot\overrightarrow{AD} + \overrightarrow{CE}\cdot\overrightarrow{DE}\right).
\end{aligned}$$

Vì $\overrightarrow{CD}\cdot\overrightarrow{AD} = \overrightarrow{CE}\cdot\overrightarrow{DE} = 0$, nên

$$\begin{aligned}
\overrightarrow{CM}\cdot\overrightarrow{AE} &= \frac{1}{2}\left(\overrightarrow{CD}\cdot\overrightarrow{DE} + \overrightarrow{CE}\cdot\overrightarrow{AD}\right) \\
&= \frac{1}{2}\left(\overrightarrow{CE}\cdot\overrightarrow{DB} - \overrightarrow{DC}\cdot\overrightarrow{DE}\right) \\
&= \frac{1}{2}(CE\cdot DB\cdot\cos\alpha - DC\cdot DE\cdot\cos\alpha) \\
&= \frac{1}{2}\cos\alpha\,(CE\cdot DB - DC\cdot DE).
\end{aligned}$$

Từ sự đồng dạng của các tam giác $CDE$ và $BDC$ suy ra $CE\cdot DB = DC\cdot DE$. Do vậy $\overrightarrow{CM}\cdot\overrightarrow{AE} = 0$, hay là $AE \perp CM$.

---

## Bài tập tự luyện

Sau cùng, để kết thúc, xin mời các bạn giải bằng phương pháp véctơ mấy bài toán sau đây:

1. Chứng minh bất đẳng thức
$$\cos 2A + \cos 2B + \cos 2C \ge -\frac{3}{2},$$
trong đó $A, B, C$ là các góc của một tam giác.
2. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $7\sin x - 24\cos x$.
3. Trong góc tam diện $O.ABC$, các đường phân giác của các góc $AOB$ và $AOC$ vuông góc với nhau. Chứng minh rằng mặt phẳng chứa các đường phân giác này vuông góc với mặt phẳng $BOC$.
