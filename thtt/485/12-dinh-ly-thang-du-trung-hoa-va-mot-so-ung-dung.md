---
layout: thtt_article
title: "Định lý thặng dư Trung Hoa và một số ứng dụng"
slug: 12-dinh-ly-thang-du-trung-hoa-va-mot-so-ung-dung
section: "Phương pháp giải toán"
author: "Nguyễn Duy Liên (GV THPT chuyên Vĩnh Phúc)"
issue: 485
month: "11"
year: 2017
magazine_pages: "36–42"
pages: [38, 39, 40, 41, 42, 43, 44]
lang: vi
permalink: /thtt/485/12-dinh-ly-thang-du-trung-hoa-va-mot-so-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/485/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

## I. MỞ ĐẦU

Định lý thặng dư Trung Hoa là tên người phương Tây đặt thêm, người Trung Quốc gọi nó là bài toán *"Hàn Tín điểm binh"*. Hàn Tín là một danh tướng thời Hán Sở, từng được phong tước vương thời Hán Cao Tổ Lưu Bang đang dựng nghiệp. Sử ký Tư Mã Thiên viết rằng Hàn Tín là tướng trói gà không nổi, nhưng rất có tài về quân sự. Tục kể rằng khi Hàn Tín điểm quân số ông cho quân lính xếp hàng 3, hàng 5, hàng 7 rồi báo cáo số dư mỗi hàng, từ đó ông tính chính xác quân số đến từng người. Cách điểm quân số đã được ông thể hiện qua bài thơ sau:

> *Tam nhân đồng hành thất thập hy.*
> *Ngũ thụ mai hoa trấp nhất chi*
> *Thất tử đoàn viên chính bán nguyệt*
> *Trừ bách linh ngũ tiện đắc chi.*

Dịch *(Trình Đại Vỹ đời nhà Minh)*:

> *Ba người cùng đi ít bảy chục*
> *Năm cỗ mai hoa hăm mốt cành*
> *Bảy gã sum vầy vừa nửa tháng*
> *Trừ trăm linh năm biết số thành*

Bản chất của bài toán Hàn Tín điểm binh đấy là việc giải HPT đồng dư bậc nhất

$$\begin{cases} x \equiv a_1 \pmod{m_1} \\ x \equiv a_2 \pmod{m_2} \\ \dots \\ x \equiv a_k \pmod{m_k} \end{cases},$$

trong đó $m_1, m_2, \dots, m_k$ là các số nguyên dương đôi một nguyên tố cùng nhau; với bài toán của Hàn Tín thì $k = 3; m_1 = 3; m_2 = 5; m_3 = 7$.

### Định lý Thặng dư Trung Hoa
*Cho $k$ số nguyên dương đôi một nguyên tố cùng nhau $m_1, m_2, \dots, m_k$ và $a_1, a_2, \dots, a_k$ là $k$ số nguyên tùy ý, khi đó HPT đồng dư tuyến tính*

$$\begin{cases} x \equiv a_1 \pmod{m_1} \\ x \equiv a_2 \pmod{m_2} \\ \dots \\ x \equiv a_k \pmod{m_k} \end{cases}$$

*có nghiệm duy nhất modulo $m_1 m_2 \dots m_k$.*

**Chứng minh định lý.**
1. *Chứng minh sự duy nhất:* Giả sử hệ có hai nghiệm $x, y$, suy ra $x \equiv y \pmod{m_i}, \forall i = \overline{1, k}$. Vì $m_1, m_2, \dots, m_k$ đôi một nguyên tố cùng nhau nên $x \equiv y \pmod{m_1 m_2 \dots m_k}$ tức là $x$ và $y$ cùng thuộc một lớp thặng dư modulo $m_1 m_2 \dots m_k$.
2. *Chứng minh sự tồn tại:* Ta sẽ viết các nghiệm như là một tổ hợp tuyến tính của các số $a_1, a_2, \dots, a_k$. Chẳng hạn $x = A_1 a_1 + A_2 a_2 + \dots + A_k a_k$ với các $A_i$ phải tìm thỏa mãn $A_j \equiv 0 \pmod{m_i} \; \forall j \neq i$ và $A_i \equiv 1 \pmod{m_i}$.

Đặt $N_1 = m_2 m_3 \dots m_k$; $N_2 = m_1 m_3 \dots m_k$; …; $N_i = m_1 m_2 \dots m_{i-1} m_{i+1} \dots m_k$; … Khi đó vì $(m_i, m_1) = (m_i, m_2) = \dots = (m_i, m_{i-1}) = (m_i, m_{i+1}) = \dots = (m_i, m_k) = 1$ nên $(N_i, m_i) = 1$ và $m_j \mid N_i, \forall j \neq i$. Vì $(N_i, m_i) = 1$ nên tồn tại $N_i^{-1}$ sao cho $N_i N_i^{-1} \equiv 1 \pmod{m_i}$.

Đến đây ta đặt $A_i = N_i N_i^{-1}$ thì $A_i \equiv 1 \pmod{m_i}$; $A_i \equiv 0 \pmod{m_j}, \forall j \neq i$ (vì $N_i \equiv 0 \pmod{m_j} \Rightarrow A_i \equiv 0 \pmod{m_j}$). Khi đó

$$x = A_1 a_1 + A_2 a_2 + \dots + A_k a_k = N_1 N_1^{-1} a_1 + N_2 N_2^{-1} a_2 + \dots + N_k N_k^{-1} a_k$$

sẽ thỏa $x \equiv N_i N_i^{-1} a_i \equiv a_i \pmod{m_i}$ (vì tất cả các thừa số còn lại đều chia hết cho $m_i$).

*Nhận xét.* Định lý thặng dư Trung Hoa khẳng định về sự tồn tại duy nhất của một lớp thặng dư các số nguyên thỏa mãn HPT đồng dư tuyến tính. Do đó có thể sử dụng định lý để giải quyết những bài toán về sự tồn tại và đếm các số nguyên thỏa mãn một hệ các điều kiện về quan hệ đồng dư, quan hệ chia hết…, hay đếm số nghiệm của PT đồng dư, chứng minh cho bài toán số học chia hết.

## II. ÁP DỤNG CƠ BẢN GIẢI HỆ PHƯƠNG TRÌNH ĐỒNG DƯ TUYẾN TÍNH

