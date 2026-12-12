---
layout: thtt_article
title: "Khai thác một bài toán thi chọn học sinh giỏi Quốc gia"
slug: "06-khai-thac-mot-bai-toan-thi-chon-hsg-quoc-gia"
section: "Bạn đọc tìm tòi"
author: "Từ Hữu Sơn – Nguyễn Lưu (GV THPT chuyên Hà Tĩnh)"
issue: 412
month: "10"
year: 2011
magazine_pages: "11–12, 31"
pages: "11–12, 31"
lang: vi
permalink: /thtt/412/06-khai-thac-mot-bai-toan-thi-chon-hsg-quoc-gia/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/412/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Trong Kì thi chọn học sinh giỏi Quốc gia năm 2011 có bài toán sau đây.

**✿ Bài toán 1.** *Cho $n$ là số nguyên dương. Chứng minh rằng với mọi số thực dương $x$ ta có bất đẳng thức*

$$\frac{x^n(x^n + 1)}{x^n + 1} \text{ (bản gốc: } \frac{x^n(x^{n+1} + 1)}{x^n + 1}\text{)} \le \left(\frac{x + 1}{2}\right)^{2n+1} \quad (1).$$

*(Lưu ý: ở dòng đề bài 1 trên bản in bị thiếu $+1$ ở số mũ tử số; trong toàn bộ biến đổi và các bài toán mở rộng bên dưới biểu thức chính xác là $\dfrac{x^n(x^{n+1} + 1)}{x^n + 1}$.)*

### Cách tiếp cận mới cho Bài toán 1

Biến đổi tương đương $(1)$:

$$x\left(\frac{x^{n+1} + 1}{x^n + 1}\right)^{\frac{1}{n}} \le \left(\frac{x + 1}{2}\right)^2\left(\frac{x + 1}{2}\right)^{\frac{1}{n}} \Leftrightarrow \left(\frac{2(x^{n+1} + 1)}{(x + 1)(x^n + 1)}\right)^{\frac{1}{n}} \le \frac{(x + 1)^2}{4x} \quad (2).$$

Vì $0 \le \dfrac{(x - 1)(x^n - 1)}{(x + 1)(x^n + 1)} < 1$ và $0 < \dfrac{1}{n} \le 1$, áp dụng bất đẳng thức Bernoulli:

$$\left(\frac{2(x^{n+1} + 1)}{(x + 1)(x^n + 1)}\right)^{\frac{1}{n}} = \left(1 + \frac{(x - 1)(x^n - 1)}{(x + 1)(x^n + 1)}\right)^{\frac{1}{n}} \le 1 + \frac{(x - 1)(x^n - 1)}{n(x + 1)(x^n + 1)}.$$

Do đó để chứng minh $(2)$, chỉ cần chứng minh

$$u_n = \frac{(x - 1)(x^n - 1)}{n(x + 1)(x^n + 1)} \le \frac{(x - 1)^2}{4x} \quad (3).$$

Dễ thấy $u_1 \le \dfrac{(x - 1)^2}{4x}$. Ta chứng minh tính đơn điệu giảm của $(u_n)$ qua bổ đề sau.

**Bổ đề.** *Với $m, n \in \mathbb{N}^*$, $m > n$, ta có $u_m \le u_n$ (4).*

*Chứng minh.* $u_m \le u_n \Leftrightarrow (x - 1)\bigl(m(x^n - 1)(x^m + 1) - n(x^m - 1)(x^n + 1)\bigr) \ge 0 \Leftrightarrow (x - 1)f(x) \ge 0$, với $f(x) = (m - n)x^{m+n} - (m + n)x^m + (m + n)x^n - m + n$.

Tính đạo hàm: $f'(x) = (m + n)x^{n-1}g(x)$ với $g(x) = (m - n)x^m - mx^{m-n} + n$. Vì $g'(x) = m(m - n)x^{m-n-1}(x^n - 1)$ đổi dấu từ âm sang dương tại $x = 1$ nên $g(x) \ge g(1) = 0 \Rightarrow f'(x) \ge 0$ (cũng có thể dùng AM–GM cho $m - n$ số $x^m$ và $n$ số $1$). Do $f(1) = 0$ nên $(x - 1)f(x) \ge 0$, suy ra $u_m \le u_n$.

Từ đó $u_n \le u_1 \le \dfrac{(x - 1)^2}{4x}$, hoàn tất chứng minh Bài toán 1.

### Mở rộng cho số mũ thực $\alpha$

Cách chứng minh tương tự vẫn đúng khi thay $n \in \mathbb{N}^*$ bằng số thực $\alpha \ge 1$:

