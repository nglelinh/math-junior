---
layout: thtt_article
title: "Sử dụng tính chất của số dư để giải một số bài toán về số chính phương"
slug: "su-dung-tinh-chat-cua-so-du-de-giai-mot-so-bai-toan-ve-so-chinh-phuong"
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Anh Tuấn (GV THCS Hoà Hiếu 2, Thái Hoà, Nghệ An) – Nguyễn Công Lợi (GV THCS Thị trấn Quỳ Hợp, Quỳ Hợp, Nghệ An)"
issue: 589
month: 7
year: 2026
magazine_pages: "1–9"
pages: "1–9"
lang: vi
permalink: /thtt/589/su-dung-tinh-chat-cua-so-du-de-giai-mot-so-bai-toan-ve-so-chinh-phuong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/589/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Các dạng toán liên quan đến số chính phương thường xuất hiện trong các bài kiểm tra giữa kì, cuối kì hay trong các đề thi chọn học sinh giỏi, đề thi vào lớp 10 THPT Chuyên ở mức độ vận dụng cao. Với mục đích giúp cho các em học sinh (đặc biệt là đối tượng học sinh lớp 6, 7) dễ dàng hơn khi tiếp cận với dạng toán này, chúng tôi xin trình bày một số thí dụ áp dụng tính chất của số dư để giải một số bài toán liên quan đến số chính phương.

Trước hết, chúng ta nhắc lại một số tính chất cơ bản sau đây:

1. Số chính phương chia cho $3$ chỉ dư $0$ hoặc $1$.
2. Số chính phương chia cho $4$ chỉ dư $0$ hoặc $1$.
3. Số chính phương khi chia cho $5$ chỉ dư $0$ hoặc $1$ hoặc $4$.
4. Số chính phương chia cho $8$ chỉ dư $0$ hoặc $1$ hoặc $4$.

Chúng ta cùng xét một số thí dụ sau:

**Thí dụ 1.** *Tìm các số nguyên tố $x, y$ thoả mãn:*
a) $x^2 - 5y^2 = 4$; $\quad$ b) $17x^2 + 89 = 2y^2$.

**Lời giải.** a) Ta có $x^2$ là số chính phương, mà số chính phương chia cho $3$ chỉ dư $0$ hoặc $1$ nên ta xét hai trường hợp sau:
- **TH1:** $x^2$ chia cho $3$ dư $0$ hay $x^2 \vdots 3$, mà $3$ là số nguyên tố nên $x \vdots 3 \Rightarrow x = 3$ (do $x$ là số nguyên tố). Thay $x = 3$ vào đẳng thức $x^2 - 5y^2 = 4$ ta thu được $y^2 = 1$ (loại, vì $y$ là số nguyên tố).
- **TH2:** $x^2$ chia cho $3$ dư $1 \Rightarrow x^2 = 3k + 1$, $k \in \mathbb{N}^*$. Thay $x^2 = 3k + 1$ vào đẳng thức $x^2 - 5y^2 = 4$ ta thu được $3k + 1 - 5y^2 = 4 \Rightarrow 5y^2 = 3k - 3 \vdots 3$, mà $(3, 5) = 1$ nên $y^2 \vdots 3 \Rightarrow y \vdots 3 \Rightarrow y = 3$ (do $y$ là số nguyên tố). Thay $y = 3$ vào đẳng thức $x^2 - 5y^2 = 4$ ta thu được $x^2 = 49$ hay $x = 7$.

Vậy $x = 7$ và $y = 3$.

b) *Cách 1.* Ta có $x^2$ là số chính phương, mà số chính phương chia cho $3$ chỉ dư $0$ hoặc $1$ nên ta xét hai trường hợp sau:
- **TH1:** $x^2$ chia cho $3$ dư $0$ hay $x^2 \vdots 3$, mà $3$ là số nguyên tố nên $x \vdots 3 \Rightarrow x = 3$ (do $x$ là số nguyên tố). Thay $x = 3$ vào đẳng thức $17x^2 + 89 = 2y^2$ ta thu được $y^2 = 121 \Rightarrow y = 11$.
- **TH2:** $x^2$ chia cho $3$ dư $1 \Rightarrow x^2 = 3k + 1$, $k \in \mathbb{N}^*$. Thay $x^2 = 3k + 1$ vào đẳng thức $17x^2 + 89 = 2y^2$ ta thu được: $17(3k + 1) + 89 = 2y^2 \Rightarrow 2y^2 = 51k + 106$ chia cho $3$ dư $1$ (mâu thuẫn, vì $y^2$ là số chính phương chia cho $3$ chỉ dư $0$ hoặc $1$ nên $2y^2$ chia cho $3$ dư $0$ hoặc $2$).

Vậy $x = 3$ và $y = 11$.

*Cách 2.* Ta có $y^2$ là số chính phương, mà số chính phương chia cho $3$ chỉ dư $0$ hoặc $1$ nên ta xét hai trường hợp sau:
- **TH1:** $y^2$ chia cho $3$ dư $0$ hay $y^2 \vdots 3$, mà $3$ là số nguyên tố nên $y \vdots 3 \Rightarrow y = 3$ (do $y$ là số nguyên tố). Thay $y = 3$ vào đẳng thức $17x^2 + 89 = 2y^2$ ta thu được $17x^2 = -71$ (loại).
- **TH2:** $y^2$ chia cho $3$ dư $1 \Rightarrow y^2 = 3k + 1$, $k \in \mathbb{N}^*$. Thay $y^2 = 3k + 1$ vào đẳng thức $17x^2 + 89 = 2y^2$ ta thu được: $17x^2 + 89 = 2(3k + 1) \Rightarrow 17x^2 = 6k - 87 \vdots 3$ mà $(17, 3) = 1$ nên $x^2 \vdots 3$, mà $3$ là số nguyên tố nên $x \vdots 3 \Rightarrow x = 3$ (do $x$ là số nguyên tố). Thay $x = 3$ vào đẳng thức $17x^2 + 89 = 2y^2$ ta thu được $y^2 = 121 \Rightarrow y = 11$.

Vậy $x = 3$ và $y = 11$.

*Nhận xét.* Ở câu b) nếu xét hai trường hợp của $y^2$ thì giải dễ dàng hơn. Còn nếu xét hai trường hợp của $x^2$ sẽ gặp khó khăn ở chỗ: "$2y^2 = 51k + 106$ chia cho $3$ dư $1$". Vì thực tế nhiều học sinh giải đến đây không nhận thấy kết quả "$2y^2$ chia cho $3$ dư $0$ hoặc $2$".

