---
layout: thtt_article
title: "Cách giải phương trình và bất phương trình bậc hai chứa tham biến và thỏa mãn điều kiện phụ"
slug: "08-cach-giai-phuong-trinh-bat-phuong-trinh-bac-2-chua-tham-bien"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Ngô Thúc Lanh"
issue: 200
month: "2"
year: 1994
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/200/08-cach-giai-phuong-trinh-bat-phuong-trinh-bac-2-chua-tham-bien/
---

Phép giải nhiều phương trình thường đưa đến việc giải những phương trình bậc hai chứa tham biến và thỏa mãn điều kiện phụ.

**Thí dụ 1.** Giải phương trình:

$$(\lg \sin x)^2 - 2m \lg \sin x - m^2 + 2 = 0.$$

Để giải phương trình này trước hết ta chú ý rằng để cho phương trình có nghĩa, ta phải có $0 < \sin x$. Với điều kiện đó, đặt $t = \lg \sin x$, ta được phương trình $t^2 - 2mt - m^2 + 2 = 0$. Vì $0 < \sin x \le 1$ khi và chỉ khi $\lg \sin x \le 0$, nên phương trình đã cho tương đương với hệ hỗn hợp:

$$\begin{cases} t = \lg \sin x \quad (2k\pi < x < (2k+1)\pi) \\ t^2 - 2mt - m^2 + 2 = 0 \\ t \le 0. \end{cases}$$

Như vậy phép giải phương trình đã cho đưa đến phép giải hệ hỗn hợp:

$$\begin{cases} f(t) = t^2 - 2mt - m^2 + 2 = 0 \\ t \le 0. \end{cases}$$

Đó là một phương trình bậc hai đối với $t$, chứa tham biến $m$ và thỏa mãn điều kiện $t \le 0$.

**Thí dụ 2.** Giải bất phương trình:

$$4^{\sin x} + (m - 1)2^{1 + \sin x} - m^2 > 0.$$

Để giải bất phương trình này ta đặt $2^{\sin x} = t$. Với chú ý rằng $\dfrac{1}{2} \le 2^{\sin x} \le 2$, ta đi tới hệ tương đương:

$$\begin{cases} t^2 + 2(m - 1)t - m^2 > 0 \\ \dfrac{1}{2} \le t \le 2. \end{cases}$$

Đây là một bất phương trình bậc hai đối với $t$ chứa tham biến $m$ và thỏa mãn điều kiện $\dfrac{1}{2} \le t \le 2$.

### Dạng tổng quát và ý nghĩa hình học

Dưới dạng tổng quát, bài toán đặt ra như sau: *Giải phương trình (bất phương trình) bậc hai $f(t) = at^2 + bt + c = 0$ ($f(t) = at^2 + bt + c > 0$) trong đó các hệ số $a, b, c$ phụ thuộc tham biến $m$, với điều kiện $\alpha \le t \le \beta$.*

Để giải bài toán này, ta phải so sánh $\alpha$ và $\beta$ với các nghiệm của phương trình hoặc bất phương trình đã cho, rồi từ đó rút ra các nghiệm thỏa mãn điều kiện đã cho. Cơ sở của việc so sánh một số $\alpha$ với các nghiệm của tam thức bậc hai $f(t) = at^2 + bt + c$ là định lí sau:

Cho tam thức bậc hai $f(t) = at^2 + bt + c$; $a, b, c \in \mathbb{R}$ ($a \ne 0$). Đặt $\Delta = b^2 - 4ac$, $\dfrac{s}{2} = -\dfrac{b}{2a}$. Điều kiện ắt có và đủ để cho các nghiệm $t_1, t_2$ ($t_1 < t_2$) của tam thức $f(t)$ tồn tại và:

- **I — Cả hai đều nhỏ hơn số thực $\alpha$** là:

$$\begin{cases} \Delta \ge 0 \\ a f(\alpha) > 0 \\ \alpha - \dfrac{s}{2} > 0. \end{cases}$$

