---
layout: thtt_article
title: "Sử dụng tính chất giá trị tuyệt đối giải phương trình, bất phương trình chứa dấu giá trị tuyệt đối"
slug: "09-su-dung-tinh-chat-gia-tri-tuyet-doi"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Mai Thắng (Nha Trang, Khánh Hòa)"
issue: 255
month: "09"
year: 1998
magazine_pages: "19–21"
pages: "19–21"
lang: vi
permalink: /thtt/255/09-su-dung-tinh-chat-gia-tri-tuyet-doi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/255/photos/banner-thi-dai-hoc.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn chuẩn bị thi vào đại học">
</figure>

Bài viết giới thiệu cách vận dụng các tính chất cơ bản của giá trị tuyệt đối để khử dấu giá trị tuyệt đối một cách ngắn gọn khi giải các phương trình và bất phương trình thường gặp trong kì thi tuyển sinh đại học.

## I. Hệ thống lí thuyết

Với mọi $A \in \mathbb{R}$, ta có $|A| = A$ nếu $A \ge 0$ và $|A| = -A$ nếu $A < 0$.

**1)** $|a + b| \le |a| + |b|$.

*Chứng minh.* Bất đẳng thức tương đương với $a^2 + 2ab + b^2 \le a^2 + 2|ab| + b^2 \Leftrightarrow ab \le |ab|$ (luôn đúng). Dấu "$=$" xảy ra $\Leftrightarrow ab \ge 0$.

Hệ quả:
- **1-1)** $|a + b| < |a| + |b| \Leftrightarrow ab < 0$.
- **1-2)** $|a + b| = |a| + |b| \Leftrightarrow ab \ge 0$.
- **1-3)** $|a| + |b| = a + b \Leftrightarrow \begin{cases} a \ge 0 \\ b \ge 0. \end{cases}$
- **1-4)** $|a| + |b| = a - b \Leftrightarrow \begin{cases} a \ge 0 \\ b \le 0 \end{cases}$ (thay $b$ bởi $-b$ trong 1-3).

**2)** $|a - b| \ge |a| - |b|$.

*Chứng minh.* Áp dụng tính chất 1): $|a| = |(a - b) + b| \le |a - b| + |b| \Leftrightarrow |a| - |b| \le |a - b|$. Dấu "$=$" xảy ra $\Leftrightarrow b(a - b) \ge 0$.

Hệ quả:
- **2-1)** $|a - b| = |a| - |b| \Leftrightarrow b(a - b) \ge 0$.
- **2-2)** $|a - b| > |a| - |b| \Leftrightarrow b(a - b) < 0$.

## II. Các bài toán vận dụng

### Bài toán 1 *(Sử dụng 1-2; Đề thi ĐH Thủy Sản – 1997)*
Giải phương trình:
$$\sqrt{x - 2\sqrt{x - 1}} + \sqrt{x + 3 - 4\sqrt{x - 1}} = 1 \quad (1)$$

**Lời giải.**
$$(1) \Leftrightarrow \sqrt{(\sqrt{x - 1} - 1)^2} + \sqrt{(\sqrt{x - 1} - 2)^2} = 1 \quad (2)$$
$$\Leftrightarrow |\sqrt{x - 1} - 1| + |2 - \sqrt{x - 1}| = |(\sqrt{x - 1} - 1) + (2 - \sqrt{x - 1})|$$
$$\Leftrightarrow (\sqrt{x - 1} - 1)(2 - \sqrt{x - 1}) \ge 0 \Leftrightarrow 1 \le \sqrt{x - 1} \le 2 \Leftrightarrow 2 \le x \le 5.$$

*Kết luận:* Nghiệm của phương trình là $2 \le x \le 5$.

*Nhận xét:* (1) Nhiều thí sinh chỉ tìm được hai đầu mút $x = 2$ và $x = 5$. (2) Có thể áp dụng **1-3**:
$$(2) \Leftrightarrow |\sqrt{x - 1} - 1| + |2 - \sqrt{x - 1}| = (\sqrt{x - 1} - 1) + (2 - \sqrt{x - 1}) \Leftrightarrow \begin{cases} \sqrt{x - 1} \ge 1 \\ \sqrt{x - 1} \le 2 \end{cases} \Leftrightarrow 2 \le x \le 5.$$

### Bài toán 2
Giải bất phương trình:
$$\left|\frac{\operatorname{tg} x}{\operatorname{tg} x - 1}\right| + |\operatorname{tg} x| > \frac{\operatorname{tg}^2 x}{|\operatorname{tg} x - 1|} \quad (1)$$

