---
layout: thtt_article
title: "Hướng dẫn giải đề thi tuyển sinh môn Toán trường Đại học Ngoại thương Hà Nội năm 1998"
slug: "05-huong-dan-giai-de-thi-dh-ngoai-thuong-ha-noi-1998"
section: "Các kì thi toán"
author: "Phạm Văn Hùng (ĐHKHTN–ĐHQG Hà Nội)"
issue: 262
month: "04"
year: 1999
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/262/05-huong-dan-giai-de-thi-dh-ngoai-thuong-ha-noi-1998/
---

*(Đề bài xem số 261 (3/1999))*

## Câu I

1. Bạn đọc tự giải.
2. Hàm số đã cho có thể viết lại dưới dạng:
   $$y = (x + m)^3 - 3(x + m).$$
   Ta có:
   $$y' = 3(x + m)^2 - 3 = 3\left[(x + m)^2 - 1\right] = 3(x + m + 1)(x + m - 1).$$
   Suy ra đạo hàm luôn có hai nghiệm phân biệt $x_1 = -m - 1$ và $x_2 = -m + 1$.

   Vậy hàm số luôn luôn có cực đại và cực tiểu với các hoành độ tương ứng là $x_1, x_2$.

   Dễ thấy $y(-m - 1) = 2$ và $y(-m + 1) = -2$ với mọi $m$.

   Từ đó suy ra điểm cực đại của đồ thị hàm số luôn luôn chạy trên đường thẳng $y = 2$ và điểm cực tiểu của đồ thị hàm số luôn luôn chạy trên đường thẳng $y = -2$.

## Câu II

1. Phương trình đã cho tương đương với:
   $$(\sin x - \cos x) + (\sin^2 x - \cos^2 x) + (\sin^3 x - \cos^3 x) + (\sin^4 x - \cos^4 x) = 0$$
   $$\iff (\sin x - \cos x)\left[1 + \sin x + \cos x + 1 + \sin x \cos x + \sin x + \cos x\right] = 0$$
   $$\iff (\sin x - \cos x)\left[2 + 2(\sin x + \cos x) + \sin x \cos x\right] = 0.$$

   a) $\sin x - \cos x = 0 \iff \operatorname{tg} x = 1 \iff x = \dfrac{\pi}{4} + k\pi$ ($k \in \mathbb{Z}$).

   b) $2 + 2(\sin x + \cos x) + \sin x \cos x = 0$.
   Đặt $\sin x + \cos x = t \implies \sin x \cos x = \dfrac{t^2 - 1}{2}$, ta được:
   $$2 + 2t + \frac{t^2 - 1}{2} = 0 \iff t^2 + 4t + 3 = 0 \iff \begin{cases} t_1 = -1 \\ t_2 = -3 \text{ (loại)}. \end{cases}$$
   Với $t = -1$ ta có:
   $$\sin x + \cos x = -1 \iff \begin{cases} x = -\dfrac{\pi}{2} + k2\pi \\ x = \pi + k2\pi \end{cases} \quad (k \in \mathbb{Z}).$$

2. Chú ý rằng $\operatorname{tg} x + \operatorname{cotg} x = \dfrac{2}{\sin 2x}$ với mọi $x$ để biểu thức có nghĩa.
   Lần lượt cho $x = \dfrac{A}{2}$, $x = \dfrac{B}{2}$, $x = \dfrac{C}{2}$ và cộng ba đẳng thức nhận được lại với nhau ta có:
   $$\frac{2}{\sin A} + \frac{2}{\sin B} + \frac{2}{\sin C} = \operatorname{tg}\frac{A}{2} + \operatorname{tg}\frac{B}{2} + \operatorname{tg}\frac{C}{2} + \operatorname{cotg}\frac{A}{2} + \operatorname{cotg}\frac{B}{2} + \operatorname{cotg}\frac{C}{2}.$$
   Vì trong mọi tam giác ta có:
   $$\operatorname{cotg}\frac{A}{2} + \operatorname{cotg}\frac{B}{2} + \operatorname{cotg}\frac{C}{2} = \operatorname{cotg}\frac{A}{2}\cdot \operatorname{cotg}\frac{B}{2}\cdot \operatorname{cotg}\frac{C}{2},$$
   từ đó suy ra điều phải chứng minh.