**Thí dụ 2.** *Tìm hai số nguyên tố $p, q$ sao cho:*
a) $8q + 1 = p^2$; $\quad$ b) $17q - 1 = 2p^2$; $\quad$ c) $q^2 - 2p^2 = 1$.

**Lời giải.** a) Ta có $p^2$ là số chính phương khi chia cho $3$ chỉ dư $0$ hoặc $1$ nên ta xét hai trường hợp sau:
- **TH1:** $p^2$ chia cho $3$ dư $0$ hay $p^2 \vdots 3$, mà $3$ là số nguyên tố nên $p \vdots 3 \Rightarrow p = 3$ (do $p$ là số nguyên tố). Thay $p = 3$ vào đẳng thức $8q + 1 = p^2$ ta thu được $q = 1$ (loại, vì $q$ là số nguyên tố).
- **TH2:** $p^2$ chia cho $3$ dư $1 \Rightarrow p^2 = 3k + 1$, $k \in \mathbb{N}^*$. Thay $p^2 = 3k + 1$ vào đẳng thức $8q + 1 = p^2$ ta thu được $8q = 3k \vdots 3$, mà $(3, 8) = 1$ nên $q \vdots 3 \Rightarrow q = 3$ (do $q$ là số nguyên tố). Thay $q = 3$ vào đẳng thức $8q + 1 = p^2$ ta thu được $p^2 = 25 \Rightarrow p = 5$.

Vậy $q = 3$ và $p = 5$.

b) Ta có $p^2$ là số chính phương khi chia cho $3$ chỉ dư $0$ hoặc $1$ nên ta xét hai trường hợp sau:
- **TH1:** $p^2$ chia cho $3$ dư $0$ hay $p^2 \vdots 3$, mà $3$ là số nguyên tố nên $p \vdots 3 \Rightarrow p = 3$ (do $p$ là số nguyên tố). Thay $p = 3$ vào đẳng thức $17q - 1 = 2p^2$ ta thu được $17q = 19$ (loại, vì $q$ là số nguyên tố).
- **TH2:** $p^2$ chia cho $3$ dư $1 \Rightarrow p^2 = 3k + 1$, $k \in \mathbb{N}^*$. Thay $p^2 = 3k + 1$ vào $17q - 1 = 2p^2$ ta thu được $17q = 6k + 3 \vdots 3$, mà $(3, 17) = 1$ nên $q \vdots 3 \Rightarrow q = 3$ (do $q$ là số nguyên tố). Thay $q = 3$ vào đẳng thức $17q - 1 = 2p^2$ ta thu được $p^2 = 25$ hay $p = 5$.

Vậy $q = 3$ và $p = 5$.

c) Ta có $p^2$ là số chính phương khi chia cho $3$ chỉ dư $0$ hoặc $1$ nên ta xét hai trường hợp sau:
- **TH1:** $p^2$ chia cho $3$ dư $0$ hay $p^2 \vdots 3$, mà $3$ là số nguyên tố nên $p \vdots 3 \Rightarrow p = 3$ (do $p$ là số nguyên tố). Thay $p = 3$ vào đẳng thức $q^2 - 2p^2 = 1$ ta thu được $q^2 = 19$ (loại).
- **TH2:** $p^2$ chia cho $3$ dư $1 \Rightarrow p^2 = 3k + 1$, $k \in \mathbb{N}^*$. Thay $p^2 = 3k + 1$ vào đẳng thức $q^2 - 2p^2 = 1$ ta thu được $q^2 = 6k + 3 \vdots 3$ mà $3$ là số nguyên tố nên $q \vdots 3 \Rightarrow q = 3$ (do $q$ là số nguyên tố). Thay $q = 3$ vào đẳng thức $q^2 - 2p^2 = 1$ ta thu được $p^2 = 4 \Rightarrow p = 2$.

Vậy $q = 3$ và $p = 2$.

**Thí dụ 3.** *Tìm $3$ số nguyên tố $p, q, r$ sao cho:*

$$p^q + q^p = r.$$

**Lời giải.** Vì $p^q + q^p > 2 \Rightarrow r > 2$, $r$ là số nguyên tố lẻ nên trong hai số $p^q, q^p$ có $1$ số lẻ và $1$ số chẵn. Giả sử $p^q$ là số chẵn $\Rightarrow p$ chẵn $\Rightarrow p = 2$ (vì $p$ là số nguyên tố) $\Rightarrow 2^q + q^2 = r$.
- Nếu $q = 3$ thì ta có $r = 2^3 + 3^2 = 17$ (thoả mãn).
- Nếu $q > 3 \Rightarrow q \not\vdots 3$ (do $q$ là số nguyên tố) thì $q^2$ chia cho $3$ dư $1$. Mặt khác $q$ là số lẻ nên $2^q = 2^{2k+1} = 2 \cdot (2^k)^2$ ($k \in \mathbb{N}^*$), vì $2^k \not\vdots 3 \Rightarrow (2^k)^2$ chia cho $3$ dư $1$ hay $2 \cdot (2^k)^2$ chia cho $3$ dư $2$. Từ đó suy ra $r = 2^q + q^2 \vdots 3$, mà $r > 3$ nên $r$ là hợp số (loại).

Vậy $(p, q, r) \in \{(2, 3, 17); (3, 2, 17)\}$.

**Thí dụ 4.** *(Trích đề kiểm tra học kì I Toán 6 năm 2022–2023, trường THPT chuyên Hà Nội – Amsterdam).* *Tìm ba số nguyên tố có tổng các bình phương của chúng bằng $5070$.*

**Lời giải.** Nếu $3$ số cần tìm đều là số lẻ thì tổng bình phương của chúng là $1$ số lẻ trong khi $5070$ là số chẵn (không thoả mãn). Vậy $3$ số phải có ít nhất $1$ số là số chẵn, hay ít nhất $1$ trong $3$ số bằng $2$. Gọi $2$ số còn lại lần lượt là $p$ và $q$, ta có:

$$2^2 + p^2 + q^2 = 5070 \Rightarrow p^2 + q^2 = 5066.$$

Một số chính phương chia $5$ chỉ có các số dư $0, 1, 4$ nên nếu $p$ và $q$ đều không chia hết cho $5$ thì $p^2 + q^2$ chia $5$ chỉ có các số dư $0, 2, 3$ trong khi $5066$ chia $5$ dư $1$ (không thoả mãn).

Vậy phải có $1$ số $p$ hoặc $q$ chia hết cho $5$. Giả sử $p \vdots 5 \Rightarrow p = 5$ (vì $p$ là số nguyên tố), khi đó ta có $5^2 + q^2 = 5066 \Rightarrow q^2 = 5041 = 71^2 \Rightarrow q = 71$.

Vậy ba số nguyên tố cần tìm là $2; 5; 71$.

