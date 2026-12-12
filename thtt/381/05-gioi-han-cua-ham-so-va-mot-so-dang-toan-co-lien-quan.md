---
layout: thtt_article
title: "Giới hạn của hàm số và một số dạng toán có liên quan"
slug: "05-gioi-han-cua-ham-so-va-mot-so-dang-toan-co-lien-quan"
section: "Chuẩn bị thi vào Đại học"
author: "Nguyễn Anh Dũng (Hà Nội)"
issue: 381
month: "03"
year: 2009
magazine_pages: "6–8, 15"
pages: "6–8, 15"
lang: vi
permalink: /thtt/381/05-gioi-han-cua-ham-so-va-mot-so-dang-toan-co-lien-quan/
---

Giới hạn là cơ sở để xây dựng các khái niệm liên tục và đạo hàm của hàm số. Bài viết này giúp các bạn hệ thống lại các dạng toán về giới hạn và các kĩ năng giải các dạng toán đó trong chương trình toán phổ thông, chuẩn bị cho các kì thi tốt nghiệp THPT, thi tuyển sinh vào các trường Đại học, Cao đẳng.

### 1. Nhắc lại lí thuyết

- Với $x$ là số thực, ta có

$$\lim_{x \to 0} \frac{\sin x}{x} = 1;\qquad \lim_{x \to 0} \frac{e^x - 1}{x} = 1;\qquad \lim_{x \to 0} \frac{\ln(1 + x)}{x} = 1;\qquad \lim_{x \to \pm\infty} \left(1 + \frac{1}{x}\right)^x = e.$$

Hai giới hạn cơ bản hay được sử dụng là

$$\lim_{x \to 0} \frac{\sin ax}{ax} = 1 \quad \text{và} \quad \lim_{x \to 0} \frac{1 - \cos ax}{x^2} = \frac{a^2}{2}, \quad a \in \mathbb{R}, \, a \neq 0. \qquad (*)$$

Kết quả $(*)$ suy ra từ

$$\lim_{x \to 0} \frac{1 - \cos ax}{x^2} = \lim_{x \to 0} \frac{2\sin^2\!\left(\dfrac{ax}{2}\right)}{x^2} = \lim_{x \to 0} \left(\frac{\sin\dfrac{ax}{2}}{\dfrac{ax}{2}}\right)^2 \cdot \frac{a^2}{2} = \frac{a^2}{2}.$$

- Hàm số $y = f(x)$ liên tục tại điểm $x = x_0$ khi và chỉ khi $\lim_{x \to x_0} f(x) = f(x_0)$.
- Đạo hàm của hàm số $y = f(x)$ tại điểm $x = x_0$ là giới hạn hữu hạn (nếu có) của $\lim_{x \to x_0} \frac{f(x) - f(x_0)}{x - x_0}$, kí hiệu là $f'(x_0)$.
- Giới hạn $\lim_{x \to a} \frac{f(x)}{g(x)}$, trong đó $f(x)$ và $g(x)$ cùng dần tới $0$ khi $x$ tiến tới $a$, được gọi là giới hạn dạng $\frac{0}{0}$. Đây là giới hạn thường gặp nhất trong chương trình phổ thông.

### 2. Các dạng toán thường gặp

#### Thí dụ 1

*Tìm giới hạn $L_1 = \lim_{x \to 0} \dfrac{1 - \cos x \cos 2x}{x^2}$.*

**Lời giải.** Sử dụng công thức $(*)$, ta có

$$L_1 = \lim_{x \to 0} \left(\frac{1 - \cos x}{x^2} + \cos x \cdot \frac{1 - \cos 2x}{x^2}\right) = \frac{1^2}{2} + \frac{2^2}{2} = \frac{5}{2}. \quad \square$$

**Lưu ý.** Bằng cách tương tự, dễ dàng chứng minh được các kết quả sau:

$$\lim_{x \to 0} \frac{1 - \cos ax \cos bx}{x^2} = \frac{a^2 + b^2}{2};$$

$$\lim_{x \to 0} \frac{1 - \cos x \cos 2x \dots \cos nx}{x^2} = \frac{1^2 + 2^2 + \dots + n^2}{2} = \frac{n(n + 1)(2n + 1)}{12}.$$

#### Thí dụ 2

*Tìm giới hạn $L_2 = \lim_{x \to 0} \dfrac{e^{\cos x - \cos 3x} - \cos 2x}{x^2}$.*