## Câu III

1. Tính được $(xy)^2 = 4 \implies$ Hệ có 8 nghiệm:
   $$(1, 2),\ (2, 1),\ (-1, -2),\ (-2, -1),\ (-1, 2),\ (2, -1),\ (1, -2),\ (-2, 1).$$

2. Phương trình đã cho tương đương với:
   $$|x^2 - 4x + 3| = \log_{1/5}(m^4 - m^2 + 1).$$
   Phương trình đã cho có 4 nghiệm phân biệt khi và chỉ khi đường thẳng $a = \log_{1/5}(m^4 - m^2 + 1)$ cắt đồ thị hàm số $y = |x^2 - 4x + 3|$ tại 4 điểm phân biệt.

   <figure class="thtt-fig">
     <img src="{{ '/public/thtt/262/figures/dhnt-1998-cau3.svg' | relative_url }}" alt="Đồ thị hàm số y = |x^2 - 4x + 3| và đường thẳng y = a">
     <figcaption>Đồ thị hàm số $y = |x^2 - 4x + 3|$ và đường thẳng $y = a$</figcaption>
   </figure>

   Căn cứ vào đồ thị ta phải có:
   $$0 < \log_{1/5}(m^4 - m^2 + 1) < 1 \iff 1 > m^4 - m^2 + 1 > \frac{1}{5} \iff \begin{cases} -1 < m < 1 \\ m \ne 0. \end{cases}$$

3. $P = xy + yz + zt + tx = (x + z)(y + t) = -(x + z)^2 \le 0$ (do $y + t = -(x + z)$).
   Dấu bằng xảy ra khi $x = \dfrac{1}{2}$, $y = \dfrac{1}{2}$, $z = -\dfrac{1}{2}$, $t = -\dfrac{1}{2}$ nên $P_{\max} = 0$.

   Ta lại có:
   $$xy \ge -\frac{x^2 + y^2}{2}; \quad yz \ge -\frac{y^2 + z^2}{2}; \quad zt \ge -\frac{z^2 + t^2}{2}; \quad tx \ge -\frac{t^2 + x^2}{2}.$$
   Từ đó $P \ge -1$. Dấu bằng xảy ra khi $x = \dfrac{1}{2}$, $y = -\dfrac{1}{2}$, $z = \dfrac{1}{2}$, $t = -\dfrac{1}{2}$ nên $P_{\min} = -1$.

## Câu IV

1. Hạ $OH \perp BC \implies AH \perp BC$. Ta có:
   $$\frac{1}{OH^2} = \frac{1}{b^2} + \frac{1}{c^2} = \frac{b^2 + c^2}{b^2 c^2} \implies OH^2 = \frac{b^2 c^2}{b^2 + c^2},$$
   $$AH^2 = OA^2 + OH^2 = a^2 + \frac{b^2 c^2}{b^2 + c^2} = \frac{a^2 b^2 + b^2 c^2 + c^2 a^2}{b^2 + c^2}$$
   $$\implies AH = \sqrt{\frac{a^2 b^2 + b^2 c^2 + c^2 a^2}{b^2 + c^2}},$$
   $$S_{\triangle ABC} = \frac{1}{2} AH \cdot BC = \frac{1}{2}\sqrt{a^2 b^2 + b^2 c^2 + c^2 a^2}.$$