**Lời giải.** *(Sử dụng 1-1)*

$$(1) \Leftrightarrow \left|\frac{\operatorname{tg} x}{\operatorname{tg} x - 1}\right| + |\operatorname{tg} x| > \left|\frac{\operatorname{tg} x}{\operatorname{tg} x - 1} + \operatorname{tg} x\right| \Leftrightarrow \frac{\operatorname{tg}^2 x}{\operatorname{tg} x - 1} < 0$$
$$\Leftrightarrow \begin{cases} \operatorname{tg} x \ne 0 \\ \operatorname{tg} x < 1 \end{cases} \Leftrightarrow \begin{cases} x \ne k\pi \\ -\dfrac{\pi}{2} + k\pi < x < \dfrac{\pi}{4} + k\pi \end{cases} \Leftrightarrow \left[\begin{aligned} &-\frac{\pi}{2} + k\pi < x < k\pi \\ &k\pi < x < \frac{\pi}{4} + k\pi \end{aligned}\right. \quad (k \in \mathbb{Z}).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/255/figures/fig-09-bt2-tg.svg' | relative_url }}" alt="Đường tròn lượng giác biểu diễn nghiệm bài toán 2 theo trục tg x">
  <figcaption>Biểu diễn nghiệm trên đường tròn lượng giác (Bài toán 2)</figcaption>
</figure>

*Nhận xét:* Có thể giải bằng **2-2**:
$$(1) \Leftrightarrow \left|\left(\frac{\operatorname{tg} x}{\operatorname{tg} x - 1} + \operatorname{tg} x\right) - \operatorname{tg} x\right| > \left|\frac{\operatorname{tg} x}{\operatorname{tg} x - 1} + \operatorname{tg} x\right| - |\operatorname{tg} x| \Leftrightarrow \frac{\operatorname{tg}^2 x}{\operatorname{tg} x - 1} < 0.$$

### Bài toán 3
Giải và biện luận theo tham số $m$ bất phương trình:
$$|\operatorname{cotg}^2 x - \operatorname{cotg} x| < |\operatorname{cotg}^2 x - m| + |m - \operatorname{cotg} x| \quad (1)$$
*(Chú ý: bản in dòng đề bị thiếu số hạng $+ |m - \operatorname{cotg} x|$, đã thể hiện đầy đủ ở bước biến đổi).*

**Lời giải.** *(Sử dụng 2-2)*

$$(1) \Leftrightarrow |(\operatorname{cotg}^2 x - \operatorname{cotg} x) - (m - \operatorname{cotg} x)| > |\operatorname{cotg}^2 x - \operatorname{cotg} x| - |m - \operatorname{cotg} x|$$
$$\Leftrightarrow (m - \operatorname{cotg} x)(\operatorname{cotg}^2 x - m) < 0 \Leftrightarrow (\operatorname{cotg} x - m)(\operatorname{cotg}^2 x - m) > 0 \quad (2)$$

- Khi $m = 0$: $(2) \Leftrightarrow \operatorname{cotg} x > 0$ (H.1) $\Leftrightarrow k\pi < x < \dfrac{\pi}{2} + k\pi$ ($k \in \mathbb{Z}$) (3).
- Khi $m < 0$: $(2) \Leftrightarrow \operatorname{cotg} x > m$ (H.2) $\Leftrightarrow k\pi < x < \operatorname{arccotg} m + k\pi$ ($k \in \mathbb{Z}$) (4).
- Khi $m > 0$: $(2) \Leftrightarrow (\operatorname{cotg} x + \sqrt{m})(\operatorname{cotg} x - \sqrt{m})(\operatorname{cotg} x - m) > 0$. Với trường hợp điển hình $m > \sqrt{m}$ (H.3, H.4):
  $$\Leftrightarrow \left[\begin{aligned} &\operatorname{cotg} x > m \quad (\text{H.3}) \\ &-\sqrt{m} < \operatorname{cotg} x < \sqrt{m} \quad (\text{H.4}) \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &k\pi < x < \operatorname{arccotg} m + k\pi \\ &\operatorname{arccotg}\sqrt{m} + k\pi < x < \operatorname{arccotg}(-\sqrt{m}) + k\pi \end{aligned}\right. \quad (5)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/255/figures/fig-09-bt3-cotg.svg' | relative_url }}" alt="Bốn đường tròn lượng giác H.1, H.2, H.3, H.4 của Bài toán 3">
  <figcaption>Các hình H.1, H.2, H.3, H.4 biểu diễn nghiệm Bài toán 3</figcaption>
</figure>

*Kết luận:* Nghiệm của bất phương trình lần lượt là (3) khi $m = 0$, (4) khi $m < 0$, và (5) khi $m > 0$.

*Nhận xét:* Có thể giải bằng **1-1**:
$$(1) \Leftrightarrow |(\operatorname{cotg}^2 x - m) + (m - \operatorname{cotg} x)| < |\operatorname{cotg}^2 x - m| + |m - \operatorname{cotg} x| \Leftrightarrow (m - \operatorname{cotg} x)(\operatorname{cotg}^2 x - m) < 0.$$

### Bài toán 4
Tìm giá trị của tham số $a$ để phương trình sau có nghiệm và tính nghiệm đó:
$$\sqrt{x - 4a + 16} = 2\sqrt{x - 2a + 4} - \sqrt{x} \quad (1)$$

**Lời giải.** *(Sử dụng 2-1)*

$$(1) \Leftrightarrow \sqrt{x - 4a + 16} + \sqrt{x} = 2\sqrt{x - 2a + 4}.$$
Bình phương hai vế thu được $\sqrt{x}\sqrt{x - 4a + 16} = x - 2a$; bình phương tiếp hai vế cho $x = \dfrac{a^2}{4}$ (2) là nghiệm duy nhất có thể có. Thay (2) vào (1):
$$\sqrt{a^2 - 16a + 64} = 2\sqrt{a^2 - 8a + 16} - \sqrt{a^2} \Leftrightarrow |a - 8| = 2|a - 4| - |a|$$
$$\Leftrightarrow |(2a - 8) - a| = |2a - 8| - |a| \Leftrightarrow a(a - 8) \ge 0 \Leftrightarrow a \le 0 \text{ hoặc } a \ge 8.$$

*Kết luận:* Khi $a \le 0$ hoặc $a \ge 8$, phương trình có nghiệm duy nhất $x = \dfrac{a^2}{4}$.

*Nhận xét:* Có thể dùng **1-2**: $|a - 8| + |a| = |2a - 8| = |(a - 8) + a| \Leftrightarrow a(a - 8) \ge 0$.

### Bài toán 5
Giải và biện luận phương trình theo tham số $a$:
$$\sqrt{\log_a\sqrt[4]{ax} + \log_x\sqrt[4]{ax}} + \sqrt{\log_a\sqrt[4]{\frac{x}{a}} + \log_x\sqrt[4]{\frac{x}{a}}} = \sqrt{\log_a x} \quad (1)$$

**Lời giải.** *(Sử dụng 1-3)*

Điều kiện: $0 < a \ne 1$ và $\log_a x > 0$ (2). Khi đó:
$$(1) \Leftrightarrow \sqrt{\log_a x + \log_x a + 2} + \sqrt{\log_a x + \log_x a - 2} = 2\sqrt{\log_a x}$$
$$\Leftrightarrow \sqrt{\frac{(\log_a x + 1)^2}{\log_a x}} + \sqrt{\frac{(\log_a x - 1)^2}{\log_a x}} = 2\sqrt{\log_a x} \quad (3)$$
$$\Leftrightarrow |\log_a x + 1| + |\log_a x - 1| = 2\log_a x = (\log_a x + 1) + (\log_a x - 1)$$
$$\Leftrightarrow \begin{cases} \log_a x + 1 \ge 0 \\ \log_a x - 1 \ge 0 \end{cases} \Leftrightarrow \log_a x \ge 1 = \log_a a \Leftrightarrow \left[\begin{aligned} &x \ge a && \text{nếu } a > 1 \\ &0 < x \le a && \text{nếu } 0 < a < 1. \end{aligned}\right.$$

*Kết luận:* Nếu $a > 1$ nghiệm là $x \ge a$; nếu $0 < a < 1$ nghiệm là $0 < x \le a$; nếu $a \le 0$ hoặc $a = 1$ phương trình vô nghiệm.

*Nhận xét:* Có thể dùng **1-2** với $|\log_a x + 1| + |\log_a x - 1| = |(\log_a x + 1) + (\log_a x - 1)|$, dùng **1-4** với $|\log_a x + 1| + |1 - \log_a x| = (\log_a x + 1) - (1 - \log_a x)$, hoặc dùng trực tiếp định nghĩa giá trị tuyệt đối vì $\log_a x > 0$.

### Bài toán 6
Giải và biện luận theo tham số $a, b$ phương trình:
$$\sqrt{2(x^2 - x\sqrt{x^2 - a^2}) - a^2} + \sqrt{2(x^2 + x\sqrt{x^2 - a^2}) - a^2} = |x - b| + |x + b| \quad (1)$$

**Lời giải.** *(Sử dụng hai chiều tính chất 1-2)*

$$(1) \Leftrightarrow \begin{cases} x^2 \ge a^2 \\ \sqrt{(x - \sqrt{x^2 - a^2})^2} + \sqrt{(x + \sqrt{x^2 - a^2})^2} = \lvert x - b \rvert + \lvert x + b \rvert \end{cases}$$

$$\Leftrightarrow \begin{cases} x^2 \ge a^2 \\ \lvert x - \sqrt{x^2 - a^2} \rvert + \lvert x + \sqrt{x^2 - a^2} \rvert = \lvert x - b \rvert + \lvert x + b \rvert. \end{cases}$$

Vì $(x - \sqrt{x^2 - a^2})(x + \sqrt{x^2 - a^2}) = a^2 \ge 0$ với mọi $x^2 \ge a^2$, hệ tương đương với:
$$\begin{cases} x^2 \ge a^2 \\ \lvert 2x \rvert = \lvert x - b \rvert + \lvert x + b \rvert \end{cases} \Leftrightarrow \begin{cases} x^2 \ge a^2 \\ \lvert (x - b) + (x + b) \rvert = \lvert x - b \rvert + \lvert x + b \rvert \end{cases}$$

$$\Leftrightarrow \begin{cases} x^2 \ge a^2 \\ (x - b)(x + b) \ge 0 \end{cases} \Leftrightarrow \begin{cases} x^2 \ge a^2 \\ x^2 \ge b^2. \end{cases}$$

*Kết luận:*
1. Khi $a = b = 0$: mọi $x \in \mathbb{R}$ đều là nghiệm.
2. Khi $|a| \ge |b|$: nghiệm là $x \notin (-|a|; |a|)$.
3. Khi $|a| \le |b|$: nghiệm là $x \notin (-|b|; |b|)$.

## III. Các bài toán tự luyện

1. Giải các phương trình và bất phương trình:
   - a) $\sqrt{x + 2 + 2\sqrt{x + 1}} + \sqrt{x + 10 - 6\sqrt{x + 1}} = 2\sqrt{x + 2 - 2\sqrt{x + 1}}$;
   - b) $\dfrac{\operatorname{cotg}^2 x}{|\operatorname{cotg} x - 1|} = \left|\dfrac{\operatorname{cotg} x}{\operatorname{cotg} x - 1}\right| + \operatorname{cotg} x$;
   - c) $\dfrac{\operatorname{tg}^2 x}{|\operatorname{tg} x - 1|} < |\operatorname{tg} x + 1| + \dfrac{1}{|\operatorname{tg} x - 1|}$;
   - d) $\sqrt{x + 3 - 4\sqrt{x - 1}} + \sqrt{x + 8 - 6\sqrt{x - 1}} > 1$.