**Cách giải:**
- *Bước 1.* Đặt $m = m_1 m_2 \dots m_n = N_i m_i$ với $i = 1, 2, \dots, n$.
- *Bước 2.* Tìm các nghiệm $N_i^{-1}$ của PT $N_i x \equiv 1 \pmod{m_i}$.
- *Bước 3.* Tìm được một nghiệm của hệ là: $x_0 = \displaystyle\sum_{i=1}^n N_i N_i^{-1} a_i$.
- *Bước 4.* Kết luận nghiệm: $x \equiv x_0 \pmod m$.

### Thí dụ 1
Đầu tiên ta đến với bài thơ đố dân gian Việt Nam (*Trung Thu*):

> *Trung thu gió mát trăng trong.*
> *Phố phường đông đúc, đèn lồng sao sa*
> *Rủ nhau đi đếm đèn hoa*
> *Quẩn quanh, quanh quẩn biết là ai hay*
> *Kết năm chẵn số đèn này*
> *Bảy đèn kết lại còn hai ngọn thừa*
> *Chín đèn thì bốn ngọn dư.*
> *Đèn hoa bao ngọn mà ngẩn ngơ lòng.*
> *(Cho biết số đèn trong khoảng $600$ đến $700$).*

**Lời giải.** Gọi số đèn là $x \; (x \in \mathbb{Z}, 600 \le x \le 700)$, từ bài thơ ta có HPT đồng dư:
$$\begin{cases} x \equiv 0 \pmod 5 \\ x \equiv 2 \pmod 7 \\ x \equiv 4 \pmod 9 \end{cases}.$$

$N_1 = 7 \cdot 9 = 63 \equiv 3 \pmod 5 \Rightarrow N_1^{-1} = 2$;
$N_2 = 5 \cdot 9 = 45 \equiv 3 \pmod 7 \Rightarrow N_2^{-1} = 5$;
$N_3 = 5 \cdot 7 = 35 \equiv 8 \pmod 9 \Rightarrow N_3^{-1} = 8$.

Từ đó ta có $x = 2 \cdot 63 \cdot 0 + 5 \cdot 45 \cdot 2 + 8 \cdot 35 \cdot 4 = 1570 \equiv 310 \pmod{315} \Rightarrow x = 310 + 315k, k \in \mathbb{Z}$. Do $x \in \mathbb{Z}, 600 \le x \le 700$ từ đó suy ra $k = 1$ và $x = 625$. Vậy số đèn là $625$.

*(Hoặc giải theo các Cụ thời xưa: chú ý số dư khi chia cho $7$ và cho $9$ đều ít hơn số chia $5$ đơn vị, suy ra $x + 5$ chia hết cho cả $5, 7, 9$. Bội chung nhỏ nhất của $5, 7, 9$ nằm trong khoảng $600$ đến $700$ là $315 \times 2 = 630$. Vậy số đèn là $630 - 5 = 625$.)*

### Thí dụ 2
*Giải PT đồng dư $x^2 \equiv 1 \pmod{144}$.*

**Lời giải.** Vì $144 = 16 \cdot 9$ và $(16, 9) = 1$ nên theo định lý thặng dư Trung Hoa, nghiệm của bài toán chính là nghiệm của HPT $\begin{cases} x^2 \equiv 1 \pmod{16} \\ x^2 \equiv 1 \pmod 9 \end{cases}$.

PT $x^2 \equiv 1 \pmod{16}$ có $4$ nghiệm: $x \equiv \pm 1, \pm 7 \pmod{16}$. PT $x^2 \equiv 1 \pmod 9$ có $2$ nghiệm: $x \equiv \pm 1 \pmod 9$. Do đó ta có tất cả $8$ hệ:
- (1) $x \equiv 1 \pmod{16}, x \equiv 1 \pmod 9$;
- (2) $x \equiv 1 \pmod{16}, x \equiv -1 \pmod 9$;
- (3) $x \equiv -1 \pmod{16}, x \equiv 1 \pmod 9$;
- (4) $x \equiv -1 \pmod{16}, x \equiv -1 \pmod 9$;
- (5) $x \equiv 7 \pmod{16}, x \equiv 1 \pmod 9$;
- (6) $x \equiv 7 \pmod{16}, x \equiv -1 \pmod 9$;
- (7) $x \equiv -7 \pmod{16}, x \equiv 1 \pmod 9$;
- (8) $x \equiv -7 \pmod{16}, x \equiv -1 \pmod 9$.

Cả $8$ hệ đều ứng với $k = 2$ và $N_1 = 9 \equiv 9 \pmod{16} \Rightarrow N_1^{-1} = 9 \Rightarrow N_1 N_1^{-1} = 81$; $N_2 = 16 \equiv 7 \pmod 9 \Rightarrow N_2^{-1} = 4 \Rightarrow N_2 N_2^{-1} = 64$.

Vậy PT ban đầu có tất cả $8$ nghiệm sau:
- (1): $x = 1 \cdot 81 + 1 \cdot 64 = 145 \equiv 1 \pmod{144}$;
- (2): $x = 1 \cdot 81 + (-1) \cdot 64 = 17 \equiv 17 \pmod{144}$;
- (3): $x = (-1) \cdot 81 + 1 \cdot 64 = -17 \equiv 127 \pmod{144}$;
- (4): $x = (-1) \cdot 81 + (-1) \cdot 64 = -145 \equiv 143 \pmod{144}$;
- (5): $x = 7 \cdot 81 + 1 \cdot 64 = 631 \equiv 55 \pmod{144}$;
- (6): $x = 7 \cdot 81 + (-1) \cdot 64 = 503 \equiv 71 \pmod{144}$;
- (7): $x = (-7) \cdot 81 + 1 \cdot 64 = -503 \equiv 73 \pmod{144}$;
- (8): $x = (-7) \cdot 81 + (-1) \cdot 64 = -631 \equiv 89 \pmod{144}$.

### Thí dụ 3
*Cho $m$ là một số nguyên dương. Tìm số nghiệm của PT: $x^2 \equiv x \pmod m$.*

**Lời giải.** Giả sử $m = p_1^{\alpha_1} p_2^{\alpha_2} \dots p_k^{\alpha_k}$ ($p_i \in \mathbb{P}, \alpha_i \in \mathbb{N}^*$). Ta có
$$x^2 \equiv x \pmod m \Leftrightarrow x^2 \equiv x \pmod{p_i^{\alpha_i}} \; (\forall i = 1, 2, \dots, k) \Leftrightarrow x(x - 1) \equiv 0 \pmod{p_i^{\alpha_i}} \; (\forall i = 1, 2, \dots, k).$$

