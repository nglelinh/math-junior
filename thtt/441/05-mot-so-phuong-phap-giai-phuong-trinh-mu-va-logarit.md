---
layout: thtt_article
title: "Một số phương pháp giải phương trình mũ và phương trình lôgarit"
slug: "05-mot-so-phuong-phap-giai-phuong-trinh-mu-va-logarit"
section: "Chuẩn bị thi vào đại học"
author: "Lê Hồ Quý (GV THPT Lê Lợi, Kon Tum)"
issue: 441
month: "03"
year: 2014
magazine_pages: "6–9"
pages: "6–9"
lang: vi
permalink: /thtt/441/05-mot-so-phuong-phap-giai-phuong-trinh-mu-va-logarit/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/441/photos/header-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Trong những năm gần đây, mỗi đề thi tốt nghiệp THPT và tuyển sinh ĐH, CĐ thường có một câu giải PT mũ hoặc PT lôgarit. Nhằm giúp các bạn học sinh thi tốt, bài viết này xin giới thiệu một số phương pháp giải thường gặp để giải hai loại PT trên.

## 1. Phương pháp đưa về cùng cơ số

**Cách giải.** Sử dụng các phép biến đổi tương đương với $0 < a \ne 1$, ta có

- $a^{f(x)} = a^{g(x)} \Leftrightarrow f(x) = g(x)$.
- $\log_a f(x) = \log_a g(x) \Leftrightarrow \begin{cases} f(x) = g(x) \\ f(x) > 0 \text{ (hoặc } g(x) > 0\text{)}. \end{cases}$

**Thí dụ 1.** *Giải phương trình*

$$2^{\frac{1}{\sqrt{x}-1}} \cdot (0{,}5)^{\frac{1}{\sqrt{x}+1}} = 4^{\frac{\sqrt{x}}{x+\sqrt{x}}}.$$

**Lời giải.** ĐK: $0 < x \ne 1$. PT đã cho tương đương với

$$2^{\frac{1}{\sqrt{x}-1}} \cdot 2^{\frac{-1}{\sqrt{x}+1}} = 2^{\frac{2\sqrt{x}}{x+\sqrt{x}}} \Leftrightarrow 2^{\frac{1}{\sqrt{x}-1} - \frac{1}{\sqrt{x}+1}} = 2^{\frac{2}{\sqrt{x}+1}}$$

$$\Leftrightarrow \frac{1}{\sqrt{x}-1} - \frac{1}{\sqrt{x}+1} = \frac{2}{\sqrt{x}+1} \Leftrightarrow \frac{1}{\sqrt{x}-1} = \frac{3}{\sqrt{x}+1} \Leftrightarrow \sqrt{x} + 1 = 3(\sqrt{x} - 1)$$

$$\Leftrightarrow \sqrt{x} = 2 \Leftrightarrow x = 4 \quad (\text{thỏa mãn ĐK}). \ \square$$

**Thí dụ 2** *(Khối D – 2011).* *Giải phương trình*

$$\log_2(8 - x^2) + \log_{\frac{1}{2}}\left(\sqrt{1 + x} + \sqrt{1 - x}\right) - 2 = 0.$$

**Lời giải.** ĐK: $-1 \le x \le 1$. PT đã cho tương đương với

$$\log_2(8 - x^2) - \log_2\left(\sqrt{1 + x} + \sqrt{1 - x}\right) - \log_2 4 = 0$$

$$\Leftrightarrow \log_2(8 - x^2) = \log_2\left[4\left(\sqrt{1 - x} + \sqrt{1 + x}\right)\right] \Leftrightarrow 8 - x^2 = 4\left(\sqrt{1 + x} + \sqrt{1 - x}\right)$$

$$\Leftrightarrow (8 - x^2)^2 = 32\left(1 + \sqrt{1 - x^2}\right). \tag{1}$$

Đặt $t = \sqrt{1 - x^2}$ ($t \ge 0$) $\Rightarrow 1 - x^2 = t^2$. Khi đó, PT (1) trở thành

$$(7 + t^2)^2 = 32(1 + t) \Leftrightarrow t^4 + 14t^2 - 32t + 17 = 0 \Leftrightarrow (t - 1)^2(t^2 + 2t + 17) = 0 \Leftrightarrow t = 1$$