2. Tìm tất cả các nghiệm của hệ sau thỏa mãn $x < 0, y < 0$:
   $$\begin{cases} \left|y + \dfrac{1}{x}\right| + \left|\dfrac{13}{6} + x - y\right| = \dfrac{13}{6} + x + \dfrac{1}{x} \\ x^2 + y^2 = \dfrac{97}{36}. \end{cases}$$
3. Giải và biện luận theo tham số $m$:
   - a) $|\operatorname{tg} x(\operatorname{tg} x - 1)| + |\operatorname{tg}^2 x - m| = |\operatorname{tg} x - m|$;
   - b) $\sqrt{\log_m x^2} < \sqrt{\log_m\sqrt{mx} + \log_x\sqrt{mx}} + \sqrt{\log_m\sqrt{\dfrac{x}{m}} + \log_x\sqrt{\dfrac{m}{x}}}$;
   - c) $\dfrac{\operatorname{cotg}^2 x}{|\operatorname{cotg} x - m|} < |\operatorname{cotg} x + m| + \dfrac{m}{|\operatorname{cotg} x - m|}$;
   - d) $|\operatorname{tg}^2 x - 1| \cdot |\operatorname{tg}^2 x - 3| + |\operatorname{tg}^2 x - m| > |\operatorname{tg}^4 x - 3\operatorname{tg}^2 x + 3 - m|$.
4. Tìm tất cả các giá trị của tham số $a$ sao cho phương trình $a^3 + a^2|a + x| + |a^2 x + 1| = 1$ có không ít hơn 4 nghiệm nguyên phân biệt (gợi ý: sử dụng **1-4**).
