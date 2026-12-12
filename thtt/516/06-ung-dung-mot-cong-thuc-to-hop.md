---
layout: thtt_article
title: "Ứng dụng một công thức tổ hợp"
slug: "06-ung-dung-mot-cong-thuc-to-hop"
section: "Bạn đọc tìm tòi"
author: "Dương Văn Duy (GV THPT Nguyên Hồng, TP. Bắc Giang)"
issue: 516
month: 6
year: 2020
magazine_pages: "19, 22"
pages: "19, 22"
lang: vi
permalink: /thtt/516/06-ung-dung-mot-cong-thuc-to-hop/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/516/photos/sec-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Ta đã biết công thức:
$$C_{n-1}^{k-1} + C_{n-1}^k = C_n^k \quad (k, n \in \mathbb{N};\; 1 \le k < n).$$

Trong công thức trên chỉ số dưới ở vế trái không đổi, suy nghĩ tương tự ta thử ngược lại cho chỉ số trên không đổi thì thấy:
$$C_1^1 + C_2^1 = C_3^2$$
$$C_1^1 + C_2^1 + C_3^1 = C_4^2$$
$$\dots$$
$$C_1^1 + C_2^1 + C_3^1 + \dots + C_n^1 = C_{n+1}^2$$

và
$$C_2^2 + C_3^2 = C_4^3$$
$$C_2^2 + C_3^2 + C_4^2 = C_5^3$$
$$\dots$$
$$C_2^2 + C_3^2 + C_4^2 + \dots + C_n^2 = C_{n+1}^3.$$

Không khó để chứng minh các kết quả trên. Từ đó ta có dự đoán:
$$C_n^n + C_{n+1}^n + C_{n+2}^n + \dots + C_{n+m}^n = C_{n+m+1}^{n+1} \quad (*)$$
$(n, m \in \mathbb{N};\; n \ge 1)$.

Có thể chứng minh $(*)$ bằng cách cộng liên tiếp:
$$C_n^n + C_{n+1}^n = C_{n+2}^{n+1}$$
$$C_{n+2}^n + C_{n+2}^{n+1} = C_{n+3}^{n+1}$$
$$C_{n+3}^n + C_{n+3}^{n+1} = C_{n+4}^{n+1}$$
$$\dots$$
$$C_{n+m}^n + C_{n+m}^{n+1} = C_{n+m+1}^{n+1}.$$

Vậy $(*)$ được chứng minh.

Ứng dụng $(*)$ giúp ta giải một số bài toán sau:

**Bài toán 1.** *Tìm số nghiệm nguyên không âm của phương trình:*
$$x_1 + x_2 + \dots + x_n = m \quad \text{với } m, n \in \mathbb{N};\; n \ge 2. \quad (1)$$

**Lời giải.**
- Với $n = 2$ ta có: $x_1 + x_2 = m$.
  Xét các trường hợp:
  - $x_1 = 0 \Rightarrow x_2 = m$
  - $x_1 = 1 \Rightarrow x_2 = m - 1$
  - $\dots$
  - $x_1 = m \Rightarrow x_2 = 0$.
  Số nghiệm là $C_{m+1}^1$.

- Với $n = 3$ ta có: $x_1 + x_2 + x_3 = m$.
  Xét các trường hợp:
  - $x_1 = 0 \Rightarrow x_2 + x_3 = m$, có $C_{m+1}^1$ nghiệm.
  - $x_1 = 1 \Rightarrow x_2 + x_3 = m - 1$, có $C_m^1$ nghiệm.
  - $\dots$
  - $x_1 = m \Rightarrow x_2 + x_3 = 0$, có $C_1^1$ nghiệm.
  Vậy số nghiệm là $C_1^1 + C_2^1 + \dots + C_m^1 + C_{m+1}^1 = C_{m+2}^2$.

Từ đó dự đoán: phương trình $(1)$ có số nghiệm là $C_{m+n-1}^{n-1}$ nghiệm $(2)$.

Thật vậy, ta chứng minh $(2)$ bằng quy nạp:
- Với $n = 2, 3$ ta thấy $(2)$ đúng.
- Giả sử $(2)$ đúng với $n;\; n \in \mathbb{N}, n \ge 2$, tức là: $x_1 + x_2 + \dots + x_n = m$ có $C_{m+n-1}^{n-1}$ nghiệm.
- Ta chứng minh phương trình $x_1 + x_2 + \dots + x_n + x_{n+1} = m$ có $C_{m+n}^n$ nghiệm.
  Thật vậy, xét các trường hợp:
  - $x_{n+1} = 0 \Rightarrow x_1 + x_2 + \dots + x_n = m$, có $C_{m+n-1}^{n-1}$ nghiệm.
  - $x_{n+1} = 1 \Rightarrow x_1 + x_2 + \dots + x_n = m - 1$, có $C_{m+n-2}^{n-1}$ nghiệm.
  - $\dots$
  - $x_{n+1} = m \Rightarrow x_1 + x_2 + \dots + x_n = 0$, có $C_{n-1}^{n-1}$ nghiệm.

Vậy số nghiệm là
$$C_{n-1}^{n-1} + \dots + C_{m+n-2}^{n-1} + C_{m+n-1}^{n-1} = C_{m+n}^n.$$

Vậy số nghiệm của $(1)$ là $C_{m+n-1}^{n-1}$.

Tương tự ta có bài toán:

**Bài toán 2.** *Tìm số nghiệm nguyên dương của phương trình $x_1 + x_2 + \dots + x_n = m$ với $m, n \in \mathbb{N}, 2 \le n \le m$.*

Bằng lập luận tương tự ta có số nghiệm là $C_{m-1}^{n-1}$.

**Bài toán 3. (Bài toán chia kẹo)** *Có bao nhiêu cách chia 12 cái kẹo giống nhau cho 4 em bé mà em bé nào cũng có kẹo?*

**Lời giải.** Số cách chia kẹo chính bằng số nghiệm nguyên dương của phương trình:
$$x_1 + x_2 + x_3 + x_4 = 12.$$

Ở đây $n = 4; m = 12$. Theo bài toán 2 thì số nghiệm là: $C_{11}^3 = 165$. Vậy có 165 cách chia 12 cái kẹo cho 4 em bé mà em bé nào cũng có kẹo.

*Chú ý rằng:* Ngoài cách trên có thể làm như sau: Xếp 12 cái kẹo thành hàng ngang, giữa chúng có 11 khoảng trống. Đặt một cách bất kỳ 3 vạch vào 3 trong số 11 khoảng trống đó, ta được một cách chia 12 cái kẹo đó cho 4 em bé. Vậy số cách chia là: $C_{11}^3 = 165$.

**Bài toán 4. (Bài toán chia kẹo tổng quát)** *Có $m$ cái kẹo đem chia cho $n$ em bé ($m, n \in \mathbb{N}, 2 \le n \le m$). Hỏi có bao nhiêu cách chia để em bé nào cũng nhận được kẹo?*

**Lời giải.** Số cách chia kẹo chính là số nghiệm nguyên dương của phương trình:
$$x_1 + x_2 + \dots + x_n = m.$$
Như thế đáp số sẽ là: $C_{m-1}^{n-1}$.