Vì $(x, x - 1) = 1$ nên PT $x(x - 1) \equiv 0 \pmod{p_i^{\alpha_i}}$ có hai nghiệm là $x \equiv 0 \pmod{p_i^{\alpha_i}}$ và $x \equiv 1 \pmod{p_i^{\alpha_i}}$. Theo định lí thặng dư Trung Hoa, với mỗi bộ $a_1, a_2, \dots, a_k$, HPT $x \equiv a_i \pmod{p_i^{\alpha_i}}, i = 1, 2, \dots, k$ luôn có nghiệm duy nhất modulo $m$. Do mỗi PT $x(x - 1) \equiv 0 \pmod{p_i^{\alpha_i}}$ đều có hai nghiệm modulo $p_i^{\alpha_i}$ nên PT đã cho có $2^k$ nghiệm.

### Thí dụ 4 (VMO 2008)
*Cho $m = 2007^{2008}$. Hỏi có bao nhiêu số nguyên dương $n \le m$ thỏa mãn điều kiện: $n(2n + 1)(5n + 2) \mathrel{\vdots} m$?*

**Lời giải.** Ta có $m = 9^{2008} \cdot 223^{2008} = 3^{4016} \cdot 223^{2008} = n_1 \cdot n_2$.

Do $(10, m) = 1$ suy ra $n(2n + 1)(5n + 2) \mathrel{\vdots} m \Leftrightarrow m \mid 10 \cdot 5 \cdot 2n(2n + 1)(5n + 2) = 10n(10n + 5)(10n + 4) \Leftrightarrow m \mid x(x + 5)(x + 4)$, trong đó $x = 10n$. Ta có:
$$m \mid x(x + 5)(x + 4) \Leftrightarrow \begin{cases} x \equiv 0 \pmod{10} \\ x(x + 5)(x + 4) \equiv 0 \pmod{n_1} \\ x(x + 5)(x + 4) \equiv 0 \pmod{n_2} \end{cases}.$$

Vì $3$ không là ước chung của $x, x + 4, x + 5$ nên $x(x + 5)(x + 4) \equiv 0 \pmod{n_1}$ khi và chỉ khi $x \equiv r_1 \pmod{n_1}$ ở đó $r_1 \in \{0, -4, -5\}$. Tương tự $x(x + 5)(x + 4) \equiv 0 \pmod{n_2}$ khi và chỉ khi $x \equiv r_2 \pmod{n_2}$ ở đó $r_2 \in \{0, -4, -5\}$.

Do đó $m \mid n(2n + 1)(5n + 2) \Leftrightarrow x \equiv 0 \pmod{10}; x \equiv r_1 \pmod{n_1}; x \equiv r_2 \pmod{n_2}$ (1).

Ta tìm số các số nguyên dương $x \le 10 n_1 n_2$ thoả mãn (1). Với mỗi cách chọn $r_1 \in \{0, -4, -5\}$ và $r_2 \in \{0, -4, -5\}$, theo định lí thặng dư Trung Hoa ta có duy nhất một số $x \le 10 n_1 n_2$ thoả mãn (1). Vậy có $9$ số thoả mãn điều kiện bài ra.

**Bài toán tổng quát.** *Cho $m = p_1^{\alpha_1} p_2^{\alpha_2} \dots p_k^{\alpha_k}$ ($p_i \in \mathbb{P}, \alpha_i \in \mathbb{N}^*$) và $f(x)$ là một đa thức với hệ số nguyên. Khi đó PT đồng dư $f(x) \equiv 0 \pmod m$ có nghiệm khi và chỉ khi tất cả các PT đồng dư $f(x) \equiv 0 \pmod{p_i^{\alpha_i}}, i = \overline{1, k}$ có nghiệm. Nếu gọi số nghiệm của PT $f(x) \equiv 0 \pmod{p_i^{\alpha_i}}, i = \overline{1, k}$ là $n_i$ thì PT $f(x) \equiv 0 \pmod m$ có đúng $n_1 n_2 \dots n_k$ nghiệm modulo $m$.*

## III. ÁP DỤNG ĐỂ GIẢI BÀI TOÁN CHỨNG MINH SỰ TỒN TẠI TRONG SỐ HỌC

### Thí dụ 1
*Cho $p, q \in \mathbb{N}^* \setminus \{1\}, (p, q) = 1$. Chứng minh rằng tồn tại $k \in \mathbb{Z}$ sao cho $(pq - 1)^n k + 1$ là hợp số với mọi $n \in \mathbb{N}^*$.*

**Lời giải.** Do $(p, q) = 1$, theo định lí thặng dư Trung Hoa $\exists k \in \mathbb{N}^*$ thoả mãn HPT đồng dư $\begin{cases} k \equiv 1 \pmod p \\ k \equiv -1 \pmod q \end{cases}$.
- Nếu $n \mathrel{\vdots} 2 \Rightarrow (pq - 1)^n \equiv 1 \pmod q \Rightarrow (pq - 1)^n k \equiv -1 \pmod q \Rightarrow (pq - 1)^n k + 1 \equiv 0 \pmod q$.
- Nếu $n \not\vdots 2 \Rightarrow (pq - 1)^n \equiv -1 \pmod p \Rightarrow (pq - 1)^n k \equiv -1 \pmod p \Rightarrow (pq - 1)^n k + 1 \equiv 0 \pmod p$.

Vậy $(pq - 1)^n k + 1$ là hợp số với mọi $n \in \mathbb{N}^*$.

### Thí dụ 2 (Nordic 1998)
*1) Tìm tất cả số nguyên dương $n$ sao cho tồn tại dãy $(x_1, x_2, \dots, x_n)$ là hoán vị của $(1, 2, \dots, n)$ thoả mãn: $x_1 + x_2 + \dots + x_k \mathrel{\vdots} k$ với mọi $k = 1, 2, \dots, n$.*
*2) Tồn tại hay không một dãy vô hạn $x_1, x_2, x_3, \dots$ là hoán vị của $\mathbb{N}^*$ và thoả mãn: $x_1 + x_2 + \dots + x_k \mathrel{\vdots} k$ với mọi $k \in \mathbb{N}^*$?*

**Lời giải.**
1) $n = 1$ thoả mãn, $n = 3$ thoả mãn với dãy tương ứng là $1, 3, 2$. Giả sử $n \in \mathbb{N}^*$ thoả mãn đề bài, khi đó ta có: $\displaystyle\sum_{i=1}^n x_i = \sum_{i=1}^n i = \frac{n(n + 1)}{2} \mathrel{\vdots} n \Rightarrow n$ là số lẻ.

