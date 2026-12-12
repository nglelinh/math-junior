---
layout: thtt_article
title: "Giải một số dạng phương trình vô tỉ bằng phương pháp đặt ẩn phụ"
slug: "02-giai-mot-so-dang-phuong-trinh-vo-ti-bang-phuong-phap-dat-an-phu"
section: "Dành cho Trung học cơ sở"
author: "Lê Quốc Hán (GV khoa Toán ĐH Vinh)"
issue: 308
month: "02"
year: 2003
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/308/02-giai-mot-so-dang-phuong-trinh-vo-ti-bang-phuong-phap-dat-an-phu/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/308/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Nhiều khi để giải một số phương trình (PT) vô tỉ, nếu sử dụng biến đổi tương đương hoặc biến đổi hệ quả sẽ dẫn đến các PT bậc cao khá phức tạp. Để khắc phục tình trạng đó, có thể dùng phương pháp đặt ẩn phụ để chuyển về PT dạng quen thuộc giải được như sau:
- *Bước 1.* Đặt ẩn phụ, nêu điều kiện của ẩn phụ.
- *Bước 2.* Chuyển PT đã cho về PT chứa ẩn phụ. Giải PT chứa ẩn phụ. Đối chiếu với điều kiện ẩn phụ đã nêu để tìm nghiệm thích hợp của PT này.
- *Bước 3.* Tìm nghiệm PT ban đầu theo hệ thức khi đặt ẩn phụ.

Trong ba bước đó, bước 1 là bước quan trọng nhất, vì nó quyết định đến tính chính xác, ngắn gọn và độc đáo của lời giải. Bài này trình bày một số dạng PT vô tỉ, từ đó bạn đọc có thể tìm ra cách giải những PT vô tỉ khác.

### 1) Phương trình dạng
$$\sqrt{a + cx} + \sqrt{b - cx} + d\sqrt{(a + cx)(b - cx)} = n \qquad (1)$$
**trong đó $a, b, c, d, n$ là các hằng số, $c > 0, d \ne 0$.**

Điều kiện: $a + cx \ge 0$ và $b - cx \ge 0 \qquad (2)$.

Điều kiện này tương đương với $(a + cx)(b - cx) \ge 0$ và $a + b \ge 0$.

Để giải PT dạng này, ta đặt ẩn phụ:
$$t = \sqrt{a + cx} + \sqrt{b - cx}, \quad t \ge 0.$$
Sử dụng hằng đẳng thức $(x + y)^2 = x^2 + 2xy + y^2$, ta có:
$$2\sqrt{(a + cx)(b - cx)} = t^2 - a - b. \qquad (3)$$
PT đã cho trở thành PT dạng quen thuộc:
$$2t + d(t^2 - a - b) = 2n. \qquad (4)$$
Đến đây ta giải PT $(4)$ bậc 2 ẩn $t \ge 0$ rồi thay giá trị của $t$ vào $(3)$ để giải PT bậc 2 ẩn $x$. So sánh nghiệm $x$ tìm được với điều kiện ban đầu để rút ra kết luận.

Xét điều kiện đối với $t$. Từ $(3)$ có $t^2 \ge a + b$ và
$$t^2 - a - b = 2\sqrt{(a + cx)(b - cx)} \le (a + cx) + (b - cx) = a + b \implies t^2 \le 2(a + b).$$
Vậy điều kiện của ẩn phụ $t$ để PT $(3)$ ẩn $x$ có nghiệm là:
$$\sqrt{a + b} \le t \le \sqrt{2(a + b)}. \qquad (5)$$
Vì $a + b \ge 0$ nên $(5) \iff (2)$ là điều kiện để PT $(1)$ có nghiệm.

**Thí dụ 1.** *Xét phương trình*
$$\sqrt{x + 1} + \sqrt{3 - x} - \sqrt{(x + 1)(3 - x)} = n. \qquad (6)$$
*a) Giải PT với $n = 2$.*
*b) Tìm các giá trị của $n$ để PT có nghiệm.*

**Lời giải.** Điều kiện: $\begin{cases} x + 1 \ge 0 \\ 3 - x \ge 0 \end{cases} \iff -1 \le x \le 3$.

Đặt ẩn phụ $t = \sqrt{x + 1} + \sqrt{3 - x}$, $t \ge 0$. Khi đó $t^2 = 4 + 2\sqrt{(x + 1)(3 - x)}$ hay
$$2\sqrt{(x + 1)(3 - x)} = t^2 - 4. \qquad (7)$$

a) Với $n = 2$ và ẩn phụ $t$, PT $(6)$ trở thành:
$$2t - (t^2 - 4) = 4 \iff t^2 - 2t = 0 \iff t_1 = 0; \quad t_2 = 2.$$
Dễ thấy $t_1 = 0$ không thỏa mãn $(7)$. Thay $t_2 = 2$ vào $(7)$ được $\sqrt{(x + 1)(3 - x)} = 0 \implies x_1 = -1, x_2 = 3$ thỏa mãn điều kiện ban đầu.