**Thí dụ 5.** *Chứng minh rằng không tồn tại bốn số nguyên tố $a, b, c, d$ thoả mãn $a^2 = b^2 + c^2 + d^2$.*

**Lời giải.** Từ giả thiết $a^2 = b^2 + c^2 + d^2$ suy ra $a > 2$ nên $a$ là số lẻ, do đó tổng $b^2 + c^2 + d^2$ lẻ nên có hai trường hợp xảy ra:
- **TH1:** $b, c, d$ đều là số lẻ $\Rightarrow a^2 = b^2 + c^2 + d^2$ chia cho $4$ dư $3$ (loại, vì $a^2$ chia cho $4$ dư $1$).
- **TH2:** Trong ba số $b, c, d$ có hai số chẵn và có một số lẻ, giả sử $b = c = 2 \Rightarrow a^2 = 8 + d^2$.
  - Nếu $d = 3$ thì $a^2 = 8 + 3^2 = 17$ (loại).
  - Nếu $d > 3 \Rightarrow d^2$ chia cho $3$ dư $1$ hay $a^2 = 8 + d^2 \vdots 3 \Rightarrow a \vdots 3$ (vì $3$ là số nguyên tố) nên $a = 3$. Khi đó ta có $d^2 = a^2 - 8 = 3^2 - 8 = 1$ (loại).

Vậy không tồn tại bốn số nguyên tố $a, b, c, d$ thoả mãn $a^2 = b^2 + c^2 + d^2$.

**Thí dụ 6.** *Cho $p$ là số nguyên tố lớn hơn $3$. Chứng minh rằng $(p^2 - 1) \vdots 24$.*

**Lời giải.** Vì $p$ là số nguyên tố lớn hơn $3$ nên $p \not\vdots 3 \Rightarrow p^2$ chia cho $3$ dư $1 \Rightarrow (p^2 - 1) \vdots 3$ (1).

Vì $p$ là số nguyên tố lớn hơn $3$ nên $p$ là số lẻ, do đó $p^2$ chia cho $8$ dư $1 \Rightarrow (p^2 - 1) \vdots 8$ (2).

Từ (1), (2) và $(3, 8) = 1$ suy ra:

$$(p^2 - 1) \vdots (3 \cdot 8) = 24.$$

**Thí dụ 7.** *Cho $n$ là số nguyên dương sao cho $2n + 1$ và $3n + 1$ là các số chính phương. Chứng minh rằng $n$ chia hết cho $40$.*

**Lời giải.** Do $2n + 1$ và $3n + 1$ là các số chính phương nên tồn tại các số nguyên dương $x$ và $y$ thoả mãn $2n + 1 = x^2$ và $3n + 1 = y^2$.

Vì $2n + 1 = x^2$ là số chính phương lẻ, $x^2$ chia cho $8$ dư $1 \Rightarrow 2n \vdots 8 \Rightarrow n \vdots 4 \Rightarrow y^2 = 3n + 1$ là số chính phương lẻ chia cho $8$ dư $1 \Rightarrow 3n \vdots 8 \Rightarrow n \vdots 8$ (1).

Mặt khác $x^2 + y^2 = 5n + 2$ chia cho $5$ dư $2$ nên $x^2$ và $y^2$ chia cho $5$ đều dư $1$. Suy ra $2n + 1 = x^2$ chia cho $5$ dư $1 \Rightarrow 2n \vdots 5 \Rightarrow n \vdots 5$ (2).

Từ (1) và (2) suy ra $n \vdots 40$.

**Thí dụ 8.** *Tìm các số nguyên tố $p, q$ thoả mãn $p + q, p + q^2, p + q^3, p + q^4$ là các số nguyên tố.*

**Lời giải.** Dễ thấy nếu $p$ và $q$ cùng là số nguyên tố lẻ, khi đó $p + q$ là số chẵn lớn hơn $2$ (vô lí). Do đó một trong hai số nguyên tố $p$ và $q$ phải có một số là $2$. Ta xét hai trường hợp sau đây:
- **TH1:** Nếu $p = 2$, khi đó ta có $q^2 + 2$ là số nguyên tố và $q \ge 3$. Để ý là $q^2$ chia $3$ có số dư $0$ hoặc $1$, từ đó $q^2 + 2$ chia $3$ có số dư $2$ hoặc $0$. Do $q^2 + 2$ là số nguyên tố nên bắt buộc ta phải có $q^2 + 2$ chia $3$ có số dư $2$, từ đó ta được $q \vdots 3$ nên $q = 3$.
- **TH2:** Nếu $q = 2$, khi đó ta cần tìm số nguyên tố $p$ để $p + 2, p + 4, p + 8, p + 16$ là các số nguyên tố. Xét các khả năng $p = 3$, $p = 3k + 1$; $p = 3k + 2$ với $k \in \mathbb{N}^*$ ta được $p = 3$ thoả mãn.

Vậy $(p; q) = (2; 3)$ và $(p; q) = (3; 2)$ thoả mãn yêu cầu bài toán.

**Thí dụ 9.** *Tìm tất cả các số nguyên tố $p$ thoả mãn $A = 2p^4 - p^2 + 16$ là số chính phương.*

**Lời giải.** Vì $p^2, p^4$ là các số chính phương nên chia $3$ có số dư là $0$ hoặc $1$. Ta xét hai TH sau:
- **TH1:** $p^2$ và $p^4$ chia cho $3$ có cùng số dư là $0 \Rightarrow p = 3$ (vì $p$ là số nguyên tố). Khi đó ta có $A = 2 \cdot 3^4 - 3^2 + 16 = 169 = 13^2$ là số chính phương (thoả mãn).
- **TH2:** Với $p \ne 3$, khi đó ta có $p^2$ và $p^4$ chia $3$ cùng có số dư là $1$. Do vậy $A = 2p^4 - p^2 + 16$ chia $3$ có số dư là $2$, điều này mâu thuẫn với số chính phương khi chia cho $3$ thì có số dư là $0$ hoặc $1$.

Vậy $p = 3$ thoả mãn yêu cầu bài toán.

**Thí dụ 10.** *Tìm tất cả các cặp số nguyên tố $(p; q)$ thoả mãn $p^2 - q^2 - 1$ là một số chính phương.*

**Lời giải.** Giả sử $p^2 - q^2 - 1 = a^2$ với $a$ là một số tự nhiên. Khi đó ta có $p^2 - q^2 = a^2 + 1$ nên $p > q$. Ta xét các trường hợp sau:
- **TH1:** Với $q = 2$. Khi đó $p^2 - 4 = a^2 + 1$, suy ra $a^2 = p^2 - 5$, ta xét hai khả năng sau:
  - Nếu $p^2$ chia cho $3$ dư $0 \Rightarrow p = 3$ (vì $p$ là số nguyên tố). Khi đó ta có $a^2 = 3^2 - 5 = 2^2$ (thoả mãn).
  - Nếu $p^2$ chia cho $3$ dư $1$, khi đó $a^2 = (3k + 1) - 5 = (3k - 6) + 2$ với $k \in \mathbb{N}^*$ (loại, vì số chính phương chia cho $3$ chỉ dư $0$ hoặc $1$).
