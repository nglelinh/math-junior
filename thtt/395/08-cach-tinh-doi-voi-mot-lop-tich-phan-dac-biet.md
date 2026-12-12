---
layout: thtt_article
title: "Cách tính đối với một lớp tích phân đặc biệt"
slug: "08-cach-tinh-doi-voi-mot-lop-tich-phan-dac-biet"
section: "Diễn đàn dạy học toán"
author: "Trần Xuân Đường (GV Trường sĩ quan Tăng thiết giáp, Tam Dương, Vĩnh Phúc)"
issue: 395
month: "05"
year: 2010
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/395/08-cach-tinh-doi-voi-mot-lop-tich-phan-dac-biet/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/395/photos/header-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

Trong bài viết này tôi xin được trao đổi về cách tính đối với một lớp tích phân đặc biệt thường xuất hiện trong các kì thi tuyển sinh vào Đại học và Cao đẳng. Đó là tích phân có dạng
$$I = \int_\alpha^\beta x^m(a + bx^n)^p\,\mathrm{d}x$$
trong đó $a, b \in \mathbb{R}^*$; $m, n, p \in \mathbb{Q}$; $n, p \ne 0$.

*(Đối với các trường hợp đặc biệt khi $a = 0$, $b = 0$, $n = 0$ hoặc $p = 0$ tích phân trên suy biến thành các tích phân đơn giản. Chúng ta dễ dàng tính được bằng cách dùng bảng nguyên hàm).*

Khi đó tùy thuộc vào tính chất và mối quan hệ qua lại của các lũy thừa $m, n, p$ mà chúng ta sử dụng phép đổi biến tương ứng.

### Trường hợp 1

*Nếu $p \in \mathbb{Z}$, thì đặt $x = t^q$, trong đó $q$ là mẫu số chung nhỏ nhất của các phân số tối giản biểu thị bởi $m$ và $n$.*

**Phương pháp.** Ta xét tích phân tổng quát
$$I = \int_\alpha^\beta x^{\frac{m_1}{m_2}}\left(a + bx^{\frac{n_1}{n_2}}\right)^p\,\mathrm{d}x$$
trong đó $m_1, m_2, n_1, n_2 \in \mathbb{Z}$; $m_2, n_2 \ne 0$, $(m_1, m_2) = (n_1, n_2) = 1$.

Gọi $q = \text{BCNN}(m_2, n_2)$, khi đó $\exists k, l \in \mathbb{Z}^*$ sao cho $q = km_2 = ln_2$.

Đặt $x = t^q$ thì $\mathrm{d}x = qt^{q-1}\,\mathrm{d}t$. Khi $x = \alpha \Rightarrow t = \alpha_1$; $x = \beta \Rightarrow t = \beta_1$. Từ đó ta có
$$I = q\int_{\alpha_1}^{\beta_1} t^{q\frac{m_1}{m_2}}\left(a + bt^{q\frac{n_1}{n_2}}\right)^p t^{q-1}\,\mathrm{d}t = q\int_{\alpha_1}^{\beta_1} t^{km_1}\left(a + bt^{ln_1}\right)^p t^{km_2 - 1}\,\mathrm{d}t.$$
Do đó
$$I = q\int_{\alpha_1}^{\beta_1} t^{k(m_1 + m_2) - 1}\left(a + bt^{ln_1}\right)^p\,\mathrm{d}t \quad (1)$$

Do $m_1, m_2, k, n_1, l, p \in \mathbb{Z}$ nên tích phân $(1)$ là tích phân của hàm hữu tỉ, và dĩ nhiên việc tính tích phân mới này đơn giản hơn so với tích phân ban đầu.

**Thí dụ 1.** *Tính tích phân $I = \displaystyle\int_1^4 \frac{\mathrm{d}x}{x(1 + \sqrt{x})}$.*

