---
layout: thtt_article
title: "Tìm giới hạn của dãy số (kỳ 2)"
slug: "09-tim-gioi-han-cua-day-so-ky-2"
section: "Phương pháp giải toán"
author: "Trần Xuân Đáng (5/7/136 Phan Đình Phùng, TP. Nam Định)"
issue: 574
month: 4
year: 2025
magazine_pages: "36–42"
lang: vi
permalink: /thtt/574/09-tim-gioi-han-cua-day-so-ky-2/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

*(Kỳ 2)*

### II. PHẦN THỨ HAI. ỨNG DỤNG CỦA DÃY SỐ

**Bài toán 14 (Đề thi chọn học sinh giỏi Quốc gia năm 2001, Bảng A).** *Cho hàm số $g(x) = \dfrac{2x}{1 + x^2}$. Hãy tìm tất cả các hàm số $f(x)$ xác định, liên tục trên khoảng $(-1; 1)$ và thỏa mãn hệ thức*
$$(1 - x^2)f(g(x)) = (1 + x^2)^2 f(x) \quad \text{với mọi } x \in (-1; 1).$$

Sau đây là lời giải bài toán 14 của tác giả bài viết này (lời giải này khác với đáp án của Ban chấm thi).

**Cách tiếp cận lời giải:** Hàm $f(x)$ thỏa mãn $f(x) = \dfrac{1}{1 - x^2}, \forall x \in (-1; 1)$ thỏa mãn đề bài.
Xét hàm số $h: (-1; 1) \to \mathbb{R}$ sao cho:
$$h(x) = (1 - x^2)f(x), \quad \forall x \in (-1; 1).$$
Suy ra $h(g(x)) = h(x), \forall x \in (-1; 1)$.

Một tình huống xảy ra khi xét dãy $(u_n)$ được xác định bởi $u_1 = x$ ($0 < x < 1$); $u_{n+1} = g(u_n), \forall n \in \mathbb{N}^*$ là $\displaystyle\lim_{n \to +\infty} u_n = 1$, nhưng $1$ không thuộc tập xác định của hàm số $g(x)$.

Chúng ta xét dãy $(u_n)$ ($n \in \mathbb{N}^*$) được xác định bởi
$$u_1 = x \in (0; 1), \quad u_{n+1} = \frac{1 - \sqrt{1 - u_n^2}}{u_n}, \quad \forall n \in \mathbb{N}^*.$$
Bằng phương pháp quy nạp ta chứng minh được $0 < u_n < 1, \forall n \in \mathbb{N}^*$. Từ đó suy ra:
$$u_{n+1} < u_n, \quad \forall n \in \mathbb{N}^*.$$
Suy ra dãy $(u_n)$ có giới hạn hữu hạn khi $n \to +\infty$ và $\displaystyle\lim_{n \to +\infty} u_n = 0$. Ta có $u_n = g(u_{n+1})$. Suy ra:
$$h(u_{n+1}) = h(g(u_{n+1})) = h(u_n).$$
Vì $h(x)$ là hàm liên tục trên $(-1; 1)$ nên $h(x) = h(u_1) = h(0)$.
Tương tự $h(x) = h(0), \forall x \in (-1; 0)$.
Vậy $h(x) = c$ ($c$ là hằng số). Suy ra:
$$f(x) = \frac{c}{1 - x^2}, \quad \forall x \in (-1; 1).$$
Thử lại ta thấy hàm số $f: (-1; 1) \to \mathbb{R}$ sao cho $f(x) = \dfrac{c}{1 - x^2}, \forall x \in (-1; 1)$ ($c$ là hằng số) thỏa mãn đề bài.

---

### III. PHẦN THỨ BA. MỘT SỐ CHUYÊN ĐỀ VỀ DÃY SỐ *(được viết bởi tác giả bài viết này)*

#### CHUYÊN ĐỀ 1. Về một bài toán tìm giới hạn của dãy số trong kì thi chọn học sinh giỏi Quốc gia năm 2005

Trong kì thi chọn học sinh giỏi Quốc gia năm 2005 có bài toán sau:

**Bài toán 15.** *Xét dãy số thực $(x_n)$ ($n = 1, 2, \dots$) được xác định bởi $x_1 = a$ và $x_{n+1} = 3x_n^3 - 7x_n^2 + 5x_n$ với mọi $n = 1, 2, \dots$ trong đó $a$ là một số thực. Hãy xác định tất cả các giá trị của $a$ để dãy số $(x_n)$ có giới hạn hữu hạn khi $n \to +\infty$. Hãy tìm giới hạn của dãy số $(x_n)$ trong các trường hợp đó.*