- **TH2:** Với $q = 3$. Khi đó $p^2 - 9 = a^2 + 1 \Rightarrow a^2 = p^2 - 10$, ta xét hai khả năng sau:
  - Nếu $p^2$ chia cho $4$ dư $0 \Rightarrow p = 2$ (vì $p$ là số nguyên tố). Khi đó ta có $a^2 = 2^2 - 5 = -1$ (loại; thực ra $p > q = 3$ nên trường hợp này không xảy ra).
  - Nếu $p^2$ chia cho $4$ dư $1$, khi đó $a^2 = (4k + 1) - 10 = (4k - 12) + 3$ với $k \in \mathbb{N}^*$ (loại, vì số chính phương chia cho $4$ chỉ dư $0$ hoặc $1$).
- **TH3:** Với $p > 3$ (và $q > 3$). Khi đó $p > q > 3$ nên $p^2$ và $q^2$ chia $3$ có cùng số dư là $1$. Suy ra $p^2 - q^2$ chia hết cho $3$, thế thì $a^2 + 1$ chia hết cho $3$, điều này dẫn đến $a^2$ chia $3$ có số dư là $2$, vô lí vì số chính phương chia cho $3$ chỉ nhận số dư là $0$ hoặc $1$.

Vậy các số nguyên tố thoả mãn bài toán là $(p; q) = (3; 2)$.

**Thí dụ 11.** *Tìm tất cả các số nguyên tố $p$ sao cho $A = 2^p + 7p^2$ cũng là số nguyên tố.*

**Lời giải.** Ta xét các trường hợp sau:
- **TH1:** Xét $p = 2$, khi đó ta được: $A = 2^p + 7p^2 = 2^2 + 7 \cdot 2^2 = 32$ là hợp số (loại).
- **TH2:** Xét $p = 3$, khi đó ta được: $A = 2^p + 7p^2 = 2^3 + 7 \cdot 3^2 = 71$ là số nguyên tố.
- **TH3:** Xét $p > 3$, khi đó $p$ không chia hết cho $3$ và $p$ là số lẻ. Ta có $2^p = 2^{2k+1} = 2 \cdot 2^{2k} = 2 \cdot (2^k)^2$, mà $2^k \not\vdots 3$ nên $(2^k)^2$ chia cho $3$ dư $1$ nên $2^p$ chia cho $3$ dư $2$. Mặt khác do $p$ không chia hết cho $3$ nên $p^2$ chia cho $3$ có số dư là $1$. Đến đây ta có $A = 2^p + 7p^2$ chia hết cho $3$ nên $A$ là hợp số. Do đó các số nguyên tố $p > 3$ không thoả mãn yêu cầu bài toán.

Vậy $p = 3$ là số nguyên tố cần tìm.

**Thí dụ 12.** *Tìm tất cả các số nguyên tố $p, q, r, s$ sao cho $p^s + s^q, q^s + s^r, r^s + s^p$ đều là các số nguyên tố.*

**Lời giải.** Dễ thấy $p^s + s^q, q^s + s^r, r^s + s^p$ là các số nguyên tố lẻ. Ta xét các trường hợp sau:
- **TH1:** Với $s$ là số nguyên tố lẻ, khi đó ta có: $p = q = r = 2$. Do $s$ là số lẻ nên dễ thấy $2^s$ chia cho $3$ dư $2$. Lại thấy $s^2$ chia cho $3$ có số dư là $0$ hoặc $1$. Thế thì $2^s + s^2$ chia cho $3$ có số dư là $2$ hoặc $0$, do đó để $2^s + s^2$ là số nguyên tố thì bắt buộc $s^2$ chia cho $3$ dư $0$, từ đó ta được $s = 3$. Kiểm tra lại ta thấy bộ số $(p; q; r; s) = (2; 2; 2; 3)$ thoả mãn.
- **TH2:** Với $s$ là số nguyên tố chẵn, khi đó $s = 2$. Suy ra $p, q, r$ là số nguyên tố lẻ. Do $q$ là số lẻ nên $2^q$ chia cho $3$ dư $2$. Lại thấy $p^2$ chia cho $3$ có số dư là $0$ hoặc $1$. Thế thì $p^2 + 2^q$ chia cho $3$ có số dư là $2$ hoặc $0$, do đó để $p^2 + 2^q$ là số nguyên tố thì bắt buộc $p^2$ chia cho $3$ có số dư là $0$, từ đó ta được $p = 3$. Lập luận tương tự tìm được $q = r = 3$. Kiểm tra lại ta thấy bộ số $(p; q; r; s) = (3; 3; 3; 2)$ thoả mãn.

Vậy các bộ số $(p; q; r; s) = (2; 2; 2; 3)$ và $(p; q; r; s) = (3; 3; 3; 2)$ thoả mãn bài toán.

**Thí dụ 13.** *Tìm tất cả các số nguyên $x, y$ không âm thoả mãn $A = 2^x + 5^y + 2$ là một số chính phương.*

**Lời giải.** Ta xét các trường hợp sau:
- **TH1:** Với $x = 0$, khi đó ta có $A = 5^y + 3$ là một số chính phương. Để ý rằng với $y \ge 1$ thì ta có $A = 5^y + 3$ chia cho $5$ có số dư là $3$, điều này mâu thuẫn với số chính phương khi chia cho $5$ chỉ có một trong các số dư là $0; 1; 4$. Do vậy $y = 0$ và lúc này $A = 4 = 2^2$ là số chính phương.
- **TH2:** Với $x = 1$, khi đó ta có $A = 5^y + 4$ là một số chính phương. Đặt $5^y + 4 = k^2$ với $k \in \mathbb{N}^*$. Ta có:

$$5^y = k^2 - 4 = k^2 - 2k + 2k - 4 = k(k - 2) + 2(k - 2) = (k - 2)(k + 2).$$

Do $5$ là số nguyên tố nên $k - 2; k + 2$ là các luỹ thừa của $5$. Đặt $k - 2 = 5^a$; $k + 2 = 5^b$ với $a, b \in \mathbb{N}$ và $a < b$; $a + b = y$. Từ đó ta được $5^b - 5^a = 4$ hay $5^a(5^{b-a} - 1) = 4$. Như vậy buộc phải có $5^a = 1$; $5^{b-a} - 1 = 4$ nên $a = 0; b = 1$. Do vậy $y = 1$ và lúc này $A = 9 = 3^2$ là số chính phương.
- **TH3:** Với $x \ge 2$, ta có:

