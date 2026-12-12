---
layout: thtt_article
title: "Cặp đôi hoàn hảo trong giải hệ phương trình hai ẩn"
slug: 09-cap-doi-hoan-hao-trong-giai-he-phuong-trinh-hai-an
section: "Diễn đàn dạy học Toán"
author: "Huỳnh Văn Minh (GV Trường PTDTNT Sa Thầy, Kon Tum)"
issue: 470
month: "08"
year: 2016
magazine_pages: "33–34, tiếp tr. 26"
pages: [35, 36, 28]
lang: vi
permalink: /thtt/470/09-cap-doi-hoan-hao-trong-giai-he-phuong-trinh-hai-an/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/470/photos/header-dien-dan-dht.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học Toán">
</figure>

## I. Mở đầu

Trong những năm gần đây, đặc biệt là khi Bộ Giáo dục và Đào tạo triển khai tổ chức kì thi THPT Quốc gia, kì thi hai trong một. Phương trình và hệ phương trình lại xuất hiện với những "diện mạo" mới. Với diện mạo mới, để giải hệ phương trình người học cần những kĩ thuật, phương pháp mới. Kiến thức về phương pháp tọa độ trong mặt phẳng đã được học trong chương trình Hình học 10, việc vận dụng kiến thức này trong giải bài toán ôn thi THPT Quốc gia là không mới. Tuy nhiên, bài viết cung cấp một cách nhìn khác về ứng dụng của phương trình đường thẳng trong việc giải hệ phương trình. Trong bài viết, kiến thức đường thẳng được kết hợp khá "hoàn hảo" với kiến thức hàm số (được học trong chương trình Giải tích 12) tạo ra cặp đôi hoàn hảo về phương pháp giải hệ phương trình vô tỉ. Sau đây là một số ví dụ cho việc sử dụng cặp đôi hoàn hảo *"đường thẳng và hàm số"* trong giải hệ phương trình vô tỉ. Lời giải mỗi bài toán được thực hiện qua hai bước:

- *Bước 1:* Sử dụng công cụ hàm số tạo tiền đề cho công cụ đường thẳng giải quyết bài toán.
- *Bước 2:* Giải phương trình bằng phương pháp "tham số hóa đường thẳng", đây là công cụ đường thẳng.

Mỗi bước trên là một trong "Cặp đôi hoàn hảo".

---

## II. Nội dung

### Bài toán 1
Giải hệ phương trình sau:

$$\begin{cases} 8x^3 - y^3 = 6(6x^2 + y^2) - 56x + 13y + 40 & (1) \\ 3\sqrt[3]{2x + 4} + 2\sqrt[3]{x + y} = 8. & (2) \end{cases}$$

**Phân tích.**

- Phương trình $(1)$ là phương trình đa thức bậc 3 hai ẩn, để sử dụng công cụ hàm số, trong trường hợp này, ta cần chuyển đổi phương trình về một đẳng thức hàm số có dạng $f(u) = f(v)$, trong đó $f(t)$ là hàm đơn điệu (đồng biến hoặc nghịch biến).
- Khi đó ta có $f(u) = f(v) \Leftrightarrow u = v$. Khi đó ta có đẳng thức quan hệ giữa hai biến $x$ và $y$.
- Khi phân tích đưa phương trình $(1)$ về dạng mỗi vế phương trình chứa một biến ta thấy vế đa thức biến $x$ có chứa đại lượng $8x^3 = (2x)^3$ nên ta biến đổi về đa thức bậc 3 có dạng $(2x - a)^3 + n(2x - a) + m$, trong đó $a, n, m$ là hệ số thực (*ta dùng phương pháp đồng nhất thức để tìm ra các hệ số này*) và sử dụng hàm số $f(t) = t^3 + nt$.
- Biến đổi đẳng thức, kết hợp với phương trình $(2)$ ta có phương trình vô tỉ một ẩn.
- Đến đây, ta khai thác kiến thức về phương trình đường thẳng trong hệ tọa độ mặt phẳng $Oxy$ (*gồm: phương trình đường thẳng dạng tổng quát, phương trình đường thẳng dạng tham số và thao tác chuyển đổi giữa hai dạng phương trình*) để giải quyết bài toán.