Sau đây là lời giải bài toán 15 của tác giả bài viết này (lời giải này khác với đáp án của Ban chấm thi).

Giả sử $\displaystyle\lim_{n \to +\infty} x_n = b$ ($b \in \mathbb{R}$)
$$\Rightarrow b = 3b^3 - 7b^2 + 5b \Rightarrow 3b^3 - 7b^2 + 4b = 0 \Rightarrow b \in \left\{0; 1; \frac{4}{3}\right\}.$$
Xét hàm $f(x) = 3x^3 - 7x^2 + 5x$ có:
$$f'(x) = 9x^2 - 14x + 5 = 0 \Leftrightarrow \left[\begin{aligned} &x = 1 \\ &x = \frac{5}{9} \end{aligned}\right..$$
Ta có bảng biến thiên của hàm số $f(x)$ như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art09-fig01.svg' | relative_url }}" alt="Bảng biến thiên hàm số f(x) = 3x^3 - 7x^2 + 5x">
</figure>

$$\left(f(1) = 1, \; f\left(\frac{4}{3}\right) = \frac{4}{3}, \; f(0) = 0, \; f\left(\frac{5}{9}\right) = \frac{275}{243}\right).$$

- **TH1:** $a = 0 \Rightarrow x_n = 0, \forall n \in \mathbb{N}^* \Rightarrow \displaystyle\lim_{n \to +\infty} x_n = 0$.
- **TH2:** $a = 1 \Rightarrow x_n = 1, \forall n \in \mathbb{N}^* \Rightarrow \displaystyle\lim_{n \to +\infty} x_n = 1$.
- **TH3:** $a = \dfrac{4}{3} \Rightarrow x_n = \dfrac{4}{3}, \forall n \in \mathbb{N}^* \Rightarrow \displaystyle\lim_{n \to +\infty} x_n = \dfrac{4}{3}$.
- **TH4:** $a > \dfrac{4}{3} \Rightarrow x_n > \dfrac{4}{3}, \forall n \in \mathbb{N}^*$
  $$\Rightarrow x_{n+1} - x_n = x_n(x_n - 1)(3x_n - 4) > 0, \quad \forall n \in \mathbb{N}^*.$$
  Suy ra dãy $(x_n)$ tăng. Giả sử tồn tại $\displaystyle\lim_{n \to +\infty} x_n = b$ ($b \in \mathbb{R}$) $\Rightarrow b > x_1 \Rightarrow b > \dfrac{4}{3}$.
  Mặt khác $b \in \left\{0; 1; \dfrac{4}{3}\right\}$. Đó là điều vô lý. Vậy dãy $(x_n)$ không có giới hạn hữu hạn khi $n \to +\infty$.
- **TH5:** $a < 0 \Rightarrow x_n < 0, \forall n \in \mathbb{N}^* \Rightarrow x_{n+1} - x_n < 0, \forall n \in \mathbb{N}^* \Rightarrow x_{n+1} < x_n, \forall n \in \mathbb{N}^* \Rightarrow$ dãy $(x_n)$ là dãy giảm.
  Giả sử tồn tại $\displaystyle\lim_{n \to +\infty} x_n = b$ ($b \in \mathbb{R}$) $\Rightarrow b < x_1 < 0$. Đó là điều vô lý vì $b \in \left\{0; 1; \dfrac{4}{3}\right\}$.
- **TH6:** $1 < a < \dfrac{4}{3}$. Khi đó $x_n \in \left(1; \dfrac{4}{3}\right), \forall n \in \mathbb{N}^*$ và $x_{n+1} - x_n < 0, \forall n \in \mathbb{N}^* \Rightarrow$ dãy $(x_n)$ là dãy giảm
  $$\Rightarrow \exists \lim_{n \to +\infty} x_n = b \left(1 \le b < \frac{4}{3}\right) \Rightarrow b = 1.$$
- **TH7:** $0 < a < 1 \Rightarrow x_n \in \left(0; \dfrac{4}{3}\right), \forall n \in \mathbb{N}^*$.
  - Nếu $\exists n_0 \in \mathbb{N}^*$ sao cho $x_{n_0} > 1$. Suy ra: $\displaystyle\lim_{n \to +\infty} x_n = 1$.
  - Nếu $0 < x_n \le 1, \forall n \in \mathbb{N}^* \Rightarrow x_{n+1} \ge x_n, \forall n \ge 1 \Rightarrow \exists \displaystyle\lim_{n \to +\infty} x_n = b$ ($0 < b \le 1$) $\Rightarrow b = 1$.