$$A = 2^x + 5^y + 2 = 4 \cdot 2^{x-2} + (4 + 1)^y + 2$$

chia cho $4$ có số dư là $3$, điều này mâu thuẫn với số chính phương chia cho $4$ có số dư là $0$ hoặc $1$.

Vậy các số $(x; y) \in \{(0; 0); (1; 1)\}$ thoả mãn yêu cầu bài toán.

**Thí dụ 14.** *Giả sử tồn tại các số nguyên thoả mãn $x^2 - 4y$ và $x^2 + 4y$ đều là số chính phương. Chứng minh rằng $y$ chia hết cho $6$.*

**Lời giải.** Ta chia bài toán thành các bước như sau:
- **Chứng minh $y$ chia hết cho $2$.** Giả sử $y$ là một số nguyên lẻ, khi đó dễ thấy $4y$ chia cho $8$ có số dư là $4$. Ta có số chính phương $x^2$ khi chia cho $8$ có một trong các số dư $0; 1; 4$. Từ đó $x^2 + 4y$ chia cho $8$ có một trong các số dư là $0; 4; 5$. Mà $x^2 + 4y$ là số chính phương nên $x^2 + 4y$ chia cho $8$ không có số dư là $5$, điều này bắt buộc $x$ phải là một số chẵn.

Đặt $x = 2k$ với $k \in \mathbb{Z}$. Ta có $x^2 - 4y = 4(k^2 - y)$ và $x^2 + 4y = 4(k^2 + y)$ đều là các số chính phương, nên $k^2 - y$ và $k^2 + y$ cũng là các số chính phương. Ta có bảng xét số dư khi chia cho $4$ như sau:

| Biểu thức | TH 1 | TH 2 | TH 3 | TH 4 |
|---|---:|---:|---:|---:|
| $k^2$ | $0$ | $1$ | $0$ | $1$ |
| $y$ | $1$ | $1$ | $3$ | $3$ |
| $k^2 - y$ | $3$ | $0$ | $1$ | $2$ |
| $k^2 + y$ | $1$ | $2$ | $3$ | $0$ |

Từ bảng xét số dư trên cho thấy trong cả bốn trường hợp luôn có kết quả $k^2 - y$ hoặc $k^2 + y$ chia cho $4$ nhận số dư là $2$ hoặc $3$, điều này mâu thuẫn với giả thiết số chính phương khi chia cho $4$ có một trong các số dư $0$ và $1$. Do vậy, $y$ chia hết cho $2$.

- **Chứng minh $y$ chia hết cho $3$.** Giả sử $y$ không chia hết cho $3$, điều này có nghĩa là $y$ chia cho $3$ nhận một trong hai số dư $1$ và $2$. Ta có bảng xét số dư khi chia cho $3$ như sau:

| Biểu thức | TH 1 | TH 2 | TH 3 | TH 4 |
|---|---:|---:|---:|---:|
| $x^2$ | $0$ | $1$ | $0$ | $1$ |
| $y$ | $1$ | $1$ | $2$ | $2$ |
| $x^2 - 4y$ | $2$ | $0$ | $1$ | $2$ |
| $x^2 + 4y$ | $1$ | $2$ | $2$ | $0$ |

Từ bảng xét số dư trên cho thấy, trong cả bốn trường hợp luôn có kết quả $x^2 - 4y$ hoặc $x^2 + 4y$ chia cho $3$ nhận số dư là $2$, điều này mâu thuẫn với số chính phương khi chia cho $3$ chỉ có số dư $0$ và $1$. Do vậy, $y$ chia hết cho $3$.

Mà ta có $(2, 3) = 1$ nên $y$ chia hết cho $6$. Vậy bài toán được chứng minh hoàn tất.

**Thí dụ 15.** *Tìm các số nguyên dương $n$ sao cho số $S_n = 1 \cdot 2 \cdot 3 \cdots 7 + n(n+1)\cdots(n+7)$ có thể viết dưới dạng tổng các bình phương của hai số nguyên dương.*

**Lời giải.** Giả sử tồn tại số nguyên dương $n$ để $S_n = a^2 + b^2$ với $a$ và $b$ là các số nguyên dương. Dễ thấy $n(n+1)\cdots(n+7) \vdots 64$ và $1 \cdot 2 \cdot 3 \cdots 7 \vdots 4$ nên $S_n \vdots 4$.

Ta có $a^2, b^2$ khi chia cho $4$ nhận một trong các số dư $0, 1$. Để $S_n = a^2 + b^2$ buộc phải có $a$ và $b$ là các số chẵn. Đặt $a = 2a_1$; $b = 2b_1$ với $a_1, b_1$ là các số nguyên dương. Khi đó, tồn tại số nguyên dương $k$ để $n(n+1)\cdots(n+7) = 64k$.

Từ đó dẫn đến $a_1^2 + b_1^2 = 2 \cdot 3 \cdot 5 \cdot 6 \cdot 7 + 16k$ chia hết cho $4$. Do đó $a_1, b_1$ cũng là các số chẵn.

Đặt $a_1 = 2a_2$; $b_1 = 2b_2$ với $a_2, b_2$ là các số nguyên dương. Tiếp tục thay vào

$$a_1^2 + b_1^2 = 2 \cdot 3 \cdot 5 \cdot 6 \cdot 7 + 16k$$

ta lại có $a_2^2 + b_2^2 = 9 \cdot 5 \cdot 7 + 4k$ chia cho $4$ có số dư là $3$, điều này vô lí vì $a_2^2 + b_2^2$ chia cho $4$ nhận một trong các số dư $0; 1; 2$.

Vậy không tồn tại số tự nhiên $n$ thoả mãn yêu cầu bài toán.

**Thí dụ 16.** *Tồn tại hay không các số nguyên $x, y, z$ thoả mãn $z^2 = (x^2 - 1)(y^2 - 1) + 2026$?*

**Lời giải.** Do một số chính phương khi chia cho $8$ thì nhận một trong các số dư là $0; 1; 4$. Do đó $x^2; y^2$ khi chia cho $8$ thì nhận một trong các số dư là $0; 1; 4$, dẫn đến $x^2 - 1; y^2 - 1$ khi chia cho $8$ thì nhận một trong các số dư là $-1; 0; 3$.

Như vậy $(x^2 - 1)(y^2 - 1)$ khi chia cho $8$ thì nhận một trong các số dư là $1; 0; 5$.