**Lời giải.** Biến đổi

$$L_2 = \lim_{x \to 0} \left(\frac{e^{\cos x - \cos 3x} - 1}{x^2} + \frac{1 - \cos 2x}{x^2}\right).$$

Ta có

$$\lim_{x \to 0} \frac{e^{\cos x - \cos 3x} - 1}{x^2} = \lim_{x \to 0} \left(\frac{e^{\cos x - \cos 3x} - 1}{\cos x - \cos 3x} \cdot \frac{\cos x - \cos 3x}{x^2}\right) = \lim_{x \to 0} \frac{e^{\cos x - \cos 3x} - 1}{\cos x - \cos 3x} \cdot \left(\frac{1 - \cos 3x}{x^2} - \frac{1 - \cos x}{x^2}\right).$$

Lại có $\lim_{x \to 0} \frac{e^{\cos x - \cos 3x} - 1}{\cos x - \cos 3x} = \lim_{t \to 0} \frac{e^t - 1}{t} = 1$ với $t = \cos x - \cos 3x$ và theo $(*)$ có

$$\lim_{x \to 0} \left(\frac{1 - \cos 3x}{x^2} - \frac{1 - \cos x}{x^2}\right) = \frac{3^2}{2} - \frac{1^2}{2} = 4, \qquad \lim_{x \to 0} \frac{1 - \cos 2x}{x^2} = 2.$$

Do đó $L_2 = 4 + 2 = 6$. $\square$

**Lưu ý.** Làm tương tự như trên, ta thấy

$$\lim_{x \to 0} \frac{\cos ax - \cos bx}{x^2} = \frac{b^2 - a^2}{2}; \qquad \lim_{x \to 0} \frac{e^{\cos ax - \cos bx} - \cos cx}{x^2} = \frac{b^2 - a^2}{2} + \frac{c^2}{2}.$$

#### Thí dụ 3

*Tìm giới hạn $L_3 = \lim_{x \to 0} \dfrac{\ln(\sin x + \cos x)}{x}$.*

**Lời giải.** Ta có

$$L_3 = \lim_{x \to 0} \frac{\ln(\sin x + \cos x)}{x} = \lim_{x \to 0} \frac{\ln(\sin x + \cos x)^2}{2x} = \lim_{x \to 0} \left(\frac{\ln(1 + \sin 2x)}{\sin 2x} \cdot \frac{\sin 2x}{2x}\right).$$

Lại có $\lim_{x \to 0} \frac{\ln(1 + \sin 2x)}{\sin 2x} = \lim_{t \to 0} \frac{\ln(1 + t)}{t} = 1$ với $t = \sin 2x$ và $\lim_{x \to 0} \frac{\sin 2x}{2x} = 1$ nên $L_3 = 1 \cdot 1 = 1$. $\square$

**Lưu ý.** Khi gặp giới hạn $\frac{0}{0}$ dạng $L = \lim_{x \to 0} \frac{\ln f(x)}{g(x)}$, trong nhiều trường hợp ta có thể biến đổi như sau:

$$L = \lim_{x \to 0} \frac{\ln(1 + f(x) - 1)}{f(x) - 1} \cdot \frac{f(x) - 1}{g(x)} = \lim_{x \to 0} \frac{f(x) - 1}{g(x)}.$$

#### Thí dụ 4

*Tìm giới hạn $L_4 = \lim_{x \to +\infty} \left(\dfrac{x + 3}{x + 1}\right)^x$.*

**Lời giải.** Ta có

$$L_4 = \lim_{x \to +\infty} \left(\frac{x + 3}{x + 1}\right)^x = \lim_{x \to +\infty} \left(1 + \frac{2}{x + 1}\right)^x.$$

Đặt $\frac{2}{x + 1} = \frac{1}{t}$, ta có $x = 2t - 1$; $x \to +\infty \iff t \to +\infty$.

$$L_4 = \lim_{t \to +\infty} \left(1 + \frac{1}{t}\right)^{2t - 1} = \lim_{t \to +\infty} \left[\left(1 + \frac{1}{t}\right)^t\right]^2 \cdot \left(1 + \frac{1}{t}\right)^{-1} = e^2. \quad \square$$