Giả sử $n \ge 5$, đặt $m = \dfrac{n + 1}{2}$. Theo gt $\displaystyle\sum_{i=1}^{n-1} x_i = mn - x_n \mathrel{\vdots} n - 1$ nên suy ra $x_n \equiv mn \equiv m \pmod{n - 1}$, $1 \le x_n \le n \Rightarrow x_n = m$.

Tương tự ta có $\displaystyle\sum_{i=1}^{n-2} x_i = m(n - 1) - x_{n-1} \mathrel{\vdots} n - 2 \Rightarrow x_{n-1} \equiv m(n - 1) \equiv m \pmod{n - 2}$, $1 \le x_{n-1} \le n \Rightarrow x_{n-1} = m = x_n$, vô lý. Vậy chỉ có $n = 1, n = 3$ thỏa mãn điều kiện đề bài.

2) Ta sẽ xây dựng một dãy $(x_n)_{n=1}^{+\infty}$ thoả mãn điều kiện đề bài. Lấy $x_1 = 1, x_2 = 3, x_3 = 2$. Giả sử $x_1, x_2, \dots, x_N$ là một dãy thoả mãn điều kiện $x_1 + x_2 + \dots + x_k \mathrel{\vdots} k$ với mọi $k = 1, 2, \dots, N$.

Đặt $x_1 + x_2 + \dots + x_N = s$. Gọi $n$ là số nguyên dương bé nhất không nằm trong dãy $x_1, x_2, \dots, x_N$. Do $(N + 1, N + 2) = 1$ nên theo định lí thặng dư Trung Hoa tồn tại một số nguyên $m > x_1, x_2, \dots, x_N$ thoả mãn
$$\begin{cases} m \equiv -s \pmod{N + 1} \\ m \equiv -s - n \pmod{N + 2} \end{cases}.$$

Đặt $x_{N+1} = m, x_{N+2} = n$, ta có dãy $x_1, x_2, \dots, x_N, x_{N+1}, x_{N+2}$ thoả mãn các điều kiện của bài toán vì $x_1 + \dots + x_N + x_{N+1} = s + m \mathrel{\vdots} (N + 1)$; $x_1 + \dots + x_{N+1} + x_{N+2} = s + m + n \mathrel{\vdots} (N + 2)$ và $x_1 + \dots + x_k \mathrel{\vdots} k, \forall k = 1, \dots, N$. Hiển nhiên dãy $(x_n)_{n=1}^{+\infty}$ xây dựng như trên thoả mãn điều kiện đề bài.

### Thí dụ 3 (Balkan 2000)
*Cho $A$ là một tập hợp khác rỗng các số nguyên dương. Chứng minh rằng tồn tại số nguyên dương $m$ sao cho mọi phần tử của tập $mA$ đều là lũy thừa của một số tự nhiên với số mũ lớn hơn $1$.*

**Lời giải.** Giả sử $A = \{a_1, a_2, \dots, a_k\}$. Gọi $p_1, p_2, \dots, p_N$ là tất cả các ước số nguyên tố của số $\displaystyle\prod_{i=1}^k a_i$. Với mỗi $i = 1, 2, \dots, k$ tồn tại các số nguyên không âm $\alpha_{i, j}$ sao cho $a_i = \displaystyle\prod_{j=1}^N p_j^{\alpha_{i, j}}$. Gọi $q_1, q_2, \dots, q_k$ là các số nguyên tố phân biệt. Theo định lý thặng dư Trung Hoa, với mỗi $j \in \{1, 2, \dots, N\}$ tồn tại $\beta_j \equiv -\alpha_{i, j} \pmod{q_i}, i = 1, 2, \dots, k$.

Đặt $m = \displaystyle\prod_{j=1}^N p_j^{\beta_j}$. Khi đó $m a_i = \displaystyle\prod_{j=1}^N p_j^{\alpha_{i, j} + \beta_j} = \left[\prod_{j=1}^N p_j^{\frac{\alpha_{i, j} + \beta_j}{q_i}}\right]^{q_i}$ là lũy thừa của một số tự nhiên với số mũ lớn hơn $1$. Ta có điều phải chứng minh.

### Thí dụ 4
*Chứng minh rằng tồn tại vô hạn số $k$ nguyên dương chẵn sao cho với mỗi số nguyên tố $p$ thì số $p^2 + k$ là hợp số.*

**Lời giải.** Nếu $p = 2$ thì $p^2 + k$ là hợp số với mọi số $k$ chẵn. Nếu $p > 3$ thì $p^2 \equiv 1 \pmod 3$. Suy ra với mọi $k$ chẵn và $k \equiv 2 \pmod 3$ thì $p^2 + k$ là hợp số (bội của $3$). Nếu $p = 3$ thì $p^2 + k = 9 + k \equiv 0 \pmod 5$ với $k \equiv 1 \pmod 5$. Do đó, gọi $k$ là số nguyên dương thoả mãn HPT đồng dư $\begin{cases} k \equiv 0 \pmod 2 \\ k \equiv 2 \pmod 3 \\ k \equiv 1 \pmod 5 \end{cases}$ thì $p^2 + k$ là hợp số với mọi số nguyên tố $p$ (đpcm).

### Thí dụ 5 (mathlink.ro)
*Chứng minh rằng tồn tại đa thức $P(x) \in \mathbb{Z}[x]$ không có nghiệm nguyên sao cho với mọi số nguyên dương $n$, tồn tại số nguyên dương $x$ thoả mãn $P(x) \mathrel{\vdots} n$.*

**Lời giải.** Xét đa thức $P(x) = (2x + 1)(3x + 1)$. Với mỗi số nguyên dương $n$, ta biểu diễn $n$ dưới dạng $n = 2^k(2m + 1)$. Vì $(3, 2^k) = 1$ nên tồn tại $a$ sao cho $3a \equiv -1 \pmod{2^k}$. Vì $(2, 2m + 1) = 1$ nên tồn tại $b$ sao cho $2b \equiv -1 \pmod{2m + 1}$.

Vì $(2^k, 2m + 1) = 1$ nên theo định lí thặng dư Trung Hoa, tồn tại số nguyên $x$ là nghiệm của HPT đồng dư:
$$\begin{cases} x \equiv a \pmod{2^k} \\ x \equiv b \pmod{2m + 1} \end{cases}.$$
Theo lập luận trên $P(x) = (2x + 1)(3x + 1) \mathrel{\vdots} n$ (đpcm).