**Lời giải.** Ta có $I = \displaystyle\int_1^4 \frac{\mathrm{d}x}{x(1 + \sqrt{x})} = \int_1^4 x^{-1}\left(1 + x^{\frac{1}{2}}\right)^{-1}\,\mathrm{d}x$, ở đây $m = -1$, $n = \dfrac{1}{2}$, $p = -1 \in \mathbb{Z} \Rightarrow q = 2$.

Đặt $x = t^2 \Rightarrow \mathrm{d}x = 2t\,\mathrm{d}t$. Khi $x = 1 \Rightarrow t = 1$; $x = 4 \Rightarrow t = 2$. Từ đó
$$I = 2\int_1^2 \frac{t\,\mathrm{d}t}{t^2(1 + t)} = 2\int_1^2 \frac{\mathrm{d}t}{t(1 + t)} = 2\left(\int_1^2 \frac{\mathrm{d}t}{t} - \int_1^2 \frac{\mathrm{d}t}{1 + t}\right) = 2\left(\ln|t|\Big|_1^2 - \ln|t + 1|\Big|_1^2\right) = 2\ln\frac{4}{3}. \quad \blacksquare$$

### Trường hợp 2

*Nếu $\dfrac{m + 1}{n} \in \mathbb{Z}$, $p = \dfrac{s}{r}$, $s, r \in \mathbb{Z}^*$, $(s, r) = 1$ thì đặt $a + bx^n = t^r$.*

**Phương pháp.** Từ điều kiện $\dfrac{m + 1}{n} \in \mathbb{Z} \Rightarrow \exists k \in \mathbb{Z}$ sao cho $m + 1 = kn$.

Đặt $a + bx^n = t^r \Rightarrow x^n = \dfrac{t^r - a}{b} \Rightarrow x^{n-1}\,\mathrm{d}x = \dfrac{r}{bn}t^{r-1}\,\mathrm{d}t$.

Khi $x = \alpha \Rightarrow t = \alpha_1$; $x = \beta \Rightarrow t = \beta_1$. Từ đó ta có
$$\begin{aligned}
I &= \int_\alpha^\beta x^m(a + bx^n)^{\frac{s}{r}}\,\mathrm{d}x = \int_\alpha^\beta x^{m+1-n}(a + bx^n)^{\frac{s}{r}}x^{n-1}\,\mathrm{d}x \\
&= \int_\alpha^\beta x^{n(k-1)}(a + bx^n)^{\frac{s}{r}}x^{n-1}\,\mathrm{d}x = \frac{r}{nb}\int_{\alpha_1}^{\beta_1} \left(\frac{t^r - a}{b}\right)^{k-1} t^s t^{r-1}\,\mathrm{d}t.
\end{aligned}$$
Do đó
$$I = \frac{r}{nb^k}\int_{\alpha_1}^{\beta_1} (t^r - a)^{k-1} t^{r+s-1}\,\mathrm{d}t \quad (2)$$

Do $r, k, s \in \mathbb{Z}$ nên tích phân $(2)$ là tích phân của hàm hữu tỉ.

**Thí dụ 2.** *(Đề thi Đại học Ngoại thương, 1996)* *Tính tích phân $I = \displaystyle\int_0^1 x^3\sqrt{1 - x^2}\,\mathrm{d}x$.*

**Lời giải.** Ta có $I = \displaystyle\int_0^1 x^3\sqrt{1 - x^2}\,\mathrm{d}x = \int_0^1 x^3(1 - x^2)^{\frac{1}{2}}\,\mathrm{d}x$, ở đây $m = 3$, $n = 2$, $p = \dfrac{1}{2} \Rightarrow \dfrac{m + 1}{n} = 2 \in \mathbb{Z}$.