Mặt khác dễ thấy $2026$ chia cho $8$ có số dư là $2$. Do vậy $(x^2 - 1)(y^2 - 1) + 2026$ chia cho $8$ sẽ nhận một trong các số dư $3; 2; 7$. Trong khi đó $z^2$ chia cho $8$ nhận một trong các số dư là $0; 1; 4$, do đó mâu thuẫn.

Vậy không tồn tại các số nguyên $x; y; z$ thoả mãn yêu cầu bài toán.

**Thí dụ 17.** *Tồn tại hay không các số nguyên thoả mãn dãy đẳng thức sau?*

$$x^2 + y^2 = (x + 1)^2 + u^2 = (x + 2)^2 + v^2 = (x + 3)^2 + t^2.$$

**Lời giải.** Giả sử tồn tại các số nguyên $(x_0; y_0; u_0; v_0; t_0)$ thoả mãn dãy đẳng thức trên. Điều này có nghĩa là:

$$x_0^2 + y_0^2 = (x_0 + 1)^2 + u_0^2 = (x_0 + 2)^2 + v_0^2 = (x_0 + 3)^2 + t_0^2.$$

Với mọi $a$ là số nguyên thì ta có $a^2$ chia cho $8$ có số dư thuộc $\{0; 1; 4\}$. Xét các trường hợp sau:
- Nếu $x_0 \vdots 4$ thì $x_0^2 + y_0^2$ chia cho $8$ có số dư thuộc $\{0; 1; 4\}$. Khi đó ta có:
  - $x_0 + 1$ chia $8$ có số dư là $1$ (hoặc $5$) nên $(x_0 + 1)^2 + u_0^2$ chia cho $8$ có số dư thuộc $\{1; 2; 5\}$.
  - $x_0 + 2$ chia $8$ có số dư là $2$ (hoặc $6$) nên $(x_0 + 2)^2 + v_0^2$ chia cho $8$ có số dư thuộc $\{0; 4; 5\}$.
  - $x_0 + 3$ chia $8$ có số dư là $3$ (hoặc $7$) nên $(x_0 + 3)^2 + t_0^2$ chia cho $8$ có số dư thuộc $\{1; 2; 5\}$.

Từ các tập hợp số dư trên cho thấy $x_0^2 + y_0^2$; $(x_0 + 1)^2 + u_0^2$; $(x_0 + 2)^2 + v_0^2$; $(x_0 + 3)^2 + t_0^2$ không thể có cùng số dư khi chia cho $8$. Vậy trường hợp này không tồn tại các số nguyên $(x_0; y_0; u_0; v_0; t_0)$ thoả mãn yêu cầu bài toán.

- Các trường hợp $x_0$ chia cho $4$ có số dư thuộc $\{1; 2; 3\}$ ta lập luận hoàn toàn tương tự và đều cho kết quả là không tồn tại các số nguyên $(x_0; y_0; u_0; v_0; t_0)$ thoả mãn yêu cầu bài toán.

Vậy không tồn tại các số nguyên $(x; y; u; v; t)$ thoả mãn bài toán.

**Thí dụ 18.** *Tìm tất cả các số tự nhiên $n$ để $2^n + 15$ là số chính phương.*

**Lời giải.** Do $2^n + 15$ là số chính phương nên tồn tại số nguyên dương $k$ để $2^n + 15 = k^2$.

Để ý rằng $2^n$ không chia hết cho $3$ nên suy ra $2^n + 15$ không chia hết cho $3$. Suy ra $k^2$ không chia hết cho $3$ hay $k^2$ chia cho $3$ có số dư là $1$. Như vậy, từ $2^n + 15 = k^2$ ta được $2^n$ chia cho $3$ có số dư là $1$ nên $n$ là số tự nhiên chẵn.
- Nếu $n = 0$, ta có $2^n + 15 = 16 = 4^2$ là số chính phương (thoả mãn).
- Nếu $n \ge 2$, khi đó ta có $2^n \vdots 4$ nên $2^n + 15$ chia cho $4$ có số dư là $3$. Từ đó suy ra $k^2$ chia cho $4$ có số dư là $3$, điều này mâu thuẫn với số chính phương chia cho $4$ có số dư là $0, 1$.

Vậy số tự nhiên thoả mãn yêu cầu bài toán là $n = 0$.

**Thí dụ 19.** *Chứng minh rằng với $m$ là một số nguyên thì ít nhất một trong các biểu thức $2m - 1; 5m - 1; 13m - 1$ không phải là số chính phương.*

**Lời giải.** Giả sử cả ba số $2m - 1; 5m - 1; 13m - 1$ đều là số chính phương. Khi đó, tồn tại các số nguyên dương $a, b, c$ thoả mãn $2m - 1 = a^2$; $5m - 1 = b^2$; $13m - 1 = c^2$. Suy ra:

$$a^2 + b^2 + c^2 = (2m - 1) + (5m - 1) + (13m - 1) = 20m - 3.$$

Dễ thấy $20m - 3 = 5(4m - 1) + 2$ chia $5$ có số dư là $2$. Do đó $a^2 + b^2 + c^2$ chia $5$ có số dư là $2$. Mà ta biết rằng $a^2, b^2, c^2$ khi chia cho $5$ nhận một trong các số dư $0; 1; 4$. Kết hợp với $a^2 + b^2 + c^2$ chia $5$ có số dư là $2$ nên bộ ba số $a^2, b^2, c^2$ khi chia cho $5$ có các số dư thuộc tập hợp $\{0; 1\}$. Tuy nhiên $5m - 1 = (5m - 5) + 4$ chia $5$ có số dư là $4$, do đó ta có mâu thuẫn.

Vậy ít nhất một trong các biểu thức $2m - 1; 5m - 1; 13m - 1$ không phải số chính phương.

**Thí dụ 20.** *(Trích đề thi chọn học sinh giỏi môn Toán 9, tỉnh Bắc Giang, năm học 2015–2016).* *Tìm tất cả các cặp số tự nhiên $(x; y)$ sao cho*

$$5^x + 12^x = y^2.$$

**Lời giải.** Dễ thấy $x = 1$ không thoả mãn yêu cầu bài toán, do đó ta xét $x \ge 2$ (với $x = 0$ ta có $2 = y^2$, loại).

Từ đẳng thức của bài toán ta có $y$ là số lẻ, do đó $y^2$ chia cho $8$ có số dư là $1$.

Mặt khác với $x \ge 2$ thì $12^x \vdots 8$, do đó buộc phải có $5^x$ chia cho $8$ có số dư là $1$. Như vậy $x$ phải là số chẵn. Đặt $x = 2k$ với $k \in \mathbb{N}^*$, thu được:

$$5^{2k} = y^2 - 12^k y + 12^k y - 12^{2k} = y(y - 12^k) + 12^k(y - 12^k) = (y - 12^k)(y + 12^k).$$

Do $5$ là số nguyên tố nên tồn tại $m \in \mathbb{N}, m < k$ sao cho $y - 12^k = 5^m$ và $y + 12^k = 5^{2k-m}$.

Suy ra: $2 \cdot 12^k = 5^m\left(5^{2k-2m} - 1\right)$.

Do $(2, 5) = (5, 12) = 1$ và $2 \cdot 12^k$ chia hết cho $5^m$ nên $m = 0$, khi đó ta được $y = 12^k + 1$. Thế thì $5^{2k} + 12^{2k} = (12^k + 1)^2$ hay $2 \cdot 12^k = 25^k - 1$.
- Với $k \ge 2$ thì $25^k - 1 > 24^k = 2^k \cdot 12^k > 2 \cdot 12^k$ (loại).
- Với $k = 1$, ta thấy $2 \cdot 12^k = 25^k - 1$ (thoả mãn). Từ đó ta tìm được $x = 2; y = 13$.

Vậy $(x; y) = (2; 13)$ thoả mãn yêu cầu bài toán.

**Thí dụ 21.** *Cho $m, n$ là các số nguyên dương thoả mãn $m, n$ nguyên tố cùng nhau và $m - n$ là một số nguyên lẻ. Chứng minh rằng $(m + 3n)(5m + 7n)$ không thể là một số chính phương.*

**Lời giải.** Nhận thấy $m + 3n = (m - n) + 4n$ và $5m + 7n = 5(m - n) + 12n$. Khi đó với giả thiết $m - n$ là số nguyên lẻ nên ta có $m + 3n$ và $5m + 7n$ là các số nguyên lẻ.

Gọi $d = (m + 3n, 5m + 7n)$, khi đó $d$ là một số nguyên dương lẻ. Suy ra:

$$\begin{cases} m + 3n \vdots d \\ 5m + 7n \vdots d \end{cases} \Rightarrow \begin{cases} 5(m + 3n) - (5m + 7n) \vdots d \\ 7(m + 3n) - 3(5m + 7n) \vdots d \end{cases} \Rightarrow \begin{cases} 8n \vdots d \\ -8m \vdots d \end{cases}.$$

Do $d$ là số lẻ nên ta có $(8, d) = (-8, d) = 1$, nên ta được $m \vdots d$ và $n \vdots d$.

Suy ra $d$ là một ước nguyên dương của $m$ và $n$. Mà ta có $(m, n) = 1$ nên $d = 1$. Từ đó ta có $(m + 3n, 5m + 7n) = 1$. Giả sử $(m + 3n)(5m + 7n)$ là một số chính phương và là số chính phương lẻ. Do $(m + 3n, 5m + 7n) = 1$ nên $m + 3n$ và $5m + 7n$ là các số chính phương lẻ.

Khi đó $m + 3n$ và $5m + 7n$ chia cho $8$ có số dư là $1$, ta có $(5m + 7n) - (m + 3n) \vdots 8$ hay $4(m + n) \vdots 8$ nên $m + n \vdots 2$, điều này mâu thuẫn với $m - n$ là số lẻ. Vậy điều giả sử là sai hay $(m + 3n)(5m + 7n)$ không thể là số chính phương.

**Thí dụ 22.** *(Trích đề thi học sinh giỏi môn Toán 9, tỉnh Nghệ An, năm học 2022–2023).* *Tìm tất cả các số nguyên tố $p, q, r$ thoả mãn:*

$$p^2 + 14q^2 + 2r^2 = 6pqr.$$

**Lời giải.** Dễ thấy $14q^2 + 2r^2$ và $6pqr$ là các số chẵn, do đó $p^2$ buộc phải là số chẵn. Vì $p$ là số nguyên tố nên $p = 2$.

Giả sử $q$ và $r$ không chia hết cho $3$, khi đó ta có $q^2$ và $r^2$ chia cho $3$ cùng có số dư là $1$. Nên $14q^2 + 2r^2$ chia cho $3$ có số dư là $1$. Mà với $p = 2$ thì $p^2 + 14q^2 + 2r^2$ chia cho $3$ có số dư là $2$, điều này mâu thuẫn với $6pqr \vdots 3$.

Như vậy trong hai số $q$ và $r$ phải có một số bằng $3$. Ta xét hai trường hợp sau:
- **TH1:** Với $q = 3$, khi đó ta có: $2^2 + 14 \cdot 3^2 + 2r^2 = 6 \cdot 2 \cdot 3r$ hay $r(18 - r) = 65$. Do $r$ là số nguyên tố và $r < 18$ nên $r \in \{2; 3; 5; 7; 11; 13; 17\}$. Thử trực tiếp ta được $r = 5$ và $r = 13$ thoả mãn.
- **TH2:** Với $r = 3$, khi đó ta có: $2^2 + 14q^2 + 2 \cdot 3^2 = 6 \cdot 2 \cdot 3q$ hay $q(18 - 7q) = 11$. Do $q$ là số nguyên tố và $7q < 18$ nên $q = 2$. Thử trực tiếp ta thấy $q = 2$ không thoả mãn.

Vậy $(p; q; r) = (2; 3; 5)$ hoặc $(p; q; r) = (2; 3; 13)$ thoả mãn yêu cầu bài toán.

**Thí dụ 23.** *(Trích đề thi học sinh giỏi môn Toán 9, tỉnh Quảng Trị, năm học 2022–2023).* *Cho các số nguyên $x, y$ thoả mãn $2x^2 - y^2 = 1$. Chứng minh $xy(x^2 - y^2)$ chia hết cho $40$.*

**Lời giải.**
- **Chứng minh $(x^2 - y^2) \vdots 8$.** Từ $2x^2 - y^2 = 1$ ta có $y$ là số nguyên lẻ, do đó $y^2$ chia cho $4$ có số dư là $1$. Cũng từ $2x^2 - y^2 = 1$ ta có $2x^2 = y^2 + 1$ chia cho $4$ có số dư là $2$ hay $x^2$ chia cho $4$ có số dư là $1$, điều này buộc $x$ là số nguyên lẻ. Do $x$ và $y$ là số lẻ nên $x^2 - 1 \vdots 8$ và $y^2 - 1 \vdots 8$. Mà $x^2 - y^2 = (x^2 - 1) - (y^2 - 1)$ nên $x^2 - y^2 \vdots 8$.
- **Chứng minh $xy(x^2 - y^2) \vdots 5$.** Xét các trường hợp sau:
  - Nếu $x \vdots 5$ thì ta có $xy(x^2 - y^2) \vdots 5$.
  - Nếu $x^2$ chia cho $5$ có số dư là $1$, khi đó $y^2 = 2x^2 - 1$ chia cho $5$ có số dư là $1$. Khi đó ta có $x^2 - y^2 \vdots 5$ nên $xy(x^2 - y^2) \vdots 5$.
  - Nếu $x^2$ chia cho $5$ có số dư là $4$, khi đó $y^2 = 2x^2 - 1$ chia cho $5$ có số dư là $2$, điều này mâu thuẫn với số chính phương chia cho $5$ thì có số dư là $0; 1; 4$. Vậy trường hợp này không xảy ra.

