---
layout: thtt_article
title: "Bài toán cây tre trăm đốt"
issue: 510
volume: 56
month: "12"
year: 2019
section: "Bạn đọc tìm tòi"
author: "Nguyễn Văn Ngọc"
pages: "17–19, 21"
permalink: /thtt/510/bai-toan-cay-tre-tram-dot/
lang: vi
---

<figure class="thtt-fig thtt-fig-banner">
  <img src="{{ '/public/thtt/510/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Mục Bạn đọc tìm tòi">
</figure>

*Nguyễn Văn Ngọc* (Giảng viên Trường Đại học Mỏ – Địa chất, Hà Nội)

Từ hình ảnh quen thuộc của câu chuyện cổ tích *Cây tre trăm đốt*, bài viết khai thác một chuỗi các bài toán tổ hợp, phương trình nghiệm nguyên và dãy số truy hồi xoay quanh phép chia một cây tre gồm $100$ đốt thành các đoạn nhỏ hơn.

### Bài toán 1

Một cây tre dài gồm $100$ đốt giống nhau. Cần chia cây tre đó thành $10$ đoạn bằng cách cưa tại các mắt nối giữa hai đốt liên tiếp (mỗi đoạn chứa ít nhất $1$ đốt). Hỏi có bao nhiêu cách chia?

**Lời giải.** Giữa $100$ đốt tre có đúng $99$ mắt nối có thể cưa. Để tách cây tre thành $10$ đoạn rời nhau, ta cần chọn $9$ mắt nối trong số $99$ mắt nối để thực hiện $9$ nhát cưa. Do đó số cách chia là:
$$C_{99}^9.$$

*Tổng quát:* Số cách chia một cây tre $n$ đốt thành $k$ đoạn ($1 \le k \le n$) bằng cách cưa tại các mắt nối là:
$$C_{n-1}^{k-1}.$$

### Bài toán 2

Tính tổng sau theo $n$ ($n \ge 2$):
$$T = C_2^2 + C_3^2 + C_4^2 + \dots + C_n^2.$$

**Lời giải.** Xét bài toán đếm số cách chia một cây tre gồm $n+1$ đốt thành $4$ đoạn (bằng $3$ nhát cưa chọn từ $n$ mắt nối). Theo Bài toán 1, tổng số cách chia là $C_n^3$ (hoặc với cây tre $n+2$ đốt, $n+1$ mắt nối, ta chọn $3$ mắt nối để chia thành $4$ đoạn thì có $C_{n+1}^3$ cách).

Ta đếm số cách chọn $3$ mắt nối từ $n+1$ mắt nối đánh số $1, 2, \dots, n+1$ theo vị trí của mắt nối lớn nhất (nhát cưa cuối cùng) ở vị trí $m$ ($3 \le m \le n+1$):
- Nếu nhát cưa thứ ba nằm ở mắt nối số $3$, cần chọn $2$ mắt nối trong $\{1, 2\}$: có $C_2^2$ cách.
- Nếu nhát cưa thứ ba nằm ở mắt nối số $4$, cần chọn $2$ mắt nối trong $\{1, 2, 3\}$: có $C_3^2$ cách.
- $\dots$
- Nếu nhát cưa thứ ba nằm ở mắt nối số $n+1$, cần chọn $2$ mắt nối trong $\{1, 2, \dots, n\}$: có $C_n^2$ cách.

Cộng tất cả các trường hợp rời nhau đó lại, ta thu được đẳng thức tổ hợp:
$$T = C_2^2 + C_3^2 + C_4^2 + \dots + C_n^2 = C_{n+1}^3.$$

### Bài toán 3

Tìm số nghiệm nguyên dương của phương trình:
$$x_1 + x_2 + \dots + x_{10} = 100.$$