b) Đặt ẩn phụ $t$ như trên, PT $(6)$ trở thành:
$$2t - (t^2 - 4) = 2n \iff t^2 - 2t + 2n - 4 = 0.$$
Nếu biệt thức $\Delta' = 5 - 2n \ge 0$ thì PT này có nghiệm $t_1 = 1 + \sqrt{5 - 2n}$, $t_2 = 1 - \sqrt{5 - 2n}$.

Điều kiện $(5)$ ở đây là $2 \le t \le 2\sqrt{2}$. Với $t_2$ không thỏa mãn. Với $t_1$ có:
$$2 \le 1 + \sqrt{5 - 2n} \le 2\sqrt{2} \iff 2\sqrt{2} - 2 \le n \le 2. \qquad (8)$$
Điều kiện $(8)$ bảo đảm $\Delta' > 0$ và PT $(7)$ có nghiệm $x$. Vậy PT $(6)$ có nghiệm $\iff 2\sqrt{2} - 2 \le n \le 2$.

### 2) Phương trình dạng
$$\sqrt{x + a^2 - b + 2a\sqrt{x - b}} + \sqrt{x + a^2 - b - 2a\sqrt{x - b}} = cx + m \qquad (9)$$
**trong đó $a, b, c, m$ là các hằng số, $a \ne 0$.**

Điều kiện: $x - b \ge 0 \iff x \ge b$. Thông thường ở đề bài chỉ cho hiệu số $a^2 - b = d$, ta phải thay $d$ bằng $a^2 - b$.

Để giải PT $(9)$ đặt ẩn phụ $t = \sqrt{x - b}$, $t \ge 0$ ta có $t^2 = x - b \iff x = t^2 + b$. Thay vào $x + a^2 - b \pm 2a\sqrt{x - b}$ được $t^2 + a^2 \pm 2at = (t \pm a)^2$. PT $(9)$ trở thành:
$$|t + a| + |t - a| = c(t^2 + b) + m. \qquad (10)$$
Xét 2 trường hợp (giả sử $a > 0$):
a) $t \ge a$ thì $(10)$ trở thành $2t = ct^2 + bc + m \iff ct^2 - 2t + bc + m = 0 \quad (11)$.
b) $0 \le t \le a$ thì $(10)$ trở thành $2a = ct^2 + bc + m \iff ct^2 - 2a + bc + m = 0 \quad (12)$.

Giải các PT $(11), (12)$ ta tìm được nghiệm $t$, lúc đó $x = t^2 + b$ thỏa mãn điều kiện đề bài.

**Ví dụ 2.** *Xét phương trình*
$$\sqrt{x + 6\sqrt{x - 9}} + \sqrt{x - 6\sqrt{x - 9}} = \frac{x + m}{6}. \qquad (13)$$
*a) Giải PT với $m = 23$.*
*b) Tìm các giá trị của $m$ để PT có nghiệm.*

**Lời giải.** Điều kiện $x - 9 \ge 0 \iff x \ge 9$. Đặt ẩn phụ $t = \sqrt{x - 9}$. Khi đó $x = t^2 + 9$. Phương trình đã cho trở thành:
$$6\left(\sqrt{(t + 3)^2} + \sqrt{(t - 3)^2}\right) = t^2 + 9 + m \iff 6(|t + 3| + |t - 3|) = t^2 + 9 + m$$
$$\iff \begin{cases} t^2 - 12t + 9 + m = 0 & \text{với } t \ge 3 \\ t^2 - 27 + m = 0 & \text{với } 0 \le t \le 3. \end{cases}$$

a) Với $m = 23$ có $\begin{cases} t^2 - 12t + 32 = 0 & \text{với } t \ge 3 \\ t^2 = 4 & \text{với } 0 \le t \le 3. \end{cases}$

Giải ra được $t_1 = 8, t_2 = 4, t_3 = 2 \implies$ PT có 3 nghiệm là $x_1 = 73, x_2 = 25, x_3 = 13$.

b) Với $t \ge 3$ thì $t^2 - 12t + 9 + m = 0 \iff (t - 6)^2 = 27 - m$. PT này có nghiệm khi $m \le 27$.
Với $0 \le t \le 3$ thì PT $t^2 = 27 - m$ có nghiệm khi $18 \le m \le 27$.

Vậy PT $(13)$ có nghiệm khi $m \le 27$.

## Bài tập

Mời các bạn sử dụng các phương pháp trên để giải các bài tập sau:

1) Giải các phương trình:
   a) $\sqrt{x + \sqrt{2x - 1}} + \sqrt{x - \sqrt{2x - 1}} = \sqrt{2}$
   b) $1 + \dfrac{2}{3}\sqrt{x - x^2} = \sqrt{x} + \sqrt{1 - x}$
   c) $\sqrt{2x + 3} + \sqrt{x + 1} = 3x + 2\sqrt{2x^2 + 5x + 3} - 16$
   d) $\sqrt{x - 2} = 5x^2 - 10x + 1$

2) Tìm các giá trị của $m$ để phương trình sau có nghiệm:
   a) $\sqrt{1 + x} + \sqrt{8 - x} + \sqrt{(1 + x)(8 - x)} = m$
   b) $\sqrt{x - 3 - 2\sqrt{x - 4}} + \sqrt{x - 4\sqrt{x - 4}} = m$
   c) $\sqrt{x + 4\sqrt{x - 4}} + x + \sqrt{x - 4} = m$.
