---
layout: thtt_article
title: "Bình luận về đề thi Đại học"
slug: "03-binh-luan-ve-de-thi-dai-hoc"
section: "Chuẩn bị thi vào Đại học"
author: "Nguyễn Anh Dũng – Đặng Thanh Hải"
issue: 350
month: "08"
year: 2006
magazine_pages: "4–5, 3"
pages: "4–5, 3"
lang: vi
permalink: /thtt/350/03-binh-luan-ve-de-thi-dai-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/350/photos/banner-binh-luan-dh.webp' | relative_url }}" alt="Bình luận về đề thi Đại học">
</figure>

*LTS. Bài viết giới thiệu hai phương pháp thường xuyên xuất hiện trong các đề thi tuyển sinh Đại học, Cao đẳng năm 2006 và những năm gần đây: phương pháp hàm số và phương pháp bất đẳng thức.*

## I. Phương pháp hàm số

### Câu IV.2 (Khối D)

*Chứng minh rằng với mọi $a > 0$, hệ phương trình sau có nghiệm duy nhất:*

$$\begin{cases} e^x - e^y = \ln(1 + x) - \ln(1 + y) & (1) \\ y - x = a & (2) \end{cases}$$

**Lời giải.** Điều kiện $x > -1, y > -1$. Rút $y = x + a$ từ $(2)$ thay vào $(1)$ được phương trình $f(x) = 0$ với

$$f(x) = e^{x+a} - e^x + \ln(1 + x) - \ln(1 + a + x).$$

Với $a > 0$ và $x > -1$ ta có $f'(x) = e^x(e^a - 1) + \dfrac{a}{(1 + x)(1 + a + x)} > 0$, nên $f(x)$ liên tục và đồng biến trên $(-1; +\infty)$. Mặt khác $\lim_{x \to -1^+} f(x) = -\infty$ và $\lim_{x \to +\infty} f(x) = +\infty$, nên $f(x) = 0$ có duy nhất nghiệm trên $(-1; +\infty)$.

**Lưu ý.** Học sinh dễ mắc sai lầm khi thấy hàm đồng biến đã vội kết luận phương trình $f(x) = 0$ có nghiệm duy nhất — cần kiểm tra thêm hàm liên tục và nhận cả giá trị âm lẫn dương.

- **Bài luyện tập 1** *(Đề TSĐH khối D, 2004)*: Chứng minh phương trình $x^5 - x^2 - 2x - 1 = 0$ có đúng một nghiệm.
- **Bài luyện tập 2** *(Đề dự bị TSĐH 2004)*: Chứng minh phương trình $x^{x+1} = (x + 1)^x$ có một nghiệm dương duy nhất.

### Câu IV.2 (Khối B)

*Cho $x, y \in \mathbb{R}$ thay đổi. Tìm giá trị nhỏ nhất của biểu thức*

$$A = \sqrt{(x - 1)^2 + y^2} + \sqrt{(x + 1)^2 + y^2} + |y - 2|.$$

**Lời giải.** Trong mặt phẳng $Oxy$, xét $M(1 - x; y)$ và $N(1 + x; y)$. Bất đẳng thức $OM + ON \ge MN$ cho:

$$\sqrt{(1 - x)^2 + y^2} + \sqrt{(1 + x)^2 + y^2} \ge \sqrt{4 + 4y^2} = 2\sqrt{1 + y^2},$$

đẳng thức khi $x = 0$. Suy ra $A \ge f(y) = 2\sqrt{1 + y^2} + |y - 2|$.
- Với $y \ge 2$: $f(y) = 2\sqrt{1 + y^2} + y - 2$ đồng biến.
- Với $y < 2$: $f(y) = 2\sqrt{1 + y^2} + 2 - y$, có $f'(y) = \dfrac{2y}{\sqrt{1 + y^2}} - 1 = 0 \Leftrightarrow y = \dfrac{1}{\sqrt{3}}$.

Lập bảng biến thiên suy ra $\min A = 2 + \sqrt{3}$, đạt được khi $(x; y) = \left(0; \dfrac{1}{\sqrt{3}}\right)$.

