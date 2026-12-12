---
layout: thtt_article
title: "Một dấu hiệu chia hết cho 7"
slug: "01-mot-dau-hieu-chia-het-cho-7"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Văn Hiếu"
issue: 457
month: "07"
year: 2015
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/457/01-mot-dau-hieu-chia-het-cho-7/
---

*Nguyễn Văn Hiếu (GV THCS Vinh Hưng, Phú Lộc, Thừa Thiên Huế)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/457/photos/banner-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở — THTT Số 457">
  <figcaption>Chuyên mục Dành cho Trung học cơ sở</figcaption>
</figure>

Môn toán ở chương trình giáo dục phổ thông hiện hành của nước ta chỉ đề cập đến dấu hiệu các số chia hết cho 2; 3; 5 và 9. Ngoài ra, trong quá trình tìm tòi, học hỏi, chúng ta còn được biết đến các dấu hiệu chia hết khác như dấu hiệu chia hết cho 4; 6; 8; 11; ... Trên một số diễn đàn toán học cũng có đăng một vài kết quả khi xét dấu hiệu chia hết cho 7. Với niềm đam mê toán học, tôi đã tìm tòi và xin trình bày một dấu hiệu chia hết cho 7 nhờ các bộ số được sắp theo thứ tự mà tôi sẽ đặt tên trong phần trình bày dưới đây.

### I. Nhận xét mở đầu

Xét các số có dạng $10^k$ với $k = 1, 2, 3, \dots$ và mỗi số này khi chia cho 7 có các kết quả sau:

$$\begin{aligned}
10 &= 7 \cdot 1 + 3 \\
10^2 &= 7 \cdot 14 + 2 \\
10^3 &= 7 \cdot 142 + 6 \\
10^4 &= 7 \cdot 1428 + 4 \\
10^5 &= 7 \cdot 14285 + 5 \\
10^6 &= 7 \cdot 142857 + 1 \\
10^7 &= 7 \cdot 1428571 + 3 \\
10^8 &= 7 \cdot 14285714 + 2 \\
10^9 &= 7 \cdot 142857142 + 6 \\
10^{10} &= 7 \cdot 1428571428 + 4 \\
10^{11} &= 7 \cdot 14285714285 + 5
\end{aligned}$$

Như vậy, với các số từ $10^1$ đến $10^6$ khi chia cho 7 thì số dư lần lượt theo thứ tự là: $3; 2; 6; 4; 5; 1$. Điều thú vị là các số tiếp theo từ $10^7$ đến $10^{12}$ khi chia cho 7 cũng lặp lại các số dư theo bộ số $(3; 2; 6; 4; 5; 1)$. Điều này dẫn đến các dự đoán phải chăng có sự lặp lại thú vị nào đó về số dư? Các bộ số này liên quan gì đến "dấu hiệu chia hết cho 7"?

### II. Nhận xét tổng quát

*Khi chia các số có dạng $10^k$ và $10^{k+6}$ (với $k = 1; 2; 3; 4; \dots$) cho 7 thì chúng có cùng số dư.*

**Chứng minh:**

Dễ thấy $10^k$ không chia hết cho 7 ($10^k = 2^k \cdot 5^k$). Giả sử chia $10^k$ cho 7 được thương số là $q$ và số dư là $r$:

$$10^k = 7q + r \quad (1) \qquad (q, r \in \mathbb{N}^* \text{ và } 0 < r < 7).$$

Ta cần chứng minh khi chia $10^{k+6}$ cho 7 cũng được số dư là $r$. Thật vậy, từ (1) kết hợp với nhận xét mở đầu ta có:

$$10^{k+6} = 10^k \cdot 10^6 = (7q + r)(7 \cdot 142857 + 1) = 7X + r \quad (X \in \mathbb{N}^*).$$

### III. Quy ước cách gọi tên

1) Các bộ số sắp thứ tự: $(1; 3; 2; -1; -3; -2)$, $(1; 3; 2; -1; -3; -2; 1)$, $(1; 3; 2; -1; -3; -2; 1; 3)$, $(1; 3; 2; -1; -3; -2; 1; 3; 2), \dots$ được gọi là các **"bộ số tuần hoàn"** tương ứng với các số $\overline{abcdef}$, $\overline{abcdefg}$, $\overline{abcdefgh}$, $\overline{abcdefghi}$, ...

2) Không mất tính tổng quát, xét số tự nhiên $\overline{abcdef}$, khi đó nếu tổng $1 \cdot f + 3 \cdot e + 2 \cdot d - 1 \cdot c - 3 \cdot b - 2 \cdot a$ chia hết cho 7 thì ta nói "các chữ số của số $\overline{abcdef}$ thỏa mãn bộ số tuần hoàn tương ứng".

### IV. Dấu hiệu chia hết cho 7

**1)** Trước hết ta tìm điều kiện cần và đủ để số có 6 chữ số dạng $\overline{abcdef}$ chia hết cho 7.

Đặt

$$\begin{aligned}
A = \overline{abcdef} &= a(7 \cdot 14285 + 5) + b(7 \cdot 1428 + 4) + c(7 \cdot 142 + 6) + d(7 \cdot 14 + 2) + e(7 \cdot 1 + 3) + f \\
&= 7(14285a + 1428b + 142c + 14d + e) + 5a + 4b + 6c + 2d + 3e + f \\
&= 7(14285a + 1428b + 142c + 14d + e) + 7(a + b + c) - 2a - 3b - c + 2d + 3e + f.
\end{aligned}$$