Tóm lại, dãy $(x_n)$ là dãy hội tụ khi và chỉ khi $a \in \left[0; \dfrac{4}{3}\right]$, và khi đó:
- $\displaystyle\lim_{n \to +\infty} x_n = 0$ nếu $a = 0$.
- $\displaystyle\lim_{n \to +\infty} x_n = \frac{4}{3}$ nếu $a = \dfrac{4}{3}$.
- $\displaystyle\lim_{n \to +\infty} x_n = 1$ nếu $a \in \left(0; \dfrac{4}{3}\right)$.

---

#### CHUYÊN ĐỀ 2. Về một bài toán tìm giới hạn của dãy số trong kì thi chọn đội tuyển Việt Nam dự thi Olympic Toán Quốc tế năm 1993

Trong kì thi chọn đội tuyển Việt Nam dự thi Olympic Toán Quốc tế năm 1993 có bài toán sau:

**Bài toán 16.** *Dãy số $(a_n)$ được xác định bởi $a_1 = 1$, $a_{n+1} = a_n + \dfrac{1}{\sqrt{a_n}}$ ($n \ge 1$). Hãy xác định tất cả các số thực $\alpha$ sao cho dãy $(u_n)$ được xác định bởi $u_n = \dfrac{a_n^\alpha}{n}$ ($n \ge 1$) có giới hạn hữu hạn khác $0$ khi $n \to +\infty$.*

**Lời giải.** Ta có: $a_2 = 2$, $a_{n+1} = a_n + \dfrac{1}{\sqrt{a_n}}$
$$\Rightarrow a_{n+1}^3 = a_n^3 + 3 + 3a_n\sqrt{a_n} + \frac{1}{a_n\sqrt{a_n}} > a_n^3 + 3a_n\sqrt{a_n} + \frac{9}{4}$$
$$\Rightarrow \sqrt{a_{n+1}^3} > \sqrt{a_n^3} + \frac{3}{2} \Rightarrow a_n^{\frac{3}{2}} > \frac{3}{2}(n - 1), \quad \forall n \ge 2.$$
Với $k \ge 1$, ta có $\dfrac{1}{\sqrt[3]{k}} < \dfrac{3}{2}\left(\sqrt[3]{k^2} - \sqrt[3]{(k - 1)^2}\right)$.
Suy ra: $\displaystyle\sum_{k=1}^{n-1} \frac{1}{\sqrt[3]{k}} < \frac{3}{2}\sqrt[3]{(n - 1)^2}$.
Với $n \ge 3$, ta có:
$$a_{n+1} = 2 + \sum_{k=2}^n \frac{1}{\sqrt{a_k}} < 2 + \sqrt[3]{\left(\frac{3}{2}\right)^2}(n - 1)^{\frac{2}{3}}$$
$$\Rightarrow \lim_{n \to +\infty}\frac{a_n}{n^{\frac{2}{3}}} = \left(\frac{3}{2}\right)^{\frac{2}{3}} \Rightarrow \lim_{n \to +\infty}\frac{a_n^{\frac{3}{2}}}{n} = \frac{3}{2}.$$
- Nếu $\alpha > \dfrac{3}{2}$ thì $\displaystyle\lim_{n \to +\infty}\frac{a_n^\alpha}{n} = \lim_{n \to +\infty}\left(\frac{a_n^{\frac{3}{2}}}{n} a_n^{\alpha - \frac{3}{2}}\right) = +\infty$.
- Nếu $\alpha < \dfrac{3}{2}$ thì $\displaystyle\lim_{n \to +\infty}\frac{a_n^\alpha}{n} = 0$.