- **Bài luyện tập 3** *(Đề dự bị TSĐH 2004)*: Cho $f(x) = e^x - \sin x + \dfrac{x^2}{2}$. Tìm GTNN của $f(x)$ và chứng minh $f(x) = 3$ có đúng hai nghiệm.
- **Bài luyện tập 4** *(Đề dự bị TSĐH 2004)*: Gọi $(x; y)$ là nghiệm của hệ $\begin{cases} x - my = 2 - 4m \\ mx + y = 3m + 1 \end{cases}$ ($m$ là tham số). Tìm GTLN của $A = x^2 + y^2 - 2x$ khi $m$ thay đổi.

## II. Phương pháp bất đẳng thức

### Câu II.2 (Khối A)

*Giải hệ phương trình* $\begin{cases} x + y - \sqrt{xy} = 3 & (1) \\ \sqrt{x + 1} + \sqrt{y + 1} = 4 & (2) \end{cases}$ ($x, y \in \mathbb{R}$).

**Lời giải.** Điều kiện $xy \ge 0, x \ge -1, y \ge -1$. Từ $(1)$ có $x + y = 3 + \sqrt{xy} > 0 \Rightarrow x \ge 0, y \ge 0$.
- Từ $(1)$ theo BĐT Cauchy: $x + y = 3 + \sqrt{xy} \le 3 + \dfrac{1}{2}(x + y) \Rightarrow x + y \le 6 \quad (3)$.
- Từ $(2)$ theo BĐT Bunhiacovski: $4 = 1 \cdot \sqrt{x + 1} + 1 \cdot \sqrt{y + 1} \le \sqrt{2(x + y + 2)} \Rightarrow x + y \ge 6 \quad (4)$.

Từ $(3)$ và $(4)$ suy ra $x + y = 6$ và dấu bằng xảy ra, tức $x = y = 3$.

**Lưu ý (Khái quát hóa Câu II.2):**
1. Giải hệ $\begin{cases} x + y - \sqrt{xy} = a \\ \sqrt{x + b} + \sqrt{y + b} = c \end{cases}$ với $a \ge 0, c \ge 0, b = \dfrac{c^2}{4} - a$.
2. Tìm nghiệm không âm của hệ $\begin{cases} x_1 + \dots + x_n - \sqrt[n]{x_1 \cdots x_n} = a \\ \sqrt{x_1 + b} + \dots + \sqrt{x_n + b} = c \end{cases}$ ($n \ge 2$, $a \ge 0, c \ge 0, b = \dfrac{c^2}{n^2} - \dfrac{a}{n - 1}$).

### Câu IV.2 (Khối B) — Giải bằng BĐT Bunhiacovski

Áp dụng BĐT Bunhiacovski:

$$\sqrt{(x + 1)^2 + y^2} = \sqrt{\frac{3}{4} + \frac{1}{4}}\sqrt{(x + 1)^2 + y^2} \ge \left|\frac{\sqrt{3}}{2}(x + 1) + \frac{1}{2}y\right|,$$

$$\sqrt{(1 - x)^2 + y^2} \ge \left|\frac{\sqrt{3}}{2}(1 - x) + \frac{1}{2}y\right|.$$

Cộng thêm $|2 - y|$ và dùng BĐT trị tuyệt đối:

$$A \ge \left|\frac{\sqrt{3}}{2}(x + 1) + \frac{1}{2}y + \frac{\sqrt{3}}{2}(1 - x) + \frac{1}{2}y + 2 - y\right| = 2 + \sqrt{3}.$$

Đẳng thức xảy ra khi và chỉ khi $(x; y) = \left(0; \dfrac{1}{\sqrt{3}}\right)$.

**Lưu ý (Khái quát hóa):** Với $a \ge 0, b \ge \dfrac{a}{\sqrt{3}}$ cho trước, biểu thức $A = \sqrt{(x - a)^2 + y^2} + \sqrt{(x + a)^2 + y^2} + |y - b|$ đạt GTNN là $\min A = b + a\sqrt{3}$ tại $x = 0, y = \dfrac{a}{\sqrt{3}}$.