- **II — Cả hai đều lớn hơn số thực $\alpha$** là:

$$\begin{cases} \Delta \ge 0 \\ a f(\alpha) > 0 \\ \alpha - \dfrac{s}{2} < 0. \end{cases}$$

- **III — Thỏa mãn điều kiện $t_1 < \alpha < t_2$** là:

$$a f(\alpha) < 0.$$

Các điều kiện trên đây có ý nghĩa hình học như sau:

1) Dấu của biệt thức $\Delta$ xác định vị trí của đường parabol $y = at^2 + bt + c$ đối với trục hoành. Điều kiện $\Delta \ge 0$ chứng tỏ rằng đường parabol $f(t)$ có hai hay một điểm chung với trục hoành.
2) Dấu của hệ số $a$ xác định chiều các nhánh của đường parabol.
3) Dấu của $f(\alpha)$ xác định điểm $(\alpha, f(\alpha))$ của đường parabol nằm trên hay nằm dưới trục hoành.
4) Dấu của hiệu $\alpha - t_0$ xác định vị trí của hoành độ của đỉnh đường parabol đối với điểm $\alpha$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/200/figures/fig-16-tam-thuc-h1-h2.svg' | relative_url }}" alt="Hình 1 và Hình 2 — Trường hợp I: hai nghiệm đều nhỏ hơn alpha">
  <figcaption>Trường hợp I: H.1 ($a > 0$) và H.2 ($a < 0$)</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/200/figures/fig-17-tam-thuc-h3-h4.svg' | relative_url }}" alt="Hình 3 và Hình 4 — Trường hợp II: hai nghiệm đều lớn hơn alpha">
  <figcaption>Trường hợp II: H.3 ($a > 0$) và H.4 ($a < 0$)</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/200/figures/fig-18-tam-thuc-h5-h6.svg' | relative_url }}" alt="Hình 5 và Hình 6 — Trường hợp III: alpha nằm giữa hai nghiệm">
  <figcaption>Trường hợp III: H.5 ($a > 0$) và H.6 ($a < 0$)</figcaption>
</figure>

### Minh họa phương pháp hình học qua bài toán SGK Đại số 10

SGK Đại số 10 của nhóm tác giả ĐHSP HN đã đưa ra bài toán: *"So sánh các số $-2$ và $1$ với các nghiệm của phương trình $(3m + 2)x^2 - 2(m - 1)x - (m - 1) = 0$"* (Thí dụ 3, trang 133).

Nếu xét bài toán: *Giải phương trình $f(x) = (3m + 2)x^2 - 2(m - 1)x - (m - 1) = 0$ với điều kiện $-2 < x < 1$*, thay vì lập bảng dài và máy móc, ta dùng ý nghĩa hình học như sau:

Ta có $\Delta' = (m - 1)(4m + 1)$, $a = 3m + 2$, $f(-2) = 5(3m + 1)$, $f(1) = 5$.

Với giả thiết các nghiệm $x_1, x_2$ ($x_1 \le x_2$) tồn tại, ta chỉ cần xét 3 trường hợp có nghiệm thuộc $(-2; 1)$:

1) $x_1 < -2 < x_2 < 1$;
2) $-2 < x_1 \le x_2 < 1$;
3) $-2 < x_1 < 1 < x_2$.

Trong các trường hợp 1) và 2), $1$ ở ngoài khoảng hai nghiệm, vậy ta phải có $af(1) > 0$, vì $f(1) = 5$ nên $a > 0$. Trong trường hợp 3), $1$ nằm trong khoảng hai nghiệm, vậy ta phải có $af(1) < 0$ hay $a < 0$.