**Lời giải.** Mỗi nghiệm nguyên dương $(x_1, x_2, \dots, x_{10})$ tương ứng một-một với một cách chia cây tre $100$ đốt thành $10$ đoạn liên tiếp theo thứ tự từ gốc đến ngọn, trong đó đoạn thứ $i$ có đúng $x_i$ đốt ($x_i \ge 1$). Theo Bài toán 1, số nghiệm nguyên dương của phương trình là:
$$C_{99}^9.$$

*Tổng quát:* Phương trình $x_1 + x_2 + \dots + x_k = n$ có đúng $C_{n-1}^{k-1}$ nghiệm nguyên dương.

### Bài toán 4 và Bài toán 4'

**Bài toán 4.** Tìm số nghiệm nguyên dương của phương trình $x_1 + x_2 + \dots + x_{10} = 100$ thỏa mãn điều kiện $x_1 > 3$.

**Lời giải.** Đặt $y_1 = x_1 - 3$. Vì $x_1 > 3$ và $x_1 \in \mathbb{Z}^+$ nên $y_1 \ge 1$ là số nguyên dương. Phương trình trở thành:
$$y_1 + x_2 + \dots + x_{10} = 97.$$
Áp dụng Bài toán 3 cho $n = 97, k = 10$, số nghiệm thỏa mãn là:
$$C_{96}^9.$$

**Bài toán 4'.** Tìm số nghiệm nguyên dương của phương trình $x_1 + x_2 + \dots + x_{10} = 100$ thỏa mãn $x_1 \le 3$.

**Lời giải.**
- *Cách 1 (Xét trực tiếp):* Vì $x_1 \in \{1, 2, 3\}$ nên ta xét $3$ trường hợp:
  - $x_1 = 1 \Rightarrow x_2 + \dots + x_{10} = 99$, có $C_{98}^8$ nghiệm.
  - $x_1 = 2 \Rightarrow x_2 + \dots + x_{10} = 98$, có $C_{97}^8$ nghiệm.
  - $x_1 = 3 \Rightarrow x_2 + \dots + x_{10} = 97$, có $C_{96}^8$ nghiệm.
  Tổng số nghiệm là $C_{98}^8 + C_{97}^8 + C_{96}^8$.
- *Cách 2 (Phần bù):* Lấy tổng số nghiệm nguyên dương trừ đi số nghiệm có $x_1 > 3$ (từ Bài toán 3 và Bài toán 4), ta được:
  $$C_{99}^9 - C_{96}^9.$$

So sánh hai cách giải, ta đồng thời chứng minh được đẳng thức:
$$C_{98}^8 + C_{97}^8 + C_{96}^8 = C_{99}^9 - C_{96}^9.$$

### Bài toán 5

Có bao nhiêu cách chia cây tre $100$ đốt thành một số đoạn tùy ý (từ $1$ đoạn đến $100$ đoạn) bằng cách cưa tại các mắt nối?

**Lời giải.**
- *Cách 1 (Quy tắc nhân):* Tại mỗi mắt nối trong $99$ mắt nối giữa các đốt tre, ta có đúng $2$ lựa chọn độc lập: cưa hoặc không cưa. Vậy tổng số cách chia là:
  $$2^{99}.$$
- *Cách 2 (Dãy truy hồi):* Gọi $u_n$ là số cách chia cây tre $n$ đốt thành các đoạn tùy ý. Dễ thấy $u_1 = 1$. Với cây tre $n$ đốt ($n \ge 2$), xét mắt nối cuối cùng (ngay trước đốt thứ $n$):
  - Nếu không cưa tại mắt nối này, đốt thứ $n$ gộp vào đoạn cuối cùng của cây tre $n-1$ đốt: có $u_{n-1}$ cách.
  - Nếu cưa tại mắt nối này, đốt thứ $n$ tạo thành một đoạn riêng $1$ đốt, phần còn lại là cây tre $n-1$ đốt: có $u_{n-1}$ cách.
  Suy ra $u_n = 2u_{n-1}$, từ đó $u_n = 2^{n-1}$. Với $n = 100$ ta có $u_{100} = 2^{99}$.