**✿ Bài toán 2.** *Với mọi số thực $\alpha \ge 1$ và $x > 0$:*

$$\frac{x^\alpha(x^{\alpha+1} + 1)}{x^\alpha + 1} \le \left(\frac{x + 1}{2}\right)^{2\alpha+1}.$$

Đặt $\alpha = -\beta - 1$ (với $\beta \ge 1$) ta suy ra ngay kết quả cho $\alpha \le -2$:

**✿ Bài toán 3.** *Với mọi số thực $\alpha \le -2$ và $x > 0$:*

$$\frac{x^\alpha(x^{\alpha+1} + 1)}{x^\alpha + 1} \ge \left(\frac{x + 1}{2}\right)^{2\alpha+1} \quad (5).$$

Để khảo sát toàn bộ $\alpha \in \mathbb{R}$ (bao gồm khoảng $-2 < \alpha < 1$), cố định $x > 0$ ($x \ne 1$) và xét hàm số cùng dấu với $f(\alpha) = \left(\dfrac{x + 1}{2}\right)^{2\alpha+1} - \dfrac{x^\alpha(x^{\alpha+1} + 1)}{x^\alpha + 1}$:

$$g(\alpha) = (2\alpha + 1)\ln\frac{x + 1}{2} - \alpha\ln x - \ln(x^{\alpha+1} + 1) + \ln(x^\alpha + 1).$$

Ta có $g(0) = g(-1) = g\left(-\dfrac{1}{2}\right) = 0$ (6), và

$$g'(\alpha) = \ln\frac{(x + 1)^2}{4x} - \frac{(x - 1)x^\alpha\ln x}{(x^\alpha + 1)(x^{\alpha+1} + 1)}.$$

Phương trình $g'(\alpha) = 0$ quy về phương trình bậc hai đối với $x^\alpha$ nên có tối đa $2$ nghiệm phân biệt. Suy ra $g(\alpha) = 0$ có tối đa $3$ nghiệm phân biệt, tức đúng $3$ nghiệm là $-1, -\dfrac{1}{2}, 0$. Kết hợp tính liên tục và dấu của $g(\alpha)$ khi $\alpha \ge 1$ (dương) và $\alpha \le -2$ (âm), ta lập được bảng xét dấu của $g(\alpha)$ trên $\mathbb{R}$:

- $g(\alpha) > 0$ khi $\alpha \in \left(-1; -\dfrac{1}{2}\right) \cup (0; +\infty)$;
- $g(\alpha) < 0$ khi $\alpha \in (-\infty; -1) \cup \left(-\dfrac{1}{2}; 0\right)$.

*(Lưu ý: ở bảng xét dấu trên trang 12 bản in có sự đảo dấu nhẹ so với kết luận chính xác ở Bài toán 4 trên trang 31.)*

Từ đó thu được kết quả hoàn chỉnh:

**✿ Bài toán 4.** *Với mọi số thực $\alpha$ và mọi $x > 0$:*
1) $\dfrac{x^\alpha(x^{\alpha+1} + 1)}{x^\alpha + 1} \le \left(\dfrac{x + 1}{2}\right)^{2\alpha+1}$ với $\alpha \ge 0$ hoặc $-1 \le \alpha \le -\dfrac{1}{2}$.
2) $\dfrac{x^\alpha(x^{\alpha+1} + 1)}{x^\alpha + 1} \ge \left(\dfrac{x + 1}{2}\right)^{2\alpha+1}$ với $\alpha < -1$ hoặc $-\dfrac{1}{2} < \alpha < 0$.

**✿ Bài toán 5 (Dạng thuần nhất hai biến).** *Với mọi $a, b > 0$ và $\alpha \in \mathbb{R}$:*
1) $a^\alpha b^\alpha(a^{\alpha+1} + b^{\alpha+1}) \le (a^\alpha + b^\alpha)\left(\dfrac{a + b}{2}\right)^{2\alpha+1}$ với $\alpha \ge 0$ hoặc $-1 \le \alpha \le -\dfrac{1}{2}$.
2) $a^\alpha b^\alpha(a^{\alpha+1} + b^{\alpha+1}) \ge (a^\alpha + b^\alpha)\left(\dfrac{a + b}{2}\right)^{2\alpha+1}$ với $\alpha < -1$ hoặc $-\dfrac{1}{2} < \alpha < 0$ *(bản in ghi nhầm dấu $\le$ ở ý 2)*.

*Chứng minh:* Chia hai vế cho $b^{2\alpha+1} > 0$ và đặt $x = \dfrac{a}{b}$, đưa về Bài toán 4.