- **Khi $a < 0 \Leftrightarrow m < -\dfrac{2}{3}$:** Trong trường hợp này (3), vì $af(1) < 0$ nên chắc chắn phương trình có 2 nghiệm và $1$ nằm giữa hai nghiệm (H.7). Hơn nữa $f(-2) = 5(3m+1) < 0$, cùng dấu với $a$, nên $-2 < x_1 < 1 < x_2$. Như vậy chỉ nghiệm $x_1$ thích hợp.

- **Khi $a > 0 \Leftrightarrow m > -\dfrac{2}{3}$:** Để phương trình có nghiệm ta phải có $\Delta' = (m - 1)(4m + 1) \ge 0 \Leftrightarrow m \le -\dfrac{1}{4}$ hoặc $m \ge 1$. Với điều kiện này, ta có:
  - *Trường hợp 1:* $f(-2) < 0 \Leftrightarrow 3m + 1 < 0 \Leftrightarrow m < -\dfrac{1}{3}$. Vì $-\dfrac{1}{3} < -\dfrac{1}{4}$ nên ta có $-\dfrac{2}{3} < m < -\dfrac{1}{3}$. Phương trình có một nghiệm, cụ thể là $x_2$, thỏa mãn $-2 < x < 1$ (H.8).
  - *Trường hợp 2:* $f(-2) > 0 \Leftrightarrow 3m + 1 > 0 \Leftrightarrow m > -\dfrac{1}{3}$. Phối hợp với $m \le -\dfrac{1}{4}$ và $m \ge 1$, ta được hai nhóm điều kiện $-\dfrac{1}{3} < m \le -\dfrac{1}{4}$ và $m \ge 1$. Với các điều kiện này, phương trình có hai nghiệm $x_1$ và $x_2$ thuộc $(-2; 1)$ (H.9).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/200/figures/fig-19-tam-thuc-h7-h8-h9.svg' | relative_url }}" alt="Hình 7, 8, 9 — Đoán nhận hình học cho bài toán phương trình bậc hai trên khoảng (-2, 1)">
  <figcaption>Đoán nhận hình học: H.7 ($a < 0$), H.8 ($a > 0, f(-2) < 0$), H.9 ($a > 0, f(-2) > 0$)</figcaption>
</figure>

### Áp dụng giải Thí dụ 1 và Thí dụ 2

**Thí dụ 1.** Giải phương trình $(\lg \sin x)^2 - 2m \lg \sin x - m^2 + 2 = 0$.

*Giải:* Đặt $t = \lg \sin x$ ($2k\pi < x < (2k+1)\pi$), ta đi tới hệ hỗn hợp:

$$\begin{cases} f(t) = t^2 - 2mt - m^2 + 2 = 0 \\ t \le 0. \end{cases}$$

Ta có $a = 1$, $\dfrac{s}{2} = m$, $\Delta' = 2(m^2 - 1)$, $f(0) = -m^2 + 2$. Vì $a = 1 > 0$ nên parabol $y = f(t)$ quay bề lõm lên trên. Chỉ cần xét 2 trường hợp:

1) $t_1 \le t_2 \le 0$ (H.10):

$$\begin{cases} \Delta' = 2(m^2 - 1) \ge 0 \\ \dfrac{s}{2} = m < 0 \\ f(0) = -m^2 + 2 \ge 0 \end{cases} \Leftrightarrow \begin{cases} m \le -1 \text{ hoặc } m \ge 1 \\ m < 0 \\ -\sqrt{2} \le m \le \sqrt{2} \end{cases} \Leftrightarrow -\sqrt{2} \le m \le -1.$$

Với điều kiện trên, phương trình $f(t) = 0$ có hai nghiệm thỏa mãn $t_1 \le t_2 \le 0$.

2) $t_1 \le 0 \le t_2$ (H.11): Ta phải có $f(0) \le 0$ (vì $a = 1 > 0$ nên $af(0) \le 0$), suy ra phương trình bao giờ cũng có hai nghiệm và chỉ nghiệm $t_1$ thỏa mãn $t \le 0$:

$$f(0) = -m^2 + 2 \le 0 \Leftrightarrow m \le -\sqrt{2} \text{ hoặc } m \ge \sqrt{2}.$$

Trường hợp $m = -\sqrt{2}$ đã xét ở trên, vậy các điều kiện là $m < -\sqrt{2}$ hoặc $m \ge \sqrt{2}$.

Trở lại phương trình ban đầu, với mỗi nghiệm $t$ thích hợp ta giải $t = \lg \sin x \Rightarrow \sin x = 10^t \Rightarrow x = (-1)^n \arcsin 10^t + n\pi$. Tổng kết kết quả biện luận:

- $m < -\sqrt{2} \Rightarrow x = (-1)^n \arcsin 10^{m - \sqrt{2(m^2 - 1)}} + n\pi$;
- $-\sqrt{2} \le m \le -1 \Rightarrow x = (-1)^n \arcsin 10^{m \pm \sqrt{2(m^2 - 1)}} + n\pi$;
- $-1 < m < \sqrt{2} \Rightarrow$ vô nghiệm;
- $m \ge \sqrt{2} \Rightarrow x = (-1)^n \arcsin 10^{m - \sqrt{2(m^2 - 1)}} + n\pi$.

**Thí dụ 2.** Giải bất phương trình $4^{\sin x} + (m - 1)2^{1 + \sin x} - m^2 > 0$.

*Giải:* Đặt $t = 2^{\sin x}$ với $\dfrac{1}{2} \le t \le 2$, ta được hệ tương đương:

$$\begin{cases} f(t) = t^2 + 2(m - 1)t - m^2 > 0 \\ \dfrac{1}{2} \le t \le 2. \end{cases}$$

Ta có $a = 1$, $\Delta' = (m - 1)^2 + m^2 = 2m^2 - 2m + 1$,

$$f\left(\frac{1}{2}\right) = \frac{1}{4} + m - 1 - m^2 = -\left(m^2 - m + \frac{3}{4}\right) = -\left[\left(m - \frac{1}{2}\right)^2 + \frac{1}{2}\right] < 0,$$

$$f(2) = 4 + 4m - 4 - m^2 = -m(m - 4).$$

Vì $af\left(\dfrac{1}{2}\right) < 0$, nên phương trình $f(t) = 0$ có hai nghiệm phân biệt $t_1 < t_2$, và $\dfrac{1}{2}$ nằm giữa hai nghiệm đó: $t_1 < \dfrac{1}{2} < t_2$.

Bất phương trình $f(t) > 0$ có tập nghiệm là $T = (-\infty, t_1) \cup (t_2, +\infty)$. Hệ đã cho sẽ có nghiệm nếu $2$ nằm ngoài khoảng $(t_1, t_2)$ (H.12). Vậy ta phải có:

$$f(2) = -m(m - 4) > 0 \Leftrightarrow 0 < m < 4.$$

Với điều kiện này, tập nghiệm của hệ đã cho là $(t_2; 2]$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/200/figures/fig-20-tam-thuc-h10-h11-h12.svg' | relative_url }}" alt="Hình 10, 11, 12 — Minh họa hình học Thí dụ 1 và Thí dụ 2">
  <figcaption>Minh họa hình học: H.10, H.11 (Thí dụ 1) và H.12 (Thí dụ 2)</figcaption>
</figure>

Quay về ẩn $x$, ta có $1 - m + \sqrt{2m^2 - 2m + 1} < 2^{\sin x} \le 2$, từ đó:

$$\log_2\left(1 - m + \sqrt{2m^2 - 2m + 1}\right) < \sin x \le 1.$$

Giải ra ta được, với điều kiện $0 < m < 4$:

$$2\pi n + \arcsin\log_2\left(1 - m + \sqrt{2m^2 - 2m + 1}\right) < x < 2\pi n + \pi - \arcsin\log_2\left(1 - m + \sqrt{2m^2 - 2m + 1}\right).$$