- *Nhận xét:* Vì số cách chia thành $k$ đoạn là $C_{n-1}^{k-1}$, từ kết quả trên ta cũng thu được hệ thức quen thuộc:
  $$C_{n-1}^0 + C_{n-1}^1 + \dots + C_{n-1}^{n-1} = 2^{n-1}.$$

### Bài toán 6

Bé Pi có $100$ viên kẹo giống nhau. Mỗi ngày bé ăn đúng $1$ viên hoặc $2$ viên cho đến khi hết kẹo. Hỏi bé Pi có bao nhiêu cách ăn hết số kẹo đó (hai cách được xem là khác nhau nếu số kẹo ăn ở ít nhất một ngày là khác nhau)?

**Lời giải.** Bài toán tương đương với việc đếm số cách chia cây tre $100$ đốt thành các đoạn sao cho mỗi đoạn chỉ gồm $1$ đốt hoặc $2$ đốt.

Gọi $a_n$ là số cách ăn hết $n$ viên kẹo theo quy tắc trên. Ta có:
- $a_1 = 1$ (ăn $1$ viên).
- $a_2 = 2$ (ăn $1+1$ hoặc ăn $2$ viên trong $1$ ngày).

Với $n \ge 3$, xét số kẹo bé Pi ăn trong ngày đầu tiên:
- Nếu ngày đầu ăn $1$ viên, còn $n-1$ viên, có $a_{n-1}$ cách ăn tiếp.
- Nếu ngày đầu ăn $2$ viên, còn $n-2$ viên, có $a_{n-2}$ cách ăn tiếp.

Do đó dãy $(a_n)$ thỏa mãn công thức truy hồi Fibonacci:
$$a_n = a_{n-1} + a_{n-2} \quad (n \ge 3), \quad a_1 = 1,\; a_2 = 2.$$
Số cách ăn hết $100$ viên kẹo chính là số hạng $a_{100} = F_{101}$ của dãy Fibonacci.

### Bài toán 7

Xét quy tắc sinh các dòng kí tự gồm hai chữ cái $A$ và $a$:
- Dòng thứ $1$ chỉ gồm một kí tự: $A$.
- Để tạo dòng thứ $k+1$ từ dòng thứ $k$, ta đồng thời thay mỗi kí tự $A$ bằng cặp $aA$ và thay mỗi kí tự $a$ bằng kí tự $A$.

Các dòng đầu tiên là:
- Dòng 1: $A$ ($1$ kí tự)
- Dòng 2: $aA$ ($2$ kí tự)
- Dòng 3: $AaA$ ($3$ kí tự)
- Dòng 4: $aAAaA$ ($5$ kí tự)
- Dòng 5: $AaAaAAaA$ ($8$ kí tự)

Hỏi dòng thứ $n$ có bao nhiêu kí tự?

**Lời giải.** Gọi $A_n$ và $a_n$ lần lượt là số kí tự $A$ và số kí tự $a$ ở dòng thứ $n$, còn $f_n = A_n + a_n$ là tổng số kí tự ở dòng thứ $n$. Theo quy tắc biến đổi $A \to aA$ và $a \to A$:
- Mỗi kí tự $A$ ở dòng $n$ sinh ra một $A$ và một $a$ ở dòng $n+1$.
- Mỗi kí tự $a$ ở dòng $n$ sinh ra đúng một $A$ ở dòng $n+1$.

Vì vậy:
$$A_{n+1} = A_n + a_n = f_n, \qquad a_{n+1} = A_n = f_{n-1} \quad (n \ge 2).$$
Cộng hai đẳng thức trên, ta được:
$$f_{n+1} = A_{n+1} + a_{n+1} = f_n + f_{n-1},$$
với các giá trị ban đầu $f_1 = 1,\; f_2 = 2$. Như vậy tổng số kí tự ở dòng thứ $n$ trùng khớp hoàn toàn với dãy số $(a_n)$ trong Bài toán 6 ($f_n = F_{n+1}$).