2. Với $OA = a, OB = b, OC = c \implies AB = \sqrt{a^2 + b^2}$, $BC = \sqrt{b^2 + c^2}$, $CA = \sqrt{c^2 + a^2}$.
   Ta có:
   $$k = a + b + c + \sqrt{a^2 + b^2} + \sqrt{b^2 + c^2} + \sqrt{c^2 + a^2} \ge 3\sqrt[3]{abc} + \sqrt{2}(\sqrt{ab} + \sqrt{bc} + \sqrt{ca})$$
   $$\ge 3\sqrt[3]{abc} + 3\sqrt{2}\sqrt[3]{abc} = 3(1 + \sqrt{2})\sqrt[3]{abc}$$
   $$\implies \sqrt[3]{abc} \le \frac{k}{3(1 + \sqrt{2})} \implies abc \le \left[\frac{k}{3(1 + \sqrt{2})}\right]^3.$$

   Như vậy
   $$V_{OABC} = \frac{1}{6}abc \le \frac{1}{6}\left[\frac{k}{3(1 + \sqrt{2})}\right]^3.$$
   Dấu bằng đạt được khi và chỉ khi $a = b = c$. Vậy $V_{\max} = \dfrac{1}{6}\left[\dfrac{k}{3(1 + \sqrt{2})}\right]^3$.

## Khối A

**Câu Va.** Ta có:
$$\int \frac{x^4 - 2}{x^3 - x}\,dx = \int \frac{x^4 - 1 - 1}{x(x^2 - 1)}\,dx = \int \frac{x^2 + 1}{x}\,dx - \int \frac{dx}{x(x^2 - 1)}.$$

Ta có:
$$I = \int \frac{x^2 + 1}{x}\,dx = \int \left(x + \frac{1}{x}\right)dx = \frac{x^2}{2} + \ln|x| + C_1,$$
$$J = \int \frac{dx}{x(x^2 - 1)} = \int \frac{x^2 + 1 - x^2}{x(x^2 - 1)}\,dx = \int \frac{x}{x^2 - 1}\,dx - \int \frac{dx}{x} = \frac{1}{2}\int \frac{d(x^2 - 1)}{x^2 - 1} - \ln|x| = \frac{1}{2}\ln|x^2 - 1| - \ln|x| + C_2.$$

Suy ra:
$$\int \frac{x^4 - 2}{x^3 - x}\,dx = I - J = \frac{x^2}{2} + \ln|x| - \frac{1}{2}\ln|x^2 - 1| + \ln|x| + C = \frac{x^2}{2} + 2\ln|x| - \frac{1}{2}\ln|x^2 - 1| + C.$$

**Câu Vb.**
$$\int \frac{dx}{x^3 - x} = \frac{1}{2}\ln|x^2 - 1| - \ln|x| + C \quad (\text{Xem câu Va}).$$

## Khối D

**Câu Va.**
$$\begin{aligned}
\int \operatorname{tg}^3 x\,dx &= \int \operatorname{tg} x \cdot \operatorname{tg}^2 x\,dx = \int \operatorname{tg} x\left(\frac{1}{\cos^2 x} - 1\right)dx \\
&= \int \operatorname{tg} x\,d(\operatorname{tg} x) - \int \operatorname{tg} x\,dx = \frac{\operatorname{tg}^2 x}{2} + \int \frac{d(\cos x)}{\cos x} = \frac{\operatorname{tg}^2 x}{2} + \ln|\cos x| + C.
\end{aligned}$$

**Câu Vb.**
$$\begin{aligned}
\int \operatorname{tg}^4 x\,dx &= \int \operatorname{tg}^2 x \cdot \operatorname{tg}^2 x\,dx = \int \operatorname{tg}^2 x\left(\frac{1}{\cos^2 x} - 1\right)dx \\
&= \int \operatorname{tg}^2 x\,d(\operatorname{tg} x) - \int \operatorname{tg}^2 x\,dx = \frac{\operatorname{tg}^3 x}{3} - \int \left(\frac{1}{\cos^2 x} - 1\right)dx = \frac{\operatorname{tg}^3 x}{3} - \operatorname{tg} x + x + C.
\end{aligned}$$