**Lưu ý.** Khi tìm giới hạn dạng $L = \lim_{x \to +\infty} \left(\frac{f(x)}{g(x)}\right)^x$, trong đó $\lim_{x \to +\infty} \frac{f(x)}{g(x)} = 1$, ta làm như sau: sử dụng phép đổi biến số thỏa mãn $\frac{f(x)}{g(x)} = 1 + \frac{1}{t}$; khi đó $x \to +\infty \iff t \to +\infty$; đưa về giới hạn cơ bản $\lim_{t \to +\infty} \left(1 + \frac{1}{t}\right)^t = e$.

#### Thí dụ 5

*Tìm giới hạn $L_5 = \lim_{x \to +\infty} \left(\sqrt[3]{x^3 + 3x^2} - \sqrt{x^2 - x + 1}\right)$.*

**Lời giải.** Ta có

$$L_5 = \lim_{x \to +\infty} \left(\left(\sqrt[3]{x^3 + 3x^2} - x\right) - \left(\sqrt{x^2 - x + 1} - x\right)\right).$$

Xét các giới hạn:

- $A = \lim_{x \to +\infty} \left(\sqrt[3]{x^3 + 3x^2} - x\right) = \lim_{x \to +\infty} \dfrac{3x^2}{\sqrt[3]{(x^3 + 3x^2)^2} + x\sqrt[3]{x^3 + 3x^2} + x^2} = \lim_{x \to +\infty} \dfrac{3}{\sqrt[3]{\left(1 + \frac{3}{x}\right)^2} + \sqrt[3]{1 + \frac{3}{x}} + 1} = 1.$
- $B = \lim_{x \to +\infty} \left(\sqrt{x^2 - x + 1} - x\right) = \lim_{x \to +\infty} \dfrac{-x + 1}{\sqrt{x^2 - x + 1} + x} = \lim_{x \to +\infty} \dfrac{-1 + \frac{1}{x}}{\sqrt{1 - \frac{1}{x} + \frac{1}{x^2}} + 1} = -\dfrac{1}{2}.$

Do đó $L_5 = A - B = \frac{3}{2}$. $\square$

**Lưu ý.** Giả sử $P(x)$ là một đa thức bậc $n$, ta quy ước coi bậc của $\sqrt[m]{P(x)}$ là $\frac{n}{m}$.

1) Để tìm giới hạn $\lim_{x \to +\infty} \frac{f(x)}{g(x)}$, trong đó $f(x), g(x)$ là các đa thức hoặc căn của đa thức, ta viết

$$\lim_{x \to +\infty} \frac{f(x)}{g(x)} = \lim_{x \to +\infty} \frac{\dfrac{f(x)}{x^\alpha}}{\dfrac{g(x)}{x^\alpha}},$$

trong đó $\alpha$ là bậc cao nhất trong $f(x)$ và $g(x)$. Tiếp theo tìm $\lim_{x \to +\infty} \frac{f(x)}{x^\alpha}$ và $\lim_{x \to +\infty} \frac{g(x)}{x^\alpha}$, từ đó suy ra kết quả cần tìm.

2) Để tìm giới hạn $L = \lim_{x \to +\infty} \left(\sqrt[3]{a^3 x^3 + bx^2 + cx + d} - \sqrt{a^2 x^2 + mx + n}\right)$, ta biến đổi như sau:

$$L = \lim_{x \to +\infty} \left(\sqrt[3]{a^3 x^3 + bx^2 + cx + d} - ax\right) - \lim_{x \to +\infty} \left(\sqrt{a^2 x^2 + mx + n} - ax\right),$$

sau đó tính từng giới hạn.

#### Thí dụ 6

*Tìm $m$ để hàm số sau liên tục tại điểm $x = 1$:*

$$y = f(x) = \begin{cases} \dfrac{\sqrt[3]{x - 2} + \sqrt{2x - 1}}{x - 1} & \text{khi } x \neq 1 \\ m & \text{khi } x = 1. \end{cases}$$

**Lời giải.** Xét giới hạn

$$\lim_{x \to 1} f(x) = \lim_{x \to 1} \frac{\sqrt[3]{x - 2} + \sqrt{2x - 1}}{x - 1} = \lim_{x \to 1} \left(\frac{\sqrt[3]{x - 2} + 1}{x - 1} + \frac{\sqrt{2x - 1} - 1}{x - 1}\right) = \frac{4}{3}$$