(do $t^2 + 2t + 17 > 0, \forall t \in \mathbb{R}$). Với $t = 1$, ta có $1 - x^2 = 1 \Leftrightarrow x = 0$ (thỏa mãn ĐK). $\square$

## 2. Phương pháp đặt ẩn phụ

### a) Phương trình dạng $m \cdot a^{2f(x)} + n \cdot a^{f(x)} + p = 0$

**Cách giải.** Đặt $t = a^{f(x)}$ với điều kiện $t > 0$. Dẫn đến PT $mt^2 + nt + p = 0$, tìm $t$ suy ra $x$.

**Thí dụ 3.** *Giải phương trình*

$$5 \cdot 2^{\frac{x-1}{\sqrt{x}+1}} + 3 \cdot 2^{\frac{\sqrt{x}+3}{2}} - 17 = 0.$$

**Lời giải.** ĐK: $x \ge 0$. PT đã cho tương đương với

$$5 \cdot 2^{\sqrt{x}-1} + 12 \cdot 2^{\frac{\sqrt{x}-1}{2}} - 17 = 0.$$

Đặt $t = 2^{\frac{\sqrt{x}-1}{2}}$ ($t > 0$), ta được PT:

$$5t^2 + 12t - 17 = 0 \Leftrightarrow t = 1 \text{ hoặc } t = -\frac{17}{5} \text{ (loại)}.$$

Với $t = 1$, ta có $2^{\frac{\sqrt{x}-1}{2}} = 1 \Leftrightarrow \dfrac{\sqrt{x} - 1}{2} = 0 \Leftrightarrow x = 1$ (thỏa mãn ĐK). $\square$

### b) Phương trình dạng $m \log_a^2 f(x) + n \log_a f(x) + p = 0$

**Cách giải.** Đặt $t = \log_a f(x)$. Dẫn đến PT $mt^2 + nt + p = 0$, tìm $t$ suy ra $x$.

**Thí dụ 4.** *Giải phương trình*

$$2\log_4(x^2 - x) + 3\sqrt{\log_4(x - 1)^2} - 2\log_4 x = 4.$$

**Lời giải.** ĐK: $x \ge 2$. PT đã cho tương đương với

$$2\log_4[x(x - 1)] + 3\sqrt{2\log_4(x - 1)} - 2\log_4 x - 4 = 0 \Leftrightarrow 2\log_4(x - 1) + 3\sqrt{2\log_4(x - 1)} - 4 = 0.$$

Đặt $t = \sqrt{2\log_4(x - 1)}$ ($t \ge 0$), ta được PT:

$$t^2 + 3t - 4 = 0 \Leftrightarrow t = 1 \text{ hoặc } t = -4 \text{ (loại)}.$$

Với $t = 1$, ta có $\sqrt{2\log_4(x - 1)} = 1 \Leftrightarrow \log_4(x - 1) = \dfrac{1}{2} \Leftrightarrow x = 3$ (thỏa mãn ĐK). $\square$

**Thí dụ 5.** *Giải phương trình*

$$\log_{3x+7}(4x^2 + 12x + 9) + \log_{2x+3}(6x^2 + 23x + 21) = 4.$$

**Lời giải.** ĐK: $-\dfrac{3}{2} < x \ne -1$. PT đã cho tương đương với

$$\log_{3x+7}(2x + 3)^2 + \log_{2x+3}[(2x + 3)(3x + 7)] = 4 \Leftrightarrow 2\log_{3x+7}(2x + 3) + \log_{2x+3}(3x + 7) - 3 = 0. \tag{2}$$

Do $\log_{3x+7}(2x + 3) \cdot \log_{2x+3}(3x + 7) = 1$, $\forall x \in \left(-\dfrac{3}{2}; +\infty\right) \setminus \{-1\}$ nên nếu đặt $t = \log_{3x+7}(2x + 3)$ ($t \ne 0$) thì $\log_{2x+3}(3x + 7) = \dfrac{1}{t}$. Do đó, PT (2) trở thành