Sử dụng định lí Stolz chúng ta có thể giải được bài toán 16: Ta chứng minh $\displaystyle\lim_{n \to +\infty}\frac{a_n^{\frac{3}{2}}}{n} = \frac{3}{2}$.
Thật vậy ta có $\displaystyle\lim_{n \to +\infty} a_n = +\infty$. Xét hai dãy $(x_n)$ và $(y_n)$ được xác định bởi $x_n = a_n^{\frac{3}{2}}$ và $y_n = n$ ($n \in \mathbb{N}^*$). Ta có: $y_{n+1} > y_n > 0, \forall n \in \mathbb{N}^*$, $\displaystyle\lim_{n \to +\infty} y_n = +\infty$ và
$$\begin{aligned}
\lim_{n \to +\infty}\frac{x_{n+1} - x_n}{y_{n+1} - y_n} &= \lim_{n \to +\infty}\left(a_{n+1}^{\frac{3}{2}} - a_n^{\frac{3}{2}}\right) = \lim_{n \to +\infty}\frac{a_{n+1}^3 - a_n^3}{a_{n+1}^{\frac{3}{2}} + a_n^{\frac{3}{2}}} \\
&= \lim_{n \to +\infty}\frac{(a_{n+1} - a_n)(a_{n+1}^2 + a_n^2 + a_n a_{n+1})}{a_{n+1}^{\frac{3}{2}} + a_n^{\frac{3}{2}}} \\
&= \lim_{n \to +\infty}\frac{\dfrac{1}{\sqrt{a_n}}(a_n^2 + a_{n+1}^2 + a_n a_{n+1})}{a_{n+1}^{\frac{3}{2}} + a_n^{\frac{3}{2}}} = \frac{3}{2} \quad \left(\text{vì } \lim_{n \to +\infty}\frac{a_{n+1}}{a_n} = 1\right).
\end{aligned}$$

*Bài toán sau là bài toán tổng quát của bài toán 16:*

**Bài toán 17.** *Cho các số thực dương $r, a$. Xét dãy số $(x_n)$ được xác định bởi $x_1 = a$, $x_{n+1} = x_n + \dfrac{1}{x_n^r}$ ($n \ge 1$). Chứng minh rằng tồn tại các hằng số $\alpha, A$ sao cho $\displaystyle\lim_{n \to +\infty}\frac{x_n^\alpha}{n} = A$.*

**Lời giải.** Ta chứng minh
$$x_n > \left[(r + 1)(n - 1)\right]^{\frac{1}{r + 1}} \quad (1), \quad \forall n \in \mathbb{N}^*, n \ge 2.$$
Với $n = 2$ thì (1) trở thành $a + \dfrac{1}{a^r} > (r + 1)^{\frac{1}{r + 1}}$. Xét hàm số $f(x) = x + \dfrac{1}{x^r}$ ($x > 0$) có
$$f'(x) = 1 - \frac{r}{x^{r+1}} = \frac{x^{r+1} - r}{x^{r+1}} = 0 \Leftrightarrow x = r^{\frac{1}{r+1}}.$$
Bảng biến thiên của hàm số $f(x)$ như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art09-fig02.svg' | relative_url }}" alt="Bảng biến thiên hàm số f(x) = x + 1/x^r">
</figure>

$$\Rightarrow f(x) \ge f\left(r^{\frac{1}{r+1}}\right) = \frac{r + 1}{r^{\frac{r}{r+1}}}, \quad \forall x > 0.$$
Mặt khác $\dfrac{r + 1}{r^{\frac{r}{r+1}}} > (r + 1)^{\frac{1}{r+1}} \Rightarrow a + \dfrac{1}{a^r} > (r + 1)^{\frac{1}{r+1}}$.