Đặt $1 - x^2 = t^2 \Rightarrow x^2 = 1 - t^2 \Rightarrow x\,\mathrm{d}x = -t\,\mathrm{d}t$. Khi $x = 0 \Rightarrow t = 1$; $x = 1 \Rightarrow t = 0$. Từ đó
$$I = \int_0^1 (1 - t^2)t^2\,\mathrm{d}t = \int_0^1 (t^2 - t^4)\,\mathrm{d}t = \left.\left(\frac{t^3}{3} - \frac{t^5}{5}\right)\right|_0^1 = \frac{2}{15}. \quad \blacksquare$$

*Nhận xét.* Trong trường hợp đặc biệt khi $\dfrac{m + 1}{n} \in \mathbb{Z}$ và $p \in \mathbb{Z}$ phép đặt ẩn phụ trong tích phân trên có dạng $a + bx^n = t$, ta xét thí dụ sau đây.

**Thí dụ 3.** *(Đề thi Đại học Kinh tế Quốc dân, 1997)* *Tính tích phân $I = \displaystyle\int_0^1 x^5(1 - x^3)^6\,\mathrm{d}x$.*

**Lời giải.** Ta có $m = 5$, $n = 3$, $p = 6$ do vậy $p \in \mathbb{Z}$, $\dfrac{m + 1}{n} \in \mathbb{Z}$.

Đặt $1 - x^3 = t \Rightarrow x^3 = 1 - t \Rightarrow 3x^2\,\mathrm{d}x = -\mathrm{d}t$. Khi $x = 0 \Rightarrow t = 1$; $x = 1 \Rightarrow t = 0$. Từ đó
$$I = \int_0^1 x^5(1 - x^3)^6\,\mathrm{d}x = \int_0^1 x^3(1 - x^3)^6 x^2\,\mathrm{d}x = \frac{1}{3}\int_0^1 (1 - t)t^6\,\mathrm{d}t = \frac{1}{3}\int_0^1 (t^6 - t^7)\,\mathrm{d}t = \left.\frac{1}{21}t^7\right|_0^1 - \left.\frac{1}{24}t^8\right|_0^1 = \frac{1}{21} - \frac{1}{24} = \frac{1}{168}. \quad \blacksquare$$

### Trường hợp 3

*Nếu $\dfrac{m + 1}{n} + p \in \mathbb{Z}$, $p = \dfrac{s}{r}$, $s, r \in \mathbb{Z}^*$ thì đặt $\dfrac{a + bx^n}{x^n} = t^r$.*

**Phương pháp.** Từ điều kiện $\dfrac{m + 1}{n} + p \in \mathbb{Z}$, suy ra $\exists k \in \mathbb{Z}$ sao cho $m + np + 1 = kn$.

Đặt $\dfrac{a + bx^n}{x^n} = t^r \Rightarrow x^n = \dfrac{a}{t^r - b} \Rightarrow x^{n-1}\,\mathrm{d}x = -\dfrac{ar}{n}\times\dfrac{t^{r-1}\,\mathrm{d}t}{(t^r - b)^2}$.

Khi $x = \alpha \Rightarrow t = \alpha_1$; $x = \beta \Rightarrow t = \beta_1$. Từ đó ta có
$$\begin{aligned}
I &= \int_\alpha^\beta x^m(a + bx^n)^p\,\mathrm{d}x = \int_\alpha^\beta \frac{x^m}{x^{n-1}}\cdot\frac{(a + bx^n)^p}{x^{np}} x^{np} x^{n-1}\,\mathrm{d}x \\
&= \int_\alpha^\beta x^{m+np+1-n}\left(\frac{a + bx^n}{x^n}\right)^p x^{n-1}\,\mathrm{d}x = \int_\alpha^\beta x^{n(k-1)}\left(\frac{a + bx^n}{x^n}\right)^p x^{n-1}\,\mathrm{d}x \\
&= -\frac{ar}{n}\int_{\alpha_1}^{\beta_1} \left(\frac{a}{t^r - b}\right)^{k-1} t^{rp} \frac{t^{r-1}\,\mathrm{d}t}{(t^r - b)^2} = -\frac{a^k r}{n}\int_{\alpha_1}^{\beta_1} t^s \frac{t^{r-1}\,\mathrm{d}t}{(t^r - b)^{k+1}}.
\end{aligned}$$
Do đó
$$I = -\frac{a^k r}{n}\int_{\alpha_1}^{\beta_1} \frac{t^{s+r-1}}{(t^r - b)^{k+1}}\,\mathrm{d}t \quad (3)$$