Như vậy $A$ chia hết cho 7 khi và chỉ khi tổng $R = -2a - 3b - c + 2d + 3e + f$ chia hết cho 7 (2).

Sắp xếp lại các hệ số $-2; -3; -1; 2; 3; 1$ có mặt trong tổng trên theo bộ $(1; 3; 2; -1; -3; -2)$ với thứ tự: hệ số $1$ ứng với chữ số hàng đơn vị $f$, hệ số $3$ ứng với chữ số hàng chục $e$, hệ số $2$ ứng với chữ số hàng trăm $d$, hệ số $-1$ ứng với chữ số hàng nghìn $c$, hệ số $-3$ ứng với chữ số hàng chục nghìn $b$, hệ số $-2$ ứng với chữ số hàng trăm nghìn $a$. Từ (2) suy ra *"Số tự nhiên có 6 chữ số $A = \overline{abcdef}$ chia hết cho 7 khi và chỉ khi $f + 3e + 2d - c - 3b - 2a$ chia hết cho 7"* (3).

Với quy ước cách gọi tên như trên, lúc này (3) diễn đạt như sau:

*"Số tự nhiên có 6 chữ số $\overline{abcdef}$ chia hết cho 7 khi và chỉ khi các chữ số của nó thỏa mãn bộ số tuần hoàn tương ứng $(1; 3; 2; -1; -3; -2)$."*

Chú ý rằng, trong chứng minh trên các chữ số $a, b, c, d, e, f$ có thể đồng thời bằng $0$ hoặc không đồng thời bằng $0$ thì khi đó (3) vẫn đúng.

**Thí dụ 1.** Không dùng phép chia, xét xem số $3780$ có chia hết cho 7 hay không?

Ta có: $1 \cdot 0 + 3 \cdot 8 + 2 \cdot 7 - 1 \cdot 3 = 24 + 14 - 3 = 35$ chia hết cho 7, suy ra $3780$ chia hết cho 7.

**Thí dụ 2.** Số $120476$ có tính chất: $1 \cdot 6 + 3 \cdot 7 + 2 \cdot 4 - 1 \cdot 0 - 3 \cdot 2 - 2 \cdot 1 = 27$ không chia hết cho 7 nên số $120476$ không chia hết cho 7.

**Thí dụ 3.** Tìm giá trị của chữ số $x$ để số $\overline{70x026}$ chia hết cho 7.

Xét tổng: $1 \cdot 6 + 3 \cdot 2 + 2 \cdot 0 - 1x - 3 \cdot 0 - 2 \cdot 7 = -2 - x$, số $\overline{70x026}$ chia hết cho 7 $\Leftrightarrow -2 - x$ chia hết cho 7 $\Leftrightarrow x = 5$.

**2)** Bây giờ ta xét điều kiện cần và đủ để các số có nhiều hơn 6 chữ số chia hết cho 7. Từ nhận xét mở đầu ta thấy có sự lặp lại về số dư khi chia các số có dạng $10^k$ cho 7, do đó không làm mất tính tổng quát ta xét số có 7 chữ số có dạng $\overline{abcdefg}$. Do $\overline{abcdefg} = a \cdot 10^6 + \overline{bcdefg}$, để ý cách phân tích $10^6$ như ở mục *Nhận xét mở đầu* và kết quả chứng minh trên cho số $\overline{bcdefg}$ ta có $\overline{abcdefg}$ chia hết cho 7 khi và chỉ khi số $1 \cdot g + 3f + 2e - 1d - 3c - 2b + 1 \cdot a$ chia hết cho 7. Ta thấy xuất hiện *bộ số tuần hoàn*: $(1; 3; 2; -1; -3; -2; 1)$.

Chứng minh tương tự như trên ta có *bộ số tuần hoàn* tổng quát sau: $(1; 3; 2; -1; -3; -2; 1; 3; 2; -1; -3; -2; \dots)$.

**3) Dấu hiệu chia hết cho 7:**

*Số tự nhiên $\overline{a_1a_2a_3a_4a_5\dots a_n}$ chia hết cho 7 khi và chỉ khi các chữ số của nó thỏa mãn "bộ số tuần hoàn" có $n$ số tương ứng: $(1; 3; 2; -1; -3; -2; 1; 3; 2; -1; -3; -2; 1; \dots)$.*

**Thí dụ 4.** Số $10197824$ có chia hết cho 7 hay không? Ta có:

$$1 \cdot 4 + 3 \cdot 2 + 2 \cdot 8 - 1 \cdot 7 - 3 \cdot 9 - 2 \cdot 1 + 1 \cdot 0 + 3 \cdot 1 = 4 + 6 + 16 - 7 - 27 - 2 + 0 + 3 = -7.$$

Vậy số $10197824$ chia hết cho 7.

### V. Áp dụng

Với dấu hiệu nhận biết một số chia hết cho 7 nói trên, ta có thể kiểm chứng được các kết quả sau:

1) Các số có 6 chữ số, 12 chữ số, 18 chữ số, ... giống nhau thì chia hết cho 7. Như $111111$; $222222222222$; $999999999999999999$; ...

2) Các số dạng $\overline{abcabc}$; $\overline{abcabcabcabc}$; $\overline{abcabcabcabcabcabc}$; ... đều chia hết cho 7.