Vậy (1) đúng với $n = 2$. Giả sử (1) đúng với $n = k \ge 2$. Ta chứng minh:
$$x_{k+1} > \left[(r + 1)k\right]^{\frac{1}{r+1}}.$$
Thật vậy, vì $\left[(r + 1)(k - 1)\right]^{\frac{1}{r+1}} > r^{\frac{1}{r+1}}$ nên
$$x_{k+1} = f(x_k) > f\left(\left[(r + 1)(k - 1)\right]^{\frac{1}{r+1}}\right) = \left[(r + 1)(k - 1)\right]^{\frac{1}{r+1}} + \frac{1}{\left[(r + 1)(k - 1)\right]^{\frac{r}{r+1}}}.$$
Ta chứng minh:
$$\left[(r + 1)(k - 1)\right]^{\frac{1}{r+1}} + \frac{1}{\left[(r + 1)(k - 1)\right]^{\frac{r}{r+1}}} > \left[(r + 1)k\right]^{\frac{1}{r+1}} \quad (2).$$
Thật vậy, (2) tương đương với
$$(r + 1)^{\frac{1}{r+1}}\left[k^{\frac{1}{r+1}} - (k - 1)^{\frac{1}{r+1}}\right] < \frac{1}{\left[(r + 1)(k - 1)\right]^{\frac{r}{r+1}}}.$$
Xét hàm số $g(x) = (r + 1)x^{\frac{1}{r+1}}$ ($x \in [k - 1; k]$) ($k \in \mathbb{N}^*, k \ge 2$). Ta có: $g'(x) = x^{-\frac{r}{r+1}}$.
Theo định lí Lagrange $\exists b \in (k - 1; k)$ sao cho
$$g(k) - g(k - 1) = g'(b) \Rightarrow (r + 1)\left[k^{\frac{1}{r+1}} - (k - 1)^{\frac{1}{r+1}}\right] = b^{-\frac{r}{r+1}}.$$
Vì $0 < k - 1 < b < k$ nên $k^{-\frac{r}{r+1}} < b^{-\frac{r}{r+1}} < (k - 1)^{-\frac{r}{r+1}}$. Suy ra:
$$\frac{1}{k^{\frac{r}{r+1}}} < (r + 1)\left[k^{\frac{1}{r+1}} - (k - 1)^{\frac{1}{r+1}}\right] < \frac{1}{(k - 1)^{\frac{r}{r+1}}}$$
$$\Rightarrow (r + 1)^{\frac{1}{r+1}}\left[k^{\frac{1}{r+1}} - (k - 1)^{\frac{1}{r+1}}\right] < \frac{1}{\left[(r + 1)(k - 1)\right]^{\frac{r}{r+1}}} \Rightarrow (1) \text{ đúng.}$$
Với $n \ge 3$ ta có:
$$\begin{aligned}
x_n &= a + \frac{1}{a^r} + \sum_{k=2}^{n-1} \frac{1}{x_k^r} < a + \frac{1}{a^r} + \sum_{k=2}^{n-1} \frac{1}{\left[(r + 1)(k - 1)\right]^{\frac{r}{r+1}}} \\
&= a + \frac{1}{a^r} + \left(\frac{1}{r + 1}\right)^{\frac{r}{r+1}} \sum_{k=1}^{n-2} \frac{1}{k^{\frac{r}{r+1}}} < \left(\frac{1}{r + 1}\right)^{\frac{r}{r+1}}(r + 1)(n - 2)^{\frac{1}{r+1}} + a + \frac{1}{a^r}
\end{aligned}$$
$$\Rightarrow \frac{(r + 1)(n - 1)}{n} < \frac{x_n^{r+1}}{n} < \frac{1}{n}\left[(r + 1)^{\frac{1}{r+1}}(n - 2)^{\frac{1}{r+1}} + a + \frac{1}{a^r}\right]^{r+1}$$
$$\Rightarrow \lim_{n \to +\infty}\frac{x_n^{r+1}}{n} = r + 1.$$

---

#### CHUYÊN ĐỀ 3. Về sự hội tụ của một dãy số

**Bài toán 18.** *Giả sử $a$ là số thực dương. Xét dãy $(x_n)$ được xác định bởi $x_1 = 0$ và $x_{n+1} = a^{x_n}, \forall n \in \mathbb{N}^*$. Tìm tất cả các giá trị của $a$ để dãy $(x_n)$ có giới hạn hữu hạn khi $n \to +\infty$.*

Có nhiều bạn đọc quan tâm đến việc tìm lời giải cho bài toán 18. Trong bài viết này, tác giả xin được giới thiệu với bạn đọc lời giải của bài toán 18.

- **TH1:** $a = 1$. Khi đó $x_n = 1, \forall n \ge 2$ ($n \in \mathbb{N}^*$). Suy ra $\displaystyle\lim_{n \to +\infty} x_n = 1$.
- **TH2:** $a > 1$. Bằng phương pháp quy nạp ta chứng minh được $x_n \ge 0, \forall n \in \mathbb{N}^*$.
  Xét hàm số $f(x) = a^x$ ($x \ge 0$) có $f'(x) = a^x \ln a > 0, \forall x > 0$.
  Suy ra $f(x)$ đồng biến trên $[0; +\infty)$. Ta có $x_2 = 1 > x_1$. Bằng phương pháp quy nạp ta chứng minh được $x_{n+1} > x_n, \forall n \in \mathbb{N}^*$. Suy ra dãy $(x_n)$ là dãy tăng. Giả sử dãy $(x_n)$ có giới hạn hữu hạn khi $n \to +\infty$. Khi đó PT $x = a^x$ (1) có nghiệm dương.
  $$\text{PT}(1) \Leftrightarrow x\ln a = \ln x \Leftrightarrow x\ln a - \ln x = 0.$$
  Xét hàm số $g(x) = x\ln a - \ln x$ ($x > 0$) có:
  $$g'(x) = \ln a - \frac{1}{x} = \frac{x\ln a - 1}{x} \quad (x > 0); \qquad g'(x) = 0 \Leftrightarrow x = \frac{1}{\ln a}.$$
  Đặt $x_0 = \dfrac{1}{\ln a}$. Bảng biến thiên của hàm số $g(x)$ như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art09-fig03.svg' | relative_url }}" alt="Bảng biến thiên hàm số g(x) = x ln a - ln x">