Do $r, k, s \in \mathbb{Z}$ nên tích phân $(3)$ là tích phân của hàm hữu tỉ.

**Thí dụ 4.** *Tính tích phân $I = \displaystyle\int_1^2 \frac{\mathrm{d}x}{x^4\sqrt{1 + x^2}}$.*

**Lời giải.** Ta có $I = \displaystyle\int_1^2 \frac{\mathrm{d}x}{x^4\sqrt{1 + x^2}} = \int_1^2 x^{-4}(1 + x^2)^{-\frac{1}{2}}\,\mathrm{d}x$, với $m = -4$, $n = 2$, $p = -\dfrac{1}{2} \Rightarrow \dfrac{m + 1}{n} + p = -2 \in \mathbb{Z}$.

Đặt $\dfrac{1 + x^2}{x^2} = t^2 \Rightarrow x^2 = \dfrac{1}{t^2 - 1} \Rightarrow x\,\mathrm{d}x = \dfrac{-t\,\mathrm{d}t}{(t^2 - 1)^2}$.

Khi $x = 1 \Rightarrow t = \sqrt{2}$; $x = 2 \Rightarrow t = \dfrac{\sqrt{5}}{2}$. Từ đó
$$I = \int_1^2 \frac{x\,\mathrm{d}x}{x^6\dfrac{\sqrt{1 + x^2}}{x}} = \int_{\sqrt{2}}^{\frac{\sqrt{5}}{2}} \frac{(t^2 - 1)^3}{t}\cdot\frac{-t\,\mathrm{d}t}{(t^2 - 1)^2} = -\int_{\sqrt{2}}^{\frac{\sqrt{5}}{2}} (t^2 - 1)\,\mathrm{d}t = \left.\left(t - \frac{t^3}{3}\right)\right|_{\sqrt{2}}^{\frac{\sqrt{5}}{2}} = \frac{7\sqrt{5} - 8\sqrt{2}}{24}. \quad \blacksquare$$

### Bài tập tự luyện

Để kết thúc bài viết mời các bạn hãy thử tính các tích phân sau:

1. $I = \displaystyle\int_0^1 x(1 - x)^{2010}\,\mathrm{d}x$ &qquad 2. $I = \displaystyle\int_0^1 x^3(1 - x^2)^{20}\,\mathrm{d}x$

3. $I = \displaystyle\int_1^{16} \frac{\mathrm{d}x}{x(1 + \sqrt[4]{x})}$ &qquad 4. $I = \displaystyle\int_0^1 \sqrt{x}(1 + \sqrt[4]{x})^5\,\mathrm{d}x$

5. $I = \displaystyle\int_0^1 x^2\sqrt{2 + x^3}\,\mathrm{d}x$ &qquad 6. $I = \displaystyle\int_{\sqrt{5}}^{2\sqrt{3}} \frac{\mathrm{d}x}{x\sqrt{x^2 + 4}}$

7. $I = \displaystyle\int_0^{\sqrt{7}} \frac{x^3\,\mathrm{d}x}{\sqrt[3]{1 + x^2}}$ &qquad 8. $I = \displaystyle\int_1^{\sqrt{3}} \frac{\sqrt{x^2 + 1}}{x^2}\,\mathrm{d}x$

9. $I = \displaystyle\int_{-\frac{\sqrt{3}}{3}}^{\sqrt{3}} \frac{\mathrm{d}x}{\sqrt{(1 + x^2)^3}}$