### Thí dụ 6
*Cho $n, h \in \mathbb{N}^*$. Chứng minh rằng tồn tại $n$ số tự nhiên liên tiếp thỏa mãn mỗi số đều có ít nhất $h$ ước số nguyên tố phân biệt.*

**Lời giải.** Do tập hợp các số nguyên tố là vô hạn nên ta có thể chọn $nh$ số nguyên tố phân biệt $p_1 < p_2 < \dots < p_h < \dots < p_{nh}$. Theo định lý thặng dư Trung Hoa thì tồn tại $k \in \mathbb{N}^*$ là nghiệm của HPT:
$$\begin{cases} k \equiv -1 \pmod{p_1 p_2 \dots p_h} \\ k \equiv -2 \pmod{p_{h+1} p_{h+2} \dots p_{2h}} \\ \dots \\ k \equiv -i \pmod{p_{(i-1)h+1} p_{(i-1)h+2} \dots p_{ih}} \\ \dots \\ k \equiv -n \pmod{p_{(n-1)h+1} p_{(n-1)h+2} \dots p_{nh}} \end{cases}.$$
Từ đó ta có $n$ số tự nhiên liên tiếp là $k + 1, k + 2, \dots, k + n$ thỏa mãn mỗi số đều có ít nhất $h$ ước số nguyên tố phân biệt.

### Thí dụ 7 (HSG Trại hè Hùng Vương 2014)
*Chứng minh rằng tồn tại $16$ số nguyên dương liên tiếp sao cho không có số nào trong $16$ số đó có thể biểu diễn được dưới dạng $|7x^2 + 9xy - 5y^2| \; (x, y \in \mathbb{Z})$.*

**Lời giải.** Đặt $|7x^2 + 9xy - 5y^2| = A \Rightarrow 28A = |(14x + 9y)^2 - 13 \cdot 17 y^2|$. Ta xét số dư khi chia $A$ cho $9, 13$ và $17$ thu được:
- $A$ chia cho $9$ không có số dư là $3, 6$;
- $A$ chia cho $13$ không có số dư là $1, 3, 4, 9, 10, 12$;
- $A$ chia cho $17$ không có số dư là $1, 2, 4, 8, 9, 13, 15, 16$.

Theo định lý thặng dư Trung Hoa tồn tại số nguyên dương $n$ thỏa mãn: $\begin{cases} n \equiv -4 \pmod 9 \\ n \equiv -2 \pmod{13} \\ n \equiv 0 \pmod{17} \end{cases}$. Rõ ràng:
- $n + 7; n + 10$ không có dạng $|7x^2 + 9xy - 5y^2|$;
- $n + 3; n + 5; n + 6; n + 11; n + 12; n + 14$ không có dạng $|7x^2 + 9xy - 5y^2|$;
- $n + 1; n + 2; n + 4; n + 8; n + 9; n + 13; n + 15; n + 16$ không có dạng $|7x^2 + 9xy - 5y^2|$.

Suy ra tồn tại $16$ số nguyên dương liên tiếp $n + 1; n + 2; \dots; n + 15; n + 16$ thỏa mãn.

## IV. ÁP DỤNG TRONG CÁC BÀI TOÁN VỀ CHỨNG MINH CHIA HẾT VÀ TÌM SỐ NGUYÊN THỎA MÃN ĐIỀU KIỆN CHO TRƯỚC

### Thí dụ 1 (Shortlisted IMO 1998)
*Xác định tất cả $n \in \mathbb{N}^*$ sao cho với $n$ này tồn tại $m \in \mathbb{Z}$ sao cho: $2^n - 1 \mid m^2 + 9$.*

**Lời giải.** Ta chứng minh $2^n - 1 \mid m^2 + 9 \Leftrightarrow n = 2^s \; (s \in \mathbb{N}^*)$.

*Điều kiện cần.* Đặt $n = 2^s t \; (s \in \mathbb{N}, t \in \mathbb{N}^*, (t, 2) = 1)$. Nếu $t \ge 3$, ta có $2^t - 1 \mid 2^n - 1 \Rightarrow 2^t - 1 \mid m^2 + 9$. Ta có $2^t - 1 \equiv -1 \pmod 4 \Rightarrow \exists p \in \mathbb{P} \; (p \neq 3): p \equiv -1 \pmod 4$ và $p \mid 2^t - 1$ (vì $2^t - 1 \neq 3^k$ với $t \ge 3$) $\Rightarrow p \mid m^2 + 9 = m^2 + 3^2 \Rightarrow p \mid 3 \Rightarrow p = 3$ (mâu thuẫn). Do đó $t = 1$ tức là $n = 2^s$.

*Điều kiện đủ.* Với $n = 2^s$, ta có $2^n - 1 = 2^{2^s} - 1 = (2 - 1)(2 + 1)(2^2 + 1)(2^{2^2} + 1) \cdots (2^{2^{s-1}} + 1)$. Từ đó $2^n - 1 \mid m^2 + 9 \Rightarrow 2^{2^t} + 1 \mid m^2 + 9, \forall t = \overline{1, s - 1}$.

Mà $(2^{2^\alpha} + 1, 2^{2^\beta} + 1) = 1 \; (\alpha \neq \beta)$ nên theo định lí thặng dư Trung Hoa HPT $x \equiv 2^{2^t} \pmod{2^{2^{t+1}} + 1}$ với $t = \overline{0, s - 2}$ có nghiệm. Do đó tồn tại $c \in \mathbb{Z} : c \equiv 2^{2^t} \pmod{2^{2^{t+1}} + 1} \Rightarrow c^2 + 1 \equiv 0 \pmod{2^{2^{t+1}} + 1}, \forall t = \overline{0, s - 2}$. Từ đây suy ra $2^n - 1 \mid 9(c^2 + 1) = m^2 + 9$, trong đó $m = 3c$.

### Thí dụ 2
*Tìm tất cả các số nguyên dương $a$ sao cho: $2^n - n^2 \mid a^n - n^a$, với mọi số $n$ nguyên dương $n \ge 5$.*