</figure>

  Vì phương trình (1) có nghiệm dương nên
  $$g(x_0) \le 0 \Rightarrow x_0 \ln a - \ln x_0 \le 0 \Rightarrow 1 - \ln\frac{1}{\ln a} \le 0 \Rightarrow \ln\frac{1}{\ln a} \ge 1 \Rightarrow \frac{1}{\ln a} \ge e \Rightarrow \ln a \le \frac{1}{e} \Leftrightarrow a \le e^{\frac{1}{e}}.$$
  Ngược lại giả sử $a \le e^{\frac{1}{e}}$. Bằng phương pháp quy nạp ta chứng minh được $x_n < e, \forall n \in \mathbb{N}^*$. Suy ra dãy $(x_n)$ có giới hạn hữu hạn khi $n \to +\infty$.

- **TH3:** $e^{-e} \le a < 1$. Bằng phương pháp quy nạp ta chứng minh được $1 \ge x_n \ge 0, \forall n \in \mathbb{N}^*$.
  Xét hàm số $f(x) = a^x$ ($1 \ge x \ge 0$). Ta có: $x_{n+1} = f(x_n), \forall n \in \mathbb{N}^*$ và $f'(x) = a^x \ln a < 0, \forall x \in (0; 1)$. Suy ra $f(x)$ nghịch biến trên $[0; 1]$.
  Ta có: $x_3 = a > x_1 = 0 \Rightarrow f(x_3) < f(x_1) \Rightarrow x_4 < x_2 \Rightarrow f(x_4) > f(x_2) \Rightarrow x_5 > x_3$.
  Bằng phương pháp quy nạp ta chứng minh được: $x_{2k-1} < x_{2k+1}, x_{2k} > x_{2k+2}, \forall k \in \mathbb{N}^*$.
  Vì vậy các dãy số $(x_{2k-1}), (x_{2k})$ có giới hạn hữu hạn khi $k \to +\infty$. Khi đó tồn tại các số thực $b, c$ sao cho:
  $$\lim_{k \to +\infty} x_{2k-1} = b, \quad \lim_{k \to +\infty} x_{2k} = c \quad (0 < b \le 1, 0 \le c < 1), \quad b = a^c \text{ và } c = a^b.$$
  Suy ra $b = a^{a^b}$ và $c = a^{a^c}$. Suy ra $c > 0$.
  Xét phương trình $x = a^{a^x}$ (2) ($x > 0$). Ta có:
  $$(2) \Leftrightarrow a^x \ln a = \ln x \; (x > 0) \Leftrightarrow \frac{\ln x}{a^x} - \ln a = 0.$$
  Xét hàm số $g(x) = \dfrac{\ln x}{a^x} - \ln a$ ($x > 0$). Ta có $g'(x) = \dfrac{1 - (x\ln a)\ln x}{x a^x}$.
  Xét hàm số $h(x) = 1 - (x\ln a)\ln x$ ($x > 0$) có:
  $$h'(x) = (-\ln a)(1 + \ln x) \; (x > 0); \qquad h'(x) = 0 \Leftrightarrow x = e^{-1}.$$
  Bảng biến thiên của hàm số $h(x)$ như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/figures/art09-fig04.svg' | relative_url }}" alt="Bảng biến thiên hàm số h(x) = 1 - (x ln a) ln x">
</figure>

  Chúng ta xét hai trường hợp:
  - *i)* $a > e^{-e}$. Ta có: $h(e^{-1}) = 1 + \dfrac{\ln a}{e} > 0 \Rightarrow h(x) > 0, \forall x > 0 \Rightarrow g'(x) > 0, \forall x > 0$. Suy ra $g(x)$ đồng biến trên $(0; +\infty)$. Suy ra phương trình $g(x) = 0$ có không quá $1$ nghiệm. Mặt khác $g(b) = 0$ và $g(c) = 0$ nên $b = c$. Vậy dãy $(x_n)$ có giới hạn hữu hạn khi $n \to +\infty$.
  - *ii)* $a = e^{-e}$. Khi đó $h(e^{-1}) = 0$. Suy ra: $h(x) \ge 0, \forall x > 0$; $h(x) = 0 \Leftrightarrow x = e^{-1}$. Suy ra $g'(x) \ge 0, \forall x > 0$; $g'(x) = 0 \Leftrightarrow x = e^{-1}$. Suy ra $g(x)$ đồng biến trên $(0; +\infty)$. Suy ra phương trình $g(x) = 0$ có không quá $1$ nghiệm. Mặt khác $g(b) = 0$ và $g(c) = 0$ nên $b = c$. Vậy dãy $(x_n)$ có giới hạn hữu hạn khi $n \to +\infty$.