**Lời giải.**

*Bước 1.* Biến đổi $(1)$:

$$(1) \Leftrightarrow (2x)^3 - 36x^2 + 56x = y^3 + 6y^2 + 13y + 40. \tag{1'}$$

Ta có $\operatorname{VT}(1') \equiv (2x - a)^3 + n(2x - a) + m \equiv 8x^3 - 12ax^2 + (6a^2 + 2n)x - a^3 - na + m$

$$\Leftrightarrow \begin{cases} -12a = -36 \\ 6a^2 + 2n = 56 \\ -a^3 - na + m = 0 \end{cases} \Leftrightarrow \begin{cases} a = 3 \\ n = 1 \\ m = 30. \end{cases}$$

Suy ra $\operatorname{VT}(1') \equiv (2x - 3)^3 + (2x - 3) + 30$. Biến đổi $\operatorname{VP}(1')$ theo kết quả của $\operatorname{VT}(1')$, ta có:

$$\operatorname{VP}(1') \equiv (y - b)^3 + (y - b) + 30 \equiv y^3 - 3by^2 + (3b^2 + 1)y - b^3 - b + 30$$

$$\Leftrightarrow \begin{cases} -3b = 6 \\ 3b^2 + 1 = 13 \\ -b^3 - b + 30 = 40 \end{cases} \Leftrightarrow b = -2.$$

Từ đó suy ra $\operatorname{VP}(1') \equiv (y + 2)^3 + (y + 2) + 30$.

$$\operatorname{VT}(1') = \operatorname{VP}(1') \Leftrightarrow (2x - 3)^3 + (2x - 3) = (y + 2)^3 + (y + 2).$$

Xét hàm số $f(t) = t^3 + t$, xác định trên $\mathbb{R}$, có đạo hàm $f'(t) = 3t^2 + 1 > 0,\; \forall t \in \mathbb{R}$ nên $f(t)$ đồng biến trên $\mathbb{R}$. Do đó $(1) \Leftrightarrow 2x - 3 = y + 2 \Rightarrow y = 2x - 5$ thay vào $(2)$ ta có:

$$3\sqrt[3]{2x + 4} + 2\sqrt[3]{3x - 5} = 8. \tag{3}$$

*Bước 2.* Đặt $X = \sqrt[3]{2x + 4},\; Y = \sqrt[3]{3x - 5}$.

Phương trình $(3)$ được viết lại $3X + 2Y = 8$ $(4)$ (*là phương trình đường thẳng trong mặt phẳng $OXY$*), nên $(4) \Leftrightarrow \begin{cases} X = 2t \\ Y = 4 - 3t \end{cases}$ $(*)$.

Do đó $(*)$ tương đương với

$$\begin{cases} \sqrt[3]{2x + 4} = 2t \\ \sqrt[3]{3x - 5} = 4 - 3t \end{cases} \Leftrightarrow \begin{cases} 2x + 4 = 8t^3 \\ 3x - 5 = -27t^3 + 108t^2 - 144t + 64 \end{cases}$$

$$\Leftrightarrow \begin{cases} 6x + 12 = 24t^3 \\ 6x - 10 = -54t^3 + 216t^2 - 288t + 128 \end{cases}$$

$$\Rightarrow 78t^3 - 216t^2 + 288t - 150 = 0 \Leftrightarrow t = 1.$$

Với $t = 1$, ta có $\sqrt[3]{2x + 4} = 2 \Leftrightarrow x = 2 \Rightarrow y = -1$.

*Kết luận:* Tập nghiệm của hệ là $S = \{(2; -1)\}$.

---

### Bài toán 2
Giải hệ phương trình:

$$\begin{cases} (x^2 - 1)(y + 2) = x(y^2 + 4y + 3) & (1) \\ 2\sqrt[3]{2x + y} + 3\sqrt{6 - 5x} = 8. & (2) \end{cases}$$

**Phân tích.**

- Phương trình $(1)$ là phương trình hai ẩn $x, y$. Sử dụng kiến thức về hàm số ta cố gắng phân tích để đưa $(1)$ về một đẳng thức hàm số dạng $f(u) = f(v)$, mỗi vế chứa một biến $x, y$, với $f$ là hàm số đơn điệu (đồng biến hoặc nghịch biến).
- Từ $f(u) = f(v) \Leftrightarrow u = v$. Khi đó ta có đẳng thức quan hệ giữa hai biến $x$ và $y$.
- Biến đổi đẳng thức, kết hợp với phương trình $(2)$ ta đi đến phương trình vô tỉ một ẩn.
- Đến đây, ta khai thác kiến thức về phương trình đường thẳng trong mặt phẳng tọa độ $Oxy$ để giải quyết bài toán.

**Lời giải.**

*Bước 1.* Điều kiện: $6 - 5x \ge 0 \Leftrightarrow x \le \dfrac{6}{5}$.

- Xét $\begin{cases} x = 0 \\ y = -2 \end{cases}$ không thỏa mãn phương trình $(2)$ nên hệ không nhận nghiệm $(0; -2)$.
- Với $\begin{cases} x = 0 \\ y \ne -2 \end{cases}$ không thỏa mãn phương trình $(1)$.
- Với $\begin{cases} x \ne 0 \\ y = -2 \end{cases}$ không thỏa mãn phương trình $(1)$.
- Với $\begin{cases} x \ne 0 \\ y \ne -2 \end{cases} \Leftrightarrow x(y + 2) \ne 0$. Chia hai vế phương trình $(1)$ cho $x(y + 2)$ ta có

$$\frac{x^2 - 1}{x} = \frac{y^2 + 4y + 3}{y + 2} \Leftrightarrow x - \frac{1}{x} = y + 2 - \frac{1}{y + 2}. \tag{3}$$

Xét hàm số $f(t) = t - \dfrac{1}{t}$ xác định trên $D = \mathbb{R} \setminus \{0\}$, có đạo hàm $f'(t) = 1 + \dfrac{1}{t^2} > 0,\; \forall t \in D$ nên $f(t)$ đồng biến trên mỗi khoảng xác định của $D$.

Ta có $(3) \Leftrightarrow x = y + 2 \Leftrightarrow y = x - 2$ thay vào phương trình $(2)$ ta được

$$2\sqrt[3]{3x - 2} + 3\sqrt{6 - 5x} = 8. \tag{4}$$

*Bước 2.* Đặt $X = \sqrt[3]{3x - 2},\; Y = \sqrt{6 - 5x},\; Y \ge 0$. Khi đó phương trình $(4)$ được viết lại $2X + 3Y = 8$ $(5)$ (*là phương trình đường thẳng*). Ta có

$$(5) \Leftrightarrow \begin{cases} X = 1 + 3t \\ Y = 2 - 2t \end{cases} \Leftrightarrow \begin{cases} \sqrt[3]{3x - 2} = 1 + 3t \\ \sqrt{6 - 5x} = 2 - 2t,\; t \le 1 \end{cases}$$

$$\Leftrightarrow \begin{cases} 3x - 2 = 27t^3 + 27t^2 + 9t + 1 \\ 6 - 5x = 4t^2 - 8t + 4,\; t \le 1, \end{cases}$$

suy ra phương trình ẩn $t$: $135t^3 + 147t^2 + 21t + 9 = 0 \Leftrightarrow t = -1$.

Với $t = -1$ ta có $\sqrt[3]{3x - 2} = -2 \Leftrightarrow x = -2 \Rightarrow y = -4$.

*Kết luận:* Tập nghiệm của hệ là $S = \{(-2; -4)\}$.

---

### Bài toán 3
Giải hệ phương trình sau:

$$\begin{cases} \dfrac{y + 1}{x^2 + 2} = \dfrac{x^4 + 2x^2 + 4}{y^2 + 3} & (1) \\ 3x = y + \sqrt{2x - 1}. & (2) \end{cases}$$

**Phân tích.**

- Phương trình $(1)$ là phương trình hai ẩn $x, y$. Sử dụng kiến thức về hàm số ta cố gắng phân tích để đưa $(1)$ về một đẳng thức hàm số dạng $f(u) = f(v)$, mỗi vế chứa một biến $x, y$, với $f$ là hàm số đơn điệu (đồng biến hoặc nghịch biến).
- Khi đó $f(u) = f(v) \Leftrightarrow u = v$. Ta có đẳng thức quan hệ giữa hai biến $x$ và $y$.
- Biến đổi đẳng thức, kết hợp với phương trình $(2)$ ta có phương trình vô tỉ một ẩn.
- Đến đây, ta khai thác kiến thức về phương trình đường thẳng trong mặt phẳng tọa độ $Oxy$ để giải quyết bài toán.

**Lời giải.**

*Bước 1.* Điều kiện: $2x - 1 \ge 0 \Leftrightarrow x \ge \dfrac{1}{2}$.

Nhân hai vế phương trình $(1)$ với $(y^2 + 3)(x^2 + 2)$ ta có phương trình

$$(y + 1)(y^2 + 3) = (x^2 + 2)(x^4 + 2x^2 + 4) \Leftrightarrow (y + 1)(y^2 + 3) = \left((x^2 + 1) + 1\right)\left((x^2 + 1)^2 + 3\right). \tag{3}$$

Xét hàm số $f(t) = (t + 1)(t^2 + 3) = t^3 + t^2 + 3t + 3$ xác định trên $\mathbb{R}$, có đạo hàm $f'(t) = 3t^2 + 2t + 3 > 0,\; \forall t \in \mathbb{R}$ nên $f(t)$ đồng biến trên $\mathbb{R}$.

Vậy $(3) \Leftrightarrow f(y) = f(x^2 + 1) \Leftrightarrow y = x^2 + 1$, thay vào phương trình $(2)$ ta được phương trình

$$x^2 - 3x + \sqrt{2x - 1} + 1 = 0. \tag{4}$$

*Bước 2.* Đặt $X = \sqrt{2x - 1},\; Y = x^2 - 3x,\; (X \ge 0)$ khi đó phương trình $(4)$ được viết lại $X + Y + 1 = 0$ $(5)$ (*là phương trình đường thẳng*). Ta có:

$$(5) \Leftrightarrow \begin{cases} X = t,\; t \ge 0 \\ Y = -1 - t \end{cases} \Leftrightarrow \begin{cases} \sqrt{2x - 1} = t,\; t \ge 0 \\ x^2 - 3x = -1 - t \end{cases}$$

$$\Leftrightarrow \begin{cases} 2x - 1 = t^2 \\ x^2 - 3x = -1 - t \end{cases} \Leftrightarrow \begin{cases} 4x^2 - 4x + 1 = t^4 \\ 4x^2 - 12x = -4 - 4t \end{cases}$$

$$\Rightarrow t^4 - 4t^2 + 4t - 1 = 0 \Leftrightarrow \left[\begin{array}{l} t = 1 \\ t = -1 + \sqrt{2} \\ t = -1 - \sqrt{2}. \end{array}\right.$$

Do $t \ge 0$ nên không nhận $t = -1 - \sqrt{2}$.

- Với $t = 1 \Rightarrow \sqrt{2x - 1} = 1 \Leftrightarrow x = 1 \Rightarrow y = x^2 + 1 = 2$.
- Với $t = \sqrt{2} - 1 \Rightarrow \sqrt{2x - 1} = \sqrt{2} - 1 \Leftrightarrow x = 2 - \sqrt{2} \Rightarrow y = x^2 + 1 = 7 - 4\sqrt{2}$.

*Kết luận:* Tập nghiệm của hệ là $S = \left\{(1; 2);\; (2 - \sqrt{2};\; 7 - 4\sqrt{2})\right\}$.