**Lời giải.** Chọn số nguyên tố $p$ sao cho $p > \max\{2, a, |a^2 - 2^a|\}$. Theo định lý thặng dư Trung Hoa, tồn tại $n \in \mathbb{N}^*, n \ge 5$ là nghiệm của hệ $\begin{cases} n \equiv 2 \pmod p \\ n \equiv 2 \pmod{p - 1} \end{cases}$. Khi đó $2^n - n^2 \equiv 2^2 - 2^2 \equiv 0 \pmod p \Rightarrow p \mid a^n - n^a$. Mà $a^n - n^a \equiv a^2 - 2^a \pmod p \Rightarrow p \mid a^2 - 2^a$. Do $p > |a^2 - 2^a|$ nên $a^2 - 2^a = 0 \Rightarrow a \in \{2; 4\}$. Thử lại $a = 2, a = 4$ thỏa mãn.

### Thí dụ 3
*1) Cho số nguyên dương $n$ không có ước chính phương khác $1$. Chứng minh rằng nếu $a^n - 1 \mathrel{\vdots} n$ thì $a^n - 1 \mathrel{\vdots} n^2$.*
*2) Tìm $n \in \mathbb{Z}^+, n > 1$ có tính chất với mọi $a \in \mathbb{Z}^+$ nếu $a^n - 1 \mathrel{\vdots} n$ thì $a^n - 1 \mathrel{\vdots} n^2$.*

**Lời giải.**
1) Nếu $n = p \in \mathbb{P}, \forall a \in \mathbb{N}^*$ có $a^p - 1 \mathrel{\vdots} p \Leftrightarrow a^p - a + a - 1 \mathrel{\vdots} p \Leftrightarrow a \equiv 1 \pmod p$. Từ đó $a^p - 1 = (a - 1)(a^{p-1} + a^{p-2} + \dots + a + 1) \equiv 0 \pmod{p^2}$.

Nếu $n = p_1 p_2 \dots p_k$ thì $a^n - 1 = a^{p_1 p_2 \dots p_k} - 1 \mathrel{\vdots} p_1 p_2 \dots p_k$. Ta có $\left(a^{\prod_{j \neq i} p_j}\right)^{p_i} - 1 \mathrel{\vdots} p_i \Rightarrow \left(a^{\prod_{j \neq i} p_j}\right)^{p_i} - 1 \mathrel{\vdots} p_i^2 \Rightarrow a^{p_1 p_2 \dots p_k} - 1 \mathrel{\vdots} (p_1 p_2 \dots p_k)^2$ hay $a^n - 1 \mathrel{\vdots} n^2$.

2) Ta chứng minh $n = 2^\alpha p_1 p_2 \dots p_k$, $0 \le \alpha \le 2, \alpha \in \mathbb{Z}$, $p_i \in \mathbb{P}$ phân biệt, $(p_i, 2) = 1, i = \overline{1, k}$.

*Điều kiện đủ.* Ta chỉ cần xét $n = 4 p_1 p_2 \dots p_k$. Đặt $A = a^{p_1 p_2 \dots p_k}$, $a^n - 1 = A^4 - 1 \mathrel{\vdots} 4$, do $A$ lẻ nên $A^4 - 1 = (A - 1)(A + 1)(A^2 + 1) \mathrel{\vdots} 16 \Rightarrow a^n - 1 \mathrel{\vdots} 4^2$. Đặt $B = a^4$, $a^n - 1 = B^{p_1 p_2 \dots p_k} - 1 \mathrel{\vdots} p_1 p_2 \dots p_k \Rightarrow a^n - 1 \mathrel{\vdots} (p_1 p_2 \dots p_k)^2$ theo phần 1). Mà $(4^2, p_1^2 \dots p_k^2) = 1 \Rightarrow a^n - 1 \mathrel{\vdots} (4 p_1 p_2 \dots p_k)^2 = n^2$.

*Điều kiện cần.* Giả sử $n = p^\alpha q, p \in \mathbb{P}, (p, 2) = 1, (q, 2) = 1, q, \alpha \in \mathbb{N}$ (với $(p, q) = 1$). Lấy $a = pq + 1 \Rightarrow a^n - 1 = a^{p^\alpha q} - 1 = p^{\alpha + 1} h, (h, p) = 1$ (chứng minh bằng quy nạp). Do đó $\begin{cases} a^n - 1 \mathrel{\vdots} a - 1 \mathrel{\vdots} q \\ a^n - 1 \mathrel{\vdots} p^\alpha \end{cases}$. Do $a^n - 1 \mathrel{\vdots} n \Rightarrow a^n - 1 \mathrel{\vdots} n^2 \Rightarrow p^{\alpha + 1} h \mathrel{\vdots} p^{2\alpha} q^2 \Rightarrow \alpha + 1 \ge 2\alpha \Leftrightarrow \alpha \le 1$. Vậy số mũ của $p$ là $0$ hoặc $1$.

Xét $p = 2$, giả sử $n = 2^\alpha t, t \in \mathbb{N}, (t, 2) = 1$ thì $5^{2t} - 1 = 25^t - 1 = 8m, m \in \mathbb{N}, m$ lẻ. Theo định lý thặng dư Trung Hoa tồn tại số nguyên dương $a$ là nghiệm HPT đồng dư $\begin{cases} a \equiv 5 \pmod{16} \\ a \equiv 1 \pmod t \end{cases}$. Đặt $A = a^t \Rightarrow a^n - 1 = A^{2^\alpha} - 1 = (A^2 - 1)(A^2 + 1)(A^{2^2} + 1) \cdots (A^{2^{\alpha - 1}} + 1) = 2^{\alpha + 2} V, (V, 2) = 1$ vì $A^2 - 1 = a^{2t} - 1 \equiv 25^t - 1 \equiv 8 \pmod{16}$, $A^{2^i} + 1 \equiv 2 \pmod 4$. Do $a^n - 1 \mathrel{\vdots} n$ thì $a^n - 1 \mathrel{\vdots} n^2$, tức là $2^{\alpha + 2} V \mathrel{\vdots} 2^{2\alpha} t^2 \Rightarrow \alpha + 2 \ge 2\alpha \Leftrightarrow \alpha \le 2 \Leftrightarrow \alpha \in \{0, 1, 2\}$.

Vậy $n = 2^\alpha p_1 p_2 \dots p_k, 0 \le \alpha \le 2, \alpha \in \mathbb{Z}, p_i \in \mathbb{P}$ phân biệt, $(p_i, 2) = 1, i = \overline{1, k}$.

### Thí dụ 4 (Selection tests for the BMO and IMO Romanian teams 2006)
*Cho $a, b$ là các số nguyên dương, sao cho với mỗi số nguyên dương $n$ ta có $a^n + n \mid b^n + n$. Chứng minh rằng $a = b$.*