- **TH4:** $0 < a < e^{-e}$. Xét hàm số $\lambda(t) = a^t - t$ ($0 \le t \le 1$).
  Ta có $\lambda'(t) = a^t \ln a - 1 < 0, \forall t \in (0; 1)$. Mặt khác $\lambda(t)$ liên tục trên $[0; 1]$ nên $\lambda(t)$ nghịch biến trên $[0; 1]$. Ta có:
  $$0 < a < e^{-e} \Rightarrow \ln a < -e \Rightarrow e^{-1}\ln a < -1 \Rightarrow \ln a^{e^{-1}} < -1 \Rightarrow a^{e^{-1}} < e^{-1}.$$
  Suy ra $\lambda(e^{-1}) < 0$. Mặt khác $\lambda(0) = 1 > 0$. Vì vậy tồn tại $t_0 \in (0; e^{-1})$ sao cho $\lambda(t_0) = 0$. Vì $\lambda(t)$ nghịch biến trên $[0; 1]$ nên phương trình $\lambda(t) = 0$ có nghiệm duy nhất.

  Xét hàm số $\varphi(t) = a^{a^t} - t$ ($0 \le t \le 1$). Ta có $\varphi'(t) = a^{a^t} \cdot a^t (\ln a)^2 - 1, \forall t \in (0; 1)$ và $a^{t_0} = t_0 \Rightarrow t_0 \ln a = \ln t_0$.
  Vì $t_0 < e^{-1}$ nên $\ln t_0 < -1 \Rightarrow t_0^2(\ln a)^2 = (\ln t_0)^2 > 1$.
  Suy ra $\varphi'(t_0) = t_0^2(\ln a)^2 - 1 > 0$. Mặt khác do $\varphi'(t)$ liên tục trên $(0; 1)$ nên tồn tại $t_1, t_2 \in (0; 1)$ sao cho $t_1 < t_0 < t_2$ và $\varphi'(t) > 0, \forall t \in (t_1; t_2)$.
  Suy ra $\varphi(t)$ đồng biến trên $[t_1; t_2]$. Suy ra $\varphi(t_1) < \varphi(t_0) < \varphi(t_2)$. Vì $\varphi(t_0) = 0$ nên $\varphi(t_1) < 0 < \varphi(t_2)$. Ta có $\varphi(0) = a > 0$ nên tồn tại $t_3 \in (0; t_1)$ sao cho $\varphi(t_3) = 0$.

  Xét hàm số $\beta(t) = a^{a^t}$ ($0 \le t \le 1$). Ta có: $\beta'(t) = a^{a^t} \cdot a^t (\ln a)^2 > 0, \forall t \in (0; 1)$.
  Suy ra $\beta(t)$ đồng biến trên $[0; 1]$. Ta có: $x_1 = 0, x_3 = \beta(x_1)$. Vì $x_1 < t_3$ nên $\beta(x_1) < \beta(t_3)$. Suy ra $x_3 < t_3$. Bằng phương pháp quy nạp ta chứng minh được: $x_{2k-1} < t_3, \forall k \in \mathbb{N}^*$.
  Giả sử dãy $(x_n)$ có giới hạn hữu hạn khi $n \to +\infty$ và $\displaystyle\lim_{n \to +\infty} x_n = b$ ($b \in \mathbb{R}$). Khi đó $\displaystyle\lim_{k \to +\infty} x_{2k-1} = b$ và $b \in [0; 1]$. Vì $x_{2k-1} < t_3, \forall k \in \mathbb{N}^*$ nên $b \le t_3$. Suy ra $b < t_0$. Mặt khác ta có $b = a^b$. Suy ra $b = t_0$. Mâu thuẫn nhận được chứng tỏ rằng dãy $(x_n)$ không có giới hạn hữu hạn khi $n \to +\infty$.

Tóm lại dãy $(x_n)$ có giới hạn hữu hạn khi $n \to +\infty$ khi và chỉ khi $e^{-e} \le a \le e^{\frac{1}{e}}$.

---

### BÀI TẬP

Cuối cùng là một số bài tập dành để luyện tập.

**Bài 1.** Xét dãy số thực $(x_n)$ ($n \ge 1$) được xác định bởi $x_1 = a$ ($a \in \mathbb{R}$) và $x_{n+1} = 2x_n^3 - 5x_n^2 + 4x_n$ với $n \ge 1$. Tìm tất cả các giá trị của $a$ để dãy $(x_n)$ có giới hạn hữu hạn. Hãy tìm giới hạn của dãy số $(x_n)$ trong các trường hợp đó.