$$2t + \frac{1}{t} - 3 = 0 \Leftrightarrow 2t^2 - 3t + 1 = 0 \Leftrightarrow \left[\begin{array}{l} t = 1 \\ t = \dfrac{1}{2}. \end{array}\right.$$

- $t = 1 \Leftrightarrow \log_{3x+7}(2x + 3) = 1 \Leftrightarrow 2x + 3 = 3x + 7 \Leftrightarrow x = -4$ (loại).
- $t = \dfrac{1}{2} \Leftrightarrow \log_{3x+7}(2x + 3) = \dfrac{1}{2} \Leftrightarrow (2x + 3)^2 = 3x + 7 \Leftrightarrow 4x^2 + 9x + 2 = 0 \Leftrightarrow x = -\dfrac{1}{4}$ (thỏa mãn ĐK) hoặc $x = -2$ (loại).

Vậy PT đã cho có một nghiệm $x = -\dfrac{1}{4}$. $\square$

**Nhận xét.** Nếu trong PT có các số hạng $\log_{f(x)} g(x)$ và $\log_{g(x)} f(x)$ thì ta có điều kiện tương ứng là $0 < f(x) \ne 1$, $0 < g(x) \ne 1$. Lúc đó, nếu đặt $t = \log_{f(x)} g(x)$ thì $\log_{g(x)} f(x) = \dfrac{1}{t}$.

### c) Phương trình dạng $m \cdot a^{2f(x)} + n \cdot (ab)^{f(x)} + p \cdot b^{2f(x)} = 0$ (hoặc $m a^{3f(x)} + n a^{2f(x)}b^{f(x)} + p a^{f(x)}b^{2f(x)} + q b^{3f(x)} = 0$)

**Cách giải.** Chia hai vế cho $b^{2f(x)}$ (hoặc $b^{3f(x)}$), rồi đặt $t = \left(\dfrac{a}{b}\right)^{f(x)}$ ($t > 0$).

**Thí dụ 6** *(Khối A – 2006).* *Giải phương trình*

$$3 \cdot 8^x + 4 \cdot 12^x - 18^x - 2 \cdot 27^x = 0.$$

**Lời giải.** Chia hai vế của PT cho $27^x$, ta được

$$3 \cdot \left(\frac{2}{3}\right)^{3x} + 4 \cdot \left(\frac{2}{3}\right)^{2x} - \left(\frac{2}{3}\right)^x - 2 = 0.$$

Đặt $t = \left(\dfrac{2}{3}\right)^x$ ($t > 0$), ta được PT:

$$3t^3 + 4t^2 - t - 2 = 0 \Leftrightarrow (t + 1)^2(3t - 2) = 0 \Leftrightarrow t = \frac{2}{3} \quad (\text{do } t > 0).$$

Với $t = \dfrac{2}{3}$ thì $\left(\dfrac{2}{3}\right)^x = \dfrac{2}{3} \Leftrightarrow x = 1$. $\square$

### d) Phương trình dạng $m \cdot a^{f(x)} + n \cdot b^{f(x)} + p = 0$, với $a \cdot b = 1$

**Cách giải.** Giả sử $a > 1$, ta đặt $t = a^{f(x)}$ ($t > 0$), khi đó $b^{f(x)} = \dfrac{1}{t}$.

**Thí dụ 7.** *Giải phương trình*

$$(3 + \sqrt{5})^x + 16 \cdot (3 - \sqrt{5})^x = 2^{x+3}.$$

**Lời giải.** Chia hai vế của PT cho $2^x$, ta được

$$\left(\frac{3 + \sqrt{5}}{2}\right)^x + 16 \cdot \left(\frac{3 - \sqrt{5}}{2}\right)^x = 8. \tag{3}$$

Để ý rằng $\dfrac{3 + \sqrt{5}}{2} \cdot \dfrac{3 - \sqrt{5}}{2} = 1$, nên nếu đặt $t = \left(\dfrac{3 + \sqrt{5}}{2}\right)^x$ ($t > 0$) thì $\left(\dfrac{3 - \sqrt{5}}{2}\right)^x = \dfrac{1}{t}$. Khi đó, PT (3) trở thành

$$t + \frac{16}{t} = 8 \Leftrightarrow t^2 - 8t + 16 = 0 \Leftrightarrow t = 4.$$

Với $t = 4$ thì $\left(\dfrac{3 + \sqrt{5}}{2}\right)^x = 4 \Leftrightarrow x = \log_{\frac{3+\sqrt{5}}{2}} 4$.

## 3. Phương pháp lôgarit hóa, mũ hóa

### a) Phương trình dạng $a^{f(x)} b^{g(x)} = c$, với $a, b, c > 0$

**Cách giải.** Ta có thể lôgarit hai vế với cơ số $a$ đưa về PT dạng $f(x) + g(x) \cdot \log_a b = \log_a c$.

**Thí dụ 8.** *Giải phương trình* $3^{x-2} \cdot 5^{x-1} \cdot 7^x = 245$.

**Lời giải.** Do hai vế của PT đã cho đều dương nên lấy lôgarit cơ số $3$ hai vế, ta được

$$\log_3\left(3^{x-2} 5^{x-1} 7^x\right) = \log_3(7^2 \cdot 5) \Leftrightarrow x - 2 + (x - 1)\log_3 5 + x\log_3 7 = 2\log_3 7 + \log_3 5$$

$$\Leftrightarrow (x - 2)\log_3 105 = 0 \Leftrightarrow x = 2. \ \square$$

### b) Phương trình dạng $a^{\log_b(x+c)} = x$

**Cách giải.** Đặt $t = \log_b(x + c) \Rightarrow x = b^t - c$.

**Thí dụ 9.** *Giải phương trình* $3^{\log_2 x} + x = 2$.

**Lời giải.** ĐK: $x > 0$. Đặt $t = \log_2 x \Rightarrow x = 2^t$, ta được PT mũ theo ẩn $t$: $3^t + 2^t = 2$. Đặt $f(t) = 3^t + 2^t \Rightarrow f'(t) = 3^t \ln 3 + 2^t \ln 2 > 0, \forall t \in \mathbb{R} \Rightarrow f(t)$ là hàm đồng biến. Mặt khác, ta có $f(0) = 2$. Do đó, PT $f(t) = 2$ có nghiệm duy nhất $t = 0$. Suy ra $\log_2 x = 0 \Rightarrow x = 1$. $\square$

## 4. Phương pháp đưa về phương trình tích

**Cách giải.** Khi gặp PT dạng $m \cdot f(x) + n \cdot g(x) = mn + f(x) \cdot g(x)$, ta thường biến đổi đưa về PT dạng $[f(x) - n][g(x) - m] = 0$.

**Thí dụ 10** *(Khối D – 2010).* *Giải phương trình*

$$4^{2x+\sqrt{x+2}} + 2^{x^3} = 4^{2+\sqrt{x+2}} + 2^{x^3+4x-4}.$$

**Lời giải.** ĐK: $x \ge -2$. PT đã cho tương đương với

$$4^{2+\sqrt{x+2}}\left(2^{4x-4} - 1\right) - 2^{x^3}\left(2^{4x-4} - 1\right) = 0 \Leftrightarrow \left(2^{4x-4} - 1\right)\left(4^{2+\sqrt{x+2}} - 2^{x^3}\right) = 0.$$

- $2^{4x-4} = 1 \Leftrightarrow 4x - 4 = 0 \Leftrightarrow x = 1$ (thỏa mãn ĐK).
- $4^{2+\sqrt{x+2}} = 2^{x^3} \Leftrightarrow 2\sqrt{x + 2} = x^3 - 4$. (4)

Để ý rằng $x \ge \sqrt[3]{4}$. Xét hàm số $f(x) = 2\sqrt{x + 2} - x^3 + 4$ trên $\left[\sqrt[3]{4}; +\infty\right)$. Ta có

$$f'(x) = \frac{1}{\sqrt{x + 2}} - 3x^2 < 0, \quad \forall x \in \left[\sqrt[3]{4}; +\infty\right) \Rightarrow f(x) \text{ nghịch biến trên } \left[\sqrt[3]{4}; +\infty\right).$$

Mặt khác, ta có $f(2) = 0$, do đó PT (4) có nghiệm duy nhất $x = 2$ (thỏa mãn ĐK). Vậy PT đã cho có hai nghiệm $x = 1$; $x = 2$. $\square$

**Thí dụ 11.** *Giải phương trình*

$$2\log_9^2 x = \log_3 x \cdot \log_3(\sqrt{2x + 1} - 1).$$

**Lời giải.** ĐK: $x > 0$. PT đã cho tương đương với

$$\log_3^2 x = 2\log_3 x \cdot \log_3(\sqrt{2x + 1} - 1) \Leftrightarrow \log_3 x\left[\log_3 x - 2\log_3(\sqrt{2x + 1} - 1)\right] = 0.$$

- $\log_3 x = 0 \Leftrightarrow x = 1$ (thỏa mãn ĐK).
- $\log_3 x = 2\log_3(\sqrt{2x + 1} - 1) \Leftrightarrow \log_3 x = \log_3(\sqrt{2x + 1} - 1)^2 \Leftrightarrow x = (\sqrt{2x + 1} - 1)^2 \Leftrightarrow 2\sqrt{2x + 1} = x + 2 \Leftrightarrow x^2 - 4x = 0 \Leftrightarrow x = 4$ (do $x > 0$).

Vậy PT đã cho có hai nghiệm $x = 1$; $x = 4$. $\square$

## 5. Phương pháp sử dụng tính đơn điệu của hàm số

### a) Phương trình đưa được về phương trình dạng $f(u) = f(v)$

**Cách giải.** Sử dụng tính chất: Cho hàm số $y = f(x)$ đơn điệu trên tập $D$. Khi đó $f(u) = f(v) \Leftrightarrow u = v$, với mọi $u, v \in D$.

**Thí dụ 12.** *Giải phương trình*

$$2^{x^2-x} + 9^{3-2x} + x^2 + 6 = 4^{2x-3} + 3^{x-x^2} + 5x.$$

**Lời giải.** PT đã cho tương đương với

$$2^{x^2-x} + 3^{6-4x} + x^2 + 6 = 2^{4x-6} + 3^{x-x^2} + 5x$$

$$\Leftrightarrow 2^{x^2-x} + x^2 - x - 3^{x-x^2} = 2^{4x-6} + 4x - 6 - 3^{6-4x}. \tag{5}$$

Xét hàm số $f(t) = 2^t + t - 3^{-t}$, ta có $f'(t) = 2^t \ln 2 + 1 + 3^{-t} \ln 3 > 0, \forall t \in \mathbb{R}$ nên $f(t)$ là hàm số đồng biến trên $\mathbb{R}$. Từ (5), ta có

$$f(x^2 - x) = f(4x - 6) \Leftrightarrow x^2 - x = 4x - 6 \Leftrightarrow x^2 - 5x + 6 = 0 \Leftrightarrow x = 2 \text{ hoặc } x = 3. \ \square$$

### b) Phương trình dạng $\log_a f(x) = \log_b g(x)$, với $a \ne b$, $0 < a, b \ne 1$

**Cách giải.** Đặt $\log_a f(x) = \log_b g(x) = t \Rightarrow \begin{cases} f(x) = a^t \\ g(x) = b^t. \end{cases}$ Từ quan hệ của $f(x)$ và $g(x)$, ta suy ra PT đối với $a^t, b^t$.

**Thí dụ 13.** *Giải phương trình* $2\log_6(\sqrt{x} + \sqrt[4]{x}) = \log_4 x$.

**Lời giải.** ĐK: $x > 0$. PT đã cho tương đương với

$$\log_6(\sqrt{x} + \sqrt[4]{x}) = \frac{1}{2}\log_4 x \Leftrightarrow \log_6(\sqrt{x} + \sqrt[4]{x}) = \log_4 \sqrt{x}.$$

Đặt $\log_6(\sqrt{x} + \sqrt[4]{x}) = \log_4 \sqrt{x} = t \Leftrightarrow \begin{cases} \sqrt{x} + \sqrt[4]{x} = 6^t \\ \sqrt{x} = 4^t \end{cases} \Rightarrow 4^t + \sqrt{4^t} = 6^t$

$$\Leftrightarrow 4^t + 2^t = 6^t \Leftrightarrow \left(\frac{2}{3}\right)^t + \left(\frac{1}{3}\right)^t = 1. \tag{6}$$

Xét hàm số $f(t) = \left(\dfrac{2}{3}\right)^t + \left(\dfrac{1}{3}\right)^t$, ta có $f'(t) = \left(\dfrac{2}{3}\right)^t \ln\dfrac{2}{3} + \left(\dfrac{1}{3}\right)^t \ln\dfrac{1}{3} < 0, \forall t \in \mathbb{R}$ nên $f(t)$ là hàm nghịch biến trên $\mathbb{R}$. Lại có $f(1) = 1$, suy ra PT (6) có nghiệm duy nhất $t = 1$. Lúc đó, ta có $\sqrt{x} = 4 \Leftrightarrow x = 16$ (thỏa mãn ĐK). $\square$

## 6. Phương pháp đánh giá

**Cách giải.** Đôi khi để giải PT mũ, lôgarit dạng $f(x) = g(x)$, ta có thể sử dụng bất đẳng thức để đánh giá $f(x) \le c \le g(x)$, với $c \in \mathbb{R}$. Khi đó $f(x) = g(x) \Leftrightarrow \begin{cases} f(x) = c \\ g(x) = c. \end{cases}$

**Thí dụ 14.** *Giải phương trình* $1 - 4^x + 2^{x+1} = 2^x + 2^{-x}$.

**Lời giải.** PT đã cho tương đương với

$$2 - (4^x - 2 \cdot 2^x + 1) = 2^x + 2^{-x} \Leftrightarrow 2 - (2^x - 1)^2 = 2^x + 2^{-x}. \tag{7}$$

Áp dụng BĐT Cauchy, ta có $2^x + 2^{-x} \ge 2\sqrt{2^x \cdot 2^{-x}} = 2$. Mặt khác, ta có $2 - (2^x - 1)^2 \le 2, \forall x \in \mathbb{R}$. Do đó

$$(7) \Leftrightarrow \begin{cases} 2 - (2^x - 1)^2 = 2 \\ 2^x + 2^{-x} = 2 \end{cases} \Leftrightarrow \begin{cases} 2^x - 1 = 0 \\ 2^x = 2^{-x} \end{cases} \Leftrightarrow x = 0. \ \square$$

**Thí dụ 15.** *Giải phương trình* $\log_3(x^2 + x + 1) - \log_3 x = 2x - x^2$.

**Lời giải.** ĐK: $x > 0$. PT đã cho tương đương với

$$\log_3\left(1 + x + \frac{1}{x}\right) = 1 - (x - 1)^2. \tag{8}$$

Với ĐK trên, theo BĐT Cauchy, ta có

$$\log_3\left(1 + x + \frac{1}{x}\right) \ge \log_3\left(1 + 2\sqrt{x \cdot \frac{1}{x}}\right) = \log_3 3 = 1.$$

Mặt khác, ta có $1 - (x - 1)^2 \le 1, \forall x > 0$. Do vậy

$$(8) \Leftrightarrow \begin{cases} 1 - (x - 1)^2 = 1 \\ \log_3\left(1 + x + \dfrac{1}{x}\right) = 1 \end{cases} \Leftrightarrow \begin{cases} x - 1 = 0 \\ x = \dfrac{1}{x} \end{cases} \Leftrightarrow x = 1. \ \square$$

## Bài tập

Giải các phương trình sau:

a) $9^x \left(\dfrac{1}{3}\right)^{2-3x} = \sqrt{27^x \sqrt[3]{81^{x+3}}}$;

b) $\log_4(x + 1)^2 + 2 = \log_{\sqrt{2}} \sqrt{4 - x} + \log_8(x + 4)^3$;

c) $27^x + 3 \cdot 45^x - 5 \cdot 75^x + 125^x = 0$;

d) $\log_{2x-1}(2x^2 + x - 1) + \log_{x+1}(2x - 1)^2 = 4$ *(Khối A – 2008)*;

e) $3^{x^2-2} \cdot 4^{\frac{2x-3}{x}} = 18$;

f) $2^{\log_3(x+5)} = x + 4$;

g) $2^{x^2+x} - 4 \cdot 2^{x^2-x} - 2^{2x} + 4 = 0$;

h) $2\log_4^2 x = \log_2 x \cdot \log_2(\sqrt{2x + 1} - 1)$;

k) $2^{x-1} - 2^{x^2-x} = (x - 1)^2$;

l) $3x^2 - 2^{\log_2 x^3 + 1} = \log_2(x^2 + 1) - \log_2 x$.