**Lời giải.** Giả sử $a \neq b$. Ta có khi $n = 1$ thì $a + 1 \mid b + 1 \Rightarrow b > a$. Gọi $p$ là số nguyên tố: $p > b$. Theo định lí thặng dư Trung Hoa tồn tại số nguyên dương $n$ là nghiệm HPT đồng dư $\begin{cases} n \equiv 1 \pmod{p - 1} \\ n \equiv -a \pmod p \end{cases}$, chọn $n = (a + 1)(p - 1) + 1$. Theo định lí Fermat,
$$a^n = a^{(a + 1)(p - 1) + 1} = a \underbrace{(a^{p - 1} \cdots a^{p - 1})}_{a + 1\text{ lần}} \equiv a \pmod p$$
$\Rightarrow a^n + n \equiv a + n \equiv 0 \pmod p \Leftrightarrow p \mid a^n + n \Rightarrow p \mid b^n + n$ (1). Mà theo định lí Fermat, $b^n + n \equiv b - a \pmod p$ (2). Từ (1) và (2) suy ra $p \mid b - a$, vô lí. Vậy điều giả sử $a \neq b$ là sai, do đó $a = b$.

### Thí dụ 5
*Chứng minh rằng mọi số $N$ nguyên dương là tích của $2015$ số nguyên tố lẻ phân biệt đều là ước của vô số số có dạng $a^{a + 1} + (a + 1)^a$, với $a$ là số nguyên dương.*

**Lời giải.** Nhận xét: với số $p$ là số nguyên tố lẻ, tồn tại $a \in \mathbb{N}^*$ thoả mãn $p \mid a^{a + 1} + (a + 1)^a$. Thật vậy, chọn $\begin{cases} a \equiv -2 \pmod p \\ a + 1 \equiv 0 \pmod{p - 1} \end{cases} \Leftrightarrow \begin{cases} a \equiv -2 \pmod p \\ a \equiv -1 \pmod{p - 1} \end{cases} \; (*)$. Theo định lý thặng dư Trung Hoa hệ $(*)$ có nghiệm $a = p - 2 + kp(p - 1), k \in \mathbb{N}^*$.

Khi $N = p_1 p_2 \dots p_{2015}$, $p_j$ là số nguyên tố lẻ. Theo nhận xét trên với mỗi $p_j \; (j = \overline{1, 2015})$ luôn tồn tại $a_j$ mà $p_j \mid a_j^{a_j + 1} + (a_j + 1)^{a_j}$. Xét HPT đồng dư $a \equiv a_j \pmod{p_j(p_j - 1)}$ *(tức lấy theo các modulo nguyên tố cùng nhau phù hợp hoặc $a \equiv a_j \pmod{p_j}$ kết hợp $a \equiv -1 \pmod{\text{BCNN}(p_j - 1)}$)*, theo định lý thặng dư Trung Hoa hệ luôn tồn tại vô hạn số $a$ như vậy (đpcm).

### Thí dụ 6
*Cho $n$ là số nguyên dương lẻ và $n > 3$. Gọi $k, t$ là hai số nguyên dương nhỏ nhất để các số $kn + 1$ và $tn$ là số chính phương. Chứng minh rằng $n$ là số nguyên tố khi và chỉ khi $\min\{k, t\} > \dfrac{n}{4}$.*

**Lời giải.**
- $(\Rightarrow)$ Giả sử $n$ là số nguyên tố. Khi đó $n \mid tn$ và $tn$ là số chính phương nên $n^2 \mid tn \Rightarrow n \mid t$, điều này dẫn đến $t \ge n > \dfrac{n}{4}$. Mặt khác, đặt $u^2 = kn + 1 \Rightarrow u^2 \equiv 1 \pmod n, n \in \mathbb{P} \Rightarrow (u + 1) \mathrel{\vdots} n$ hoặc $(u - 1) \mathrel{\vdots} n \Rightarrow u \ge n - 1$ (do $u > 1$) $\Rightarrow kn + 1 \ge (n - 1)^2 \Rightarrow k \ge n - 2 \Rightarrow k \ge \dfrac{n}{4}$ (thực tế $k > \dfrac{n}{4}$ vì $n > 3$). Từ hai điều trên có $\min\{k, t\} > \dfrac{n}{4}$.
- $(\Leftarrow)$ **TH1.** $n$ chỉ có một ước số nguyên tố. Đặt $n = p^\alpha \; (p \in \mathbb{P}, p \ge 3)$. Nếu $\alpha$ chẵn, ta lấy $t = 1 < \dfrac{n}{4} \Rightarrow tn = p^\alpha$ là số chính phương, mâu thuẫn với giả thiết. Nếu $\alpha$ lẻ, $\alpha \ge 3$, ta lấy $t = p < \dfrac{p^\alpha}{4} = \dfrac{n}{4} \Rightarrow tn = p^{\alpha + 1}$ là số chính phương, mâu thuẫn với giả thiết. Do đó $\alpha = 1 \Rightarrow n = p \in \mathbb{P}$.
- **TH2.** $n$ có ít nhất hai ước số nguyên tố phân biệt. Khi đó $n$ có thể biểu diễn dưới dạng $n = p^\alpha m \; (p \in \mathbb{P}, p \ge 3, m \in \mathbb{N}^*, (m, 2) = (m, p) = 1)$. Theo định lý thặng dư Trung Hoa tồn tại $s \in \mathbb{Z}$ sao cho $\begin{cases} s \equiv 1 \pmod{p^\alpha} \\ s \equiv -1 \pmod m \end{cases}$, suy ra $n \mid s^2 - 1$. Hơn nữa, có thể chọn $s \in \mathbb{Z}$ sao cho $|s| \le \dfrac{n}{2}$. Vì $s \not\equiv 1 \pmod m$ và $s \not\equiv -1 \pmod{p^\alpha}$ dẫn đến $|s| \neq 1$ tức là $s^2 \neq 1$. Bây giờ ta lấy $k = \dfrac{s^2 - 1}{n} \Rightarrow k \in \mathbb{N}^*$. Mặt khác $kn + 1 = s^2$ là số chính phương và $k = \dfrac{s^2 - 1}{n} < \dfrac{s^2}{n} \le \dfrac{n^2 / 4}{n} = \dfrac{n}{4}$, mâu thuẫn với $\min\{k, t\} > \dfrac{n}{4}$. Do đó trường hợp này không xảy ra. Vậy $n = p \in \mathbb{P}$.

## V. BÀI TẬP TƯƠNG TỰ