Vậy trong mọi trường hợp đều có $xy(x^2 - y^2) \vdots 5$.

Do $(8, 5) = 1$ nên suy ra $xy(x^2 - y^2) \vdots 40$ (đpcm).

**Thí dụ 24.** *Tìm tất cả các số nguyên tố $p$ và $q$ thoả mãn $p^3 - q^5 = (p + q)^2$.*

**Lời giải.** Giả sử $p$ và $q$ là các số nguyên tố thoả mãn $p^3 - q^5 = (p + q)^2$. Khi đó $p^3 - q^5 > 0$. Từ đó ta được $p^3 > q^5 \ge 2^5$ nên ta được $p > 3$. Vậy $p$ không chia hết cho $3$. Ta xét các TH sau:
- **TH1:** Nếu $q = 3$, khi đó ta có:

$$p^3 - 3^5 = (p + 3)^2 \Leftrightarrow p^3 - p^2 - 6p - 252 = 0 \Leftrightarrow (p - 7)(p^2 + 6p + 36) = 0.$$

Do $p^2 + 6p + 36 > 0$ ta được $p - 7 = 0$ hay $p = 7$.
- **TH2:** Nếu $q \ne 3$ khi đó $p = 3m \pm 1$; $q = 3n \pm 1$ với $m, n$ là các số nguyên dương. Khi đó ta có:
  - Với $p = 3m + 1$ và $q = 3n + 1$ thì $p^3 - q^5 \vdots 3$ và $(p + q)^2$ chia $3$ dư $1$, nên không thoả mãn yêu cầu bài toán.
  - Với $p = 3m + 1$ và $q = 3n - 1$ thì $p^3 - q^5$ chia $3$ dư $2$ và $(p + q)^2$ chia hết cho $3$, nên không thoả mãn yêu cầu bài toán.
  - Với $p = 3m - 1$ và $q = 3n + 1$ thì $p^3 - q^5$ chia $3$ dư $1$ và $(p + q)^2$ chia hết cho $3$, nên không thoả mãn yêu cầu bài toán.
  - Với $p = 3m - 1$ và $q = 3n - 1$ thì $p^3 - q^5 \vdots 3$ và $(p + q)^2$ chia $3$ dư $1$, nên không thoả mãn yêu cầu bài toán.

Vậy cặp số nguyên tố $(p; q)$ thoả mãn yêu cầu bài toán là $(7; 3)$.

## Một số bài tập tự luyện

**Bài 1.** Tìm các số nguyên tố $p$ thoả mãn $A = 2^p + 5 \cdot 3^p$ là một số chính phương.

**Bài 2.** Tìm tất cả các bộ sáu số nguyên tố $p_1; p_2; p_3; p_4; p_5; p_6$ thoả mãn đẳng thức:

$$p_1^2 + p_2^2 + p_3^2 + p_4^2 + p_5^2 = p_6^2.$$

**Bài 3.** Tìm tất cả các số nguyên tố $p_1; p_2; p_3; p_4; p_5; p_6; p_7$ sao có tổng bình phương của bảy số nguyên tố đó là bình phương của một số nguyên tố.

**Bài 4.** Cho ba số tự nhiên $x, y, z$ thoả mãn $x^2 + y^2 = z^2$. Chứng minh rằng $xy$ chia hết cho $12$.

**Bài 5.** Tìm tất cả các số nguyên tố $p$ sao cho $p^2 + 11$ có đúng $6$ ước phân biệt (kể cả $1$ và chính nó).

**Bài 6.** Tìm ba số nguyên tố liên tiếp nhau sao cho tổng bình phương của ba số đó cũng là một số nguyên tố.

**Bài 7.** Tìm các số tự nhiên $x; y$ thoả mãn đẳng thức $x^2 + 3^y = 3026$.

**Bài 8.** Tìm tất cả các số tự nhiên $(m; n)$ sao cho $2^m \cdot 3^n - 1$ là số chính phương.

**Bài 9.** Tìm tất cả các số nguyên dương $(m; n)$ thoả mãn $A = 6^m + 2^n + 2$ là số chính phương.

**Bài 10.** Tìm tất cả các số tự nhiên $n$ sao cho $7^n + 147$ là số chính phương.

**Bài 11.** Tìm các số nguyên dương $x$ để $3^x - 32$ là số chính phương.

**Bài 12.** Cho $p, q, r, s$ là các số nguyên tố lớn hơn $3$. Chứng minh rằng $(p^2 - q^2 + r^2 - s^2) \vdots 24$.

**Bài 13.** Tồn tại hay không các số nguyên tố $a, m, n$ thoả mãn điều kiện $a^2 = m^2 + n^2$.

**Bài 14.** Tồn tại hay không các số nguyên tố $a, b, m, n, p$ thoả mãn $a^2 + b^2 = m^2 + n^2 + p^2$.

**Bài 15.** Tìm các số nguyên tố $p, q, r$ thoả mãn $p + q + r$ không chia hết cho $3$, đồng thời các số $p + q + r$ và $pq + qr + rp + 3$ đều là các số chính phương.

**Bài 16.** Tồn tại hay không các số nguyên $a, b, c$ thoả mãn $ab^2c + 2, bc^2a + 2, ca^2b + 2$ là các số chính phương.

**Bài 17.** Tìm số nguyên tố bé nhất sao cho $p$ viết được thành $10$ tổng có dạng:

$$p = x_1^2 + y_1^2 = x_2^2 + 2y_2^2 = x_3^2 + 3y_3^2 = \dots = x_{10}^2 + 10y_{10}^2$$

trong đó $x_1; x_2; \dots; x_{10}$ và $y_1; y_2; \dots; y_{10}$ là các số nguyên dương.

**Bài 18.** Cho số nguyên dương $a_1$. Ta lập các số nguyên dương $a_2; a_3; a_4; \dots; a_{2015}$ thoả mãn điều kiện $a_{n+1} = a_n^3 + 2013$, với $n = 1; 2; 3; \dots; 2014$. Hỏi trong $2015$ số nguyên dương $a_1; a_2; a_3; \dots; a_{2015}$ có bao nhiêu số chính phương?