**Bài 2.** Cho dãy số thực $(x_n)$ được xác định bởi $x_1 = 0, x_2 = 2$ và $x_{n+2} = 2^{-x_n} + \dfrac{1}{2}$ ($n = 1, 2, 3, \dots$). Chứng minh rằng dãy số $(x_n)$ có giới hạn hữu hạn khi $n \to +\infty$. Tìm giới hạn đó.

**Bài 3.** Cho số thực dương $a$. Xét dãy $(x_n)$ được xác định bởi $x_1 = a$, $x_{n+1} = x_n + \dfrac{1}{x_n^2}$ ($n \ge 1$). Chứng minh rằng tồn tại các hằng số dương $\alpha, A$ sao cho $\displaystyle\lim_{n \to +\infty}\frac{x_n^\alpha}{n} = A$.

**Bài 4.** Xét dãy số $(x_n)$ ($n \in \mathbb{N}^*$) được xác định bởi $x_1 = 1$, $x_{n+1} = x_n + \dfrac{1}{\sqrt[3]{x_n}}$ ($n \ge 1$). Hãy tìm tất cả các số thực $\alpha$ sao cho dãy $(u_n)$ ($n \ge 1$) được xác định bởi $u_n = \dfrac{x_n^\alpha}{n}$ ($n \ge 1$) có giới hạn hữu hạn khác $0$ khi $n \to +\infty$.

**Bài 5.** Cho dãy số $(x_n)$ ($n \in \mathbb{N}^*$) được xác định bởi $x_1 = 0$ và $x_{n+1} = \left(\dfrac{1}{4}\right)^{x_n}, \forall n \in \mathbb{N}^*$. Chứng minh rằng dãy $(x_n)$ có giới hạn hữu hạn khi $n \to +\infty$. Tìm $\displaystyle\lim_{n \to +\infty} x_n$.

**Bài 6.** Cho dãy số $(x_n)$ ($n \ge 1$) được xác định bởi *(bản in trang 41 bị thiếu công thức truy hồi)*. Tìm $\displaystyle\lim_{n \to +\infty} x_n$.

**Bài 7.** Cho tập hợp $F$ gồm tất cả các hàm số $f: \mathbb{R}_+^* \to \mathbb{R}_+^*$ thỏa mãn điều kiện:
$$f(3x) \ge f(f(2x)) + x$$
với mọi số thực dương $x$. Hãy tìm số thực $\alpha$ lớn nhất sao cho với mọi hàm số $f$ thuộc tập hợp $F$ ta đều có $f(x) \ge \alpha x$ với mọi số thực dương $x$.

**Bài 8.** Tìm tất cả các hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ sao cho $f\left(x^2 + \dfrac{1}{3}x + \dfrac{1}{9}\right) = f(x), \forall x \in \mathbb{R}$.

**Bài 9.** Cho dãy số $(u_n)$ ($n \in \mathbb{N}^*$) thỏa mãn đồng thời hai điều kiện sau $0 < u_n < 1, \forall n \in \mathbb{N}^*$ và $u_{n+1}(1 - u_n) \ge \dfrac{1}{4}, \forall n \in \mathbb{N}^*$. Chứng minh rằng
$$\frac{1}{2} - \frac{1}{2n} < u_n \le \frac{1}{2}, \quad \forall n \in \mathbb{N}^*.$$

**Bài 10.** Cho dãy số thực $(x_n)$ được xác định bởi $x_1 = \dfrac{1}{2}$ và $x_n = \dfrac{\sqrt{x_{n-1}^2 + 4x_{n-1}} + x_{n-1}}{2}$ ($\forall n \ge 2$). Với mỗi số nguyên dương $n$, đặt $y_n = \displaystyle\sum_{i=1}^n \frac{1}{x_i^2}$. Chứng minh rằng dãy số $(y_n)$ có giới hạn hữu hạn khi $n \to +\infty$. Hãy tìm giới hạn đó.

**Bài 11.** Xét dãy số thực $(u_n)$ ($n \in \mathbb{N}^*$) được xác định bởi $u_1 = a$ ($a \in \mathbb{R}$) và $u_{n+1} = \dfrac{1}{2}\ln(1 + u_n^2) - 2024, \forall n \in \mathbb{N}^*$. Chứng minh rằng $(u_n)$ là một dãy hội tụ.