(vì

$$\lim_{x \to 1} \frac{\sqrt[3]{x - 2} + 1}{x - 1} = \lim_{x \to 1} \frac{x - 1}{(x - 1)\left(\sqrt[3]{(x - 2)^2} - \sqrt[3]{x - 2} + 1\right)} = \frac{1}{3};$$

$$\lim_{x \to 1} \frac{\sqrt{2x - 1} - 1}{x - 1} = \lim_{x \to 1} \frac{2(x - 1)}{(x - 1)(\sqrt{2x - 1} + 1)} = 1).$$

Do đó hàm số liên tục tại điểm $x = 1$ khi và chỉ khi $\lim_{x \to 1} f(x) = f(1) \iff m = \frac{4}{3}$. $\square$

**Lưu ý.** Để tìm giới hạn $L = \lim_{x \to a} \frac{\sqrt[3]{f(x)} - \sqrt{g(x)}}{x - a}$ trong đó $\sqrt[3]{f(a)} = \sqrt{g(a)} = M$, ta viết

$$L = \lim_{x \to a} \left(\frac{\sqrt[3]{f(x)} - M}{x - a} + \frac{M - \sqrt{g(x)}}{x - a}\right).$$

Tìm từng giới hạn $\lim_{x \to a} \frac{\sqrt[3]{f(x)} - M}{x - a}$; $\lim_{x \to a} \frac{M - \sqrt{g(x)}}{x - a}$, rồi suy ra kết quả cần tìm.

#### Thí dụ 7

*Tính đạo hàm hàm số sau tại điểm $x = 0$:*

$$y = f(x) = \begin{cases} \dfrac{e^{\tan x - \sin x} - 1}{x^2} & \text{khi } x \neq 0 \\ 0 & \text{khi } x = 0. \end{cases}$$

**Lời giải.** Xét giới hạn

$$L = \lim_{x \to 0} \frac{f(x) - f(0)}{x - 0} = \lim_{x \to 0} \frac{e^{\tan x - \sin x} - 1}{x^3} = \lim_{x \to 0} \frac{e^{\tan x - \sin x} - 1}{\tan x - \sin x} \cdot \frac{\tan x - \sin x}{x^3} = \frac{1}{2}$$

(vì $\lim_{x \to 0} \frac{e^{\tan x - \sin x} - 1}{\tan x - \sin x} = \lim_{t \to 0} \frac{e^t - 1}{t} = 1$ với $t = \tan x - \sin x$ và

$$\tan x - \sin x = \frac{\sin x(1 - \cos x)}{\cos x} = \frac{\sin^3 x}{\cos x(1 + \cos x)},$$

nên $\lim_{x \to 0} \frac{\tan x - \sin x}{x^3} = \lim_{x \to 0} \left(\frac{\sin x}{x}\right)^3 \cdot \frac{1}{\cos x(1 + \cos x)} = \frac{1}{2}$).

Do đó $f'(0) = \frac{1}{2}$. $\square$

### Bài tự luyện tập

1) Tìm $\lim_{x \to \frac{\pi}{3}} \dfrac{4\cos^2 x - 1}{3x - \pi}$.
2) Tìm $\lim_{x \to +\infty} \left(\dfrac{x + 3}{x - 1}\right)^x$.
3) Tìm $\lim_{x \to +\infty} \left(\sqrt{4x^2 + 3x - 1} - \sqrt[3]{8x^3 - 5x^2 + 3}\right)$.
4) Tìm $\lim_{x \to \frac{\pi}{6}} \dfrac{4\cos^2 x - 3}{6x - \pi}$.
5) Tìm $\lim_{x \to 0} \dfrac{e^x - 1}{\sqrt{x + 1} - 1}$.
6) Tìm $\lim_{x \to 0} \dfrac{\ln(1 + 2x)}{\tan x}$.
7) Tìm $m$ để hàm số sau liên tục tại điểm $x = \frac{\pi}{3}$:

$$y = f(x) = \begin{cases} \dfrac{\tan x - 3\cot x}{3x - \pi} & \text{khi } x \neq \dfrac{\pi}{3} \\ m & \text{khi } x = \dfrac{\pi}{3}. \end{cases}$$

8) Tính đạo hàm hàm số sau tại điểm $x = 0$:

$$y = f(x) = \begin{cases} \dfrac{\ln(\cos 2x)}{\sin x} & \text{khi } x \neq 0 \\ 0 & \text{khi } x = 0. \end{cases}$$
