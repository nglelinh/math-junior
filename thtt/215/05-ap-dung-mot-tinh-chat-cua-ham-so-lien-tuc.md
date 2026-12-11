---
layout: thtt_article
title: "Áp dụng một tính chất của hàm số liên tục"
slug: "05-ap-dung-mot-tinh-chat-cua-ham-so-lien-tuc"
section: "Phương pháp giải toán"
author: "Nguyễn Phú Lộc (Cần Thơ)"
issue: 215
month: "5"
year: 1995
magazine_pages: "15"
pages: "15"
lang: vi
permalink: /thtt/215/05-ap-dung-mot-tinh-chat-cua-ham-so-lien-tuc/
---

Trong bài báo này, chúng tôi nhấn mạnh đến một tính chất của hàm số liên tục với việc ứng dụng tính chất này vào giải vài bài toán.

## 1. Tính chất

Nếu hàm số $f$ liên tục trên đoạn $[a, b]$ và phương trình $f(x) = 0$ vô nghiệm trên đoạn $[a, b]$ thì $f(x) > 0$ với $\forall x \in [a, b]$ hay $f(x) < 0$ với $\forall x \in [a, b]$.

**Chứng minh:** Giả sử tồn tại $x_1, x_2$ thuộc đoạn $[a, b]$ với $x_1 < x_2$ và $f(x_1) \cdot f(x_2) \le 0$. Vì $f$ liên tục trên đoạn $[x_1, x_2]$ nên $\exists c \in [x_1, x_2]$ sao cho $f(c) = 0$; mâu thuẫn vì $f(x) = 0$ vô nghiệm trên đoạn $[a, b]$. Vậy $f(x) > 0\;\forall x \in [a, b]$ hay $f(x) < 0\;\forall x \in [a, b]$.

## 2. Áp dụng

### Bài toán 1
Khảo sát sự biến thiên của hàm số $f(x) = \sqrt{x - 4} + \sqrt{9 - x}$.

**Giải:** Miền xác định: $[4, 9]$.
$$f'(x) = \frac{1}{2\sqrt{x - 4}} - \frac{1}{2\sqrt{9 - x}} = \frac{\sqrt{9 - x} - \sqrt{x - 4}}{2\sqrt{x - 4} \cdot \sqrt{9 - x}}.$$
$$f'(x) = 0 \iff x = \frac{13}{2}.$$
Ta có:
$$f'(5) = \frac{1}{2} - \frac{1}{4} = \frac{1}{4} > 0, \qquad f'(8) = \frac{1}{4} - \frac{1}{2} = -\frac{1}{4} < 0$$
và vì hàm số $f'(x)$ liên tục trên các khoảng $\left(4;\, \dfrac{13}{2}\right)$ và $\left(\dfrac{13}{2};\, 9\right)$ nên ta có bảng biến thiên như sau *(với $f\!\left(\dfrac{13}{2}\right) = 2\sqrt{\dfrac{5}{2}} = \sqrt{10}$)*:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/215/figures/fig-09-bbt-ham-lien-tuc.svg' | relative_url }}" alt="Bảng biến thiên của hàm số f(x) = sqrt(x-4) + sqrt(9-x) trên đoạn [4, 9]">
  <figcaption>Bảng biến thiên của hàm số $f(x) = \sqrt{x - 4} + \sqrt{9 - x}$</figcaption>
</figure>

### Bài toán 2
Cho biết $2b + 3c = 0$. Chứng minh rằng phương trình $a\cos 2x + b\cos x + c = 0$ luôn có nghiệm thuộc khoảng $\left(0,\, \dfrac{\pi}{2}\right)$.

**Giải:** Ta có:
$$a\cos 2x + b\cos x + c = 0 \iff a(2\cos^2 x - 1) + b\cos x + c = 0 \iff 2a\cos^2 x + b\cos x + c - a = 0.$$
Đặt $X = \cos x$, với $0 < X < 1$, ta có:
$$2aX^2 + bX + c - a = 0 \qquad (1)$$

Xét hàm số $f(X) = a\dfrac{X^4}{2} + \dfrac{bX^3}{3} + (c - a)\dfrac{X^2}{2}$. Ta có:
$$f'(X) = 2aX^3 + bX^2 + (c - a)X = X(2aX^2 + bX + c - a).$$

Giả sử $(1)$ vô nghiệm trong khoảng $(0, 1)$. Vì hàm $g(X) = 2aX^2 + bX + c - a$ liên tục trong khoảng $(0, 1)$ nên $g(X) > 0\;\forall X \in (0, 1)$ hay $g(X) < 0\;\forall X \in (0, 1)$.

- Nếu $g(X) > 0\;\forall X \in (0, 1)$, thì $f'(X) > 0\;\forall X \in (0, 1) \Rightarrow$ hàm $f$ tăng trong $(0, 1)$, nhưng $f$ liên tục trên đoạn $[0, 1]$ nên:
  $$f(0) = 0 < f(1) = \frac{b}{3} + \frac{c}{2} = \frac{2b + 3c}{6} = 0 \quad (\text{vô lí}).$$
- Nếu $g(X) < 0\;\forall X \in (0, 1)$, lập luận tương tự như trên ta có $f(0) > f(1)$ hay $0 > 0$ (vô lí).

Vậy $(1)$ phải có nghiệm thuộc khoảng $(0, 1)$, hay phương trình $a\cos 2x + b\cos x + c = 0$ có nghiệm thuộc khoảng $\left(0,\, \dfrac{\pi}{2}\right)$.

### Bài toán 3 *(Trích Đề 51 – Bộ đề tuyển sinh)*
Cho tam thức bậc hai $f(x) = ax^2 + bx + c$ ($a \ne 0$). Biết rằng phương trình $f(x) = x$ không có nghiệm, hãy chứng minh rằng phương trình
$$a\bigl(f(x)\bigr)^2 + b\bigl(f(x)\bigr) + c = x$$
không có nghiệm. *(Bạn đọc tự tìm lời giải)*