1. Giải HPT đồng dư $\begin{cases} x \equiv 1 \pmod 2 \\ x \equiv 2 \pmod 3 \\ x \equiv 3 \pmod 4 \\ x \equiv 4 \pmod 5 \end{cases}$ (với $0 < x < 120$).
3. Cho các số nguyên dương $n, h, d$. Chứng minh rằng luôn tồn tại một cấp số cộng $n$ số hạng có công sai $d$, sao cho mọi số hạng của cấp số cộng đều có ít nhất $h$ ước số nguyên tố phân biệt.
4. *(Korea MO 1999)* Tìm tất cả các số tự nhiên $n$ sao cho $2n - 1$ chia hết cho $3$ và tồn tại $m \in \mathbb{Z}$ sao cho $4m^2 + 1$ chia hết cho $\dfrac{2n - 1}{3}$.
5. Cho $f(x)$ là đa thức với hệ số nguyên. Giả sử rằng có một tập hữu hạn các số nguyên tố $A = \{p_1, p_2, \dots, p_n\}$ sao cho với mọi số nguyên $a$ luôn tồn tại số $p_i \in A$ sao cho $f(a)$ chia hết cho $p_i$. Chứng minh rằng tồn tại một số nguyên tố $p$ sao cho $f(x)$ chia hết cho $p$ với mọi số nguyên $x$.
6. Cho các số nguyên dương $a, b$. Chứng minh rằng luôn tồn tại $m$ số liên tiếp của dãy số $a + b, a + 2b, a + 3b, \dots, a + nb, \dots$ là hợp số.
7. Chứng minh rằng với mọi số nguyên dương $n$, luôn tồn tại tập hợp $S$ gồm $n$ phần tử sao cho bất kì tập con nào của $S$ cũng có tổng các phần tử là lũy thừa với số mũ lớn hơn $1$ của một số tự nhiên.
8. Chứng minh rằng với mọi số nguyên dương $n$, luôn tồn tại dãy $n$ số tự nhiên liên tiếp sao cho bất kì số nào trong dãy cũng đều có ước dạng $2^k - 1$, với $k$ là số tự nhiên lớn hơn $1$.
9. Chứng minh rằng không tồn tại đa thức $f(x)$ với hệ số nguyên có bậc nguyên dương, sao cho $f(k)$ là số nguyên tố với mọi số nguyên dương $k$.
10. *(Czech-Slovak 1997)* Chứng minh rằng tồn tại một dãy số tăng $\{a_n\}_{n=1}^{+\infty}$ các số tự nhiên sao cho với mọi $k \in \mathbb{N}$, dãy $\{k + a_n\}_{n=1}^{+\infty}$ chỉ chứa hữu hạn các số nguyên tố.
11. Chứng minh rằng tồn tại vô hạn số nguyên dương $a$ thỏa mãn các điều kiện sau:
    1) tồn tại $x, y \in \mathbb{Z}, (x, y) = 1$ sao cho $a^2 = x^3 + y^3$,
    2) tồn tại $b \in \mathbb{Z}$ sao cho $b^2 + 3$ chia hết cho $a^2(a^2 + 3)$.
12. Cho $f_1(x), f_2(x), \dots, f_n(x)$ là $n$ đa thức với hệ số nguyên khác $0$. Chứng minh rằng tồn tại đa thức $P(x)$ với hệ số nguyên sao cho với mọi $i = \overline{1, n}$ ta luôn có $P(x) + f_i(x)$ là đa thức bất khả quy trên $\mathbb{Z}$.
13. *(Bulgaria TST 2003)* Ta gọi một tập hợp các số nguyên dương $C$ là *tốt* nếu với mọi số nguyên dương $k$ thì tồn tại $a, b$ khác nhau trong $C$ sao cho $(a + k, b + k) > 1$. Giả sử ta có một tập tốt mà tổng các phần tử trong đó bằng $2003$. Chứng minh rằng ta có thể loại đi một phần tử $c$ trong $C$ sao cho tập còn lại vẫn là tập tốt.
14. Chứng minh rằng với mọi số nguyên dương $n \; (n \ge 2)$, luôn tồn tại hai số nguyên dương $a, b$ sao cho $(a + i, b + j) > 1, \forall i, j \in \{1, 2, \dots, n - 1\}$.
15. Ta gọi một hình vuông là *hình vuông tốt*, nếu nó có $4$ đỉnh là các điểm nguyên, đồng thời đoạn thẳng nối tâm $O$ với tất cả các điểm nguyên trên biên và trong hình vuông đó chứa ít nhất một điểm nguyên khác hai đầu mút. Chứng minh rằng với mọi số nguyên dương $n$ đều tồn tại một hình vuông tốt dạng $n \times n$.
16. Tìm số nguyên dương $n$ sao cho với mọi hệ thặng dư thu gọn $n$ là $\{a_1, a_2, \dots, a_{\varphi(n)}\}$ ta có $a_1 a_2 \dots a_{\varphi(n)} \equiv -1 \pmod n$.
17. *(USA-TST 2009)* Chứng minh rằng tồn tại một dãy số tăng $\{a_n\}_{n=1}^{+\infty}$ các số tự nhiên sao cho với mọi $n$ thì $a_1 a_2 \dots a_n - 1$ là tích của hai số nguyên liên tiếp.
18. *(Moldova TST 2009)*
    a) Chứng minh rằng tập các số nguyên có thể phân hoạch thành các cấp số cộng với công sai khác nhau.
    b) Chứng minh rằng tập các số nguyên không thể viết được dưới dạng hợp của các cấp số cộng với công sai đôi một nguyên tố cùng nhau.
19. Cho số nguyên dương $n = p_1^{\alpha_1} p_2^{\alpha_2} \dots p_k^{\alpha_k}$, trong đó $p_1, p_2, \dots, p_k$ là các số nguyên tố đôi một khác nhau. Tìm số nghiệm của PT đồng dư $x^2 + x \equiv 0 \pmod n$.
20. Cho tập $A_n = \{a \in \mathbb{N} \mid 1 \le a \le n, (a, n) = 1\}$. Tìm $|A_n|$.
21. Tồn tại hay không số nguyên dương $n$ để $n \cdot 2^{2^{2015}} - n - 81$ là số chính phương?
22. Cho số nguyên dương $n$. Chứng minh rằng tồn tại số nguyên dương $m$ thỏa mãn hệ đồng dư
$$\begin{cases} 2^m \equiv 2015 \pmod{3^n} \\ 2^m \equiv 3^{2015} \pmod{2^n} \end{cases}.$$
