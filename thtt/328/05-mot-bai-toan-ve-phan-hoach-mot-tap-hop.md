---
layout: thtt_article
title: "Một bài toán về phân hoạch một tập hợp"
slug: "05-mot-bai-toan-ve-phan-hoach-mot-tap-hop"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Trần Tuyết Thanh (GV Học viện Phòng không Không quân, Sơn Tây, Hà Tây)"
issue: 328
month: "10"
year: 2004
magazine_pages: "5–7"
pages: "5–7"
lang: vi
permalink: /thtt/328/05-mot-bai-toan-ve-phan-hoach-mot-tap-hop/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/328/photos/banner-thst.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm toán học sơ cấp">
</figure>

Trước hết ta hãy bắt đầu bằng bài toán đơn giản của sách giáo khoa *Giải tích lớp 12* (sách chỉnh lí hợp nhất năm 2000).

**Bài toán 1** *(Bài tập 17 phần b, trang 169 – Giải tích 12)*. *Có bao nhiêu cách phân phối 5 đồ vật khác nhau cho 3 người, sao cho mỗi người nhận được ít nhất một đồ vật.*

Lời giải của bài toán này đã được trình bày trong cuốn sách *Bài tập Giải tích 12* theo ý tưởng xét các khả năng phân tích số tự nhiên 5 thành tổng của ba số nguyên dương:

$$5 = 1 + 1 + 3 = 1 + 2 + 2 = 1 + 3 + 1 = 2 + 1 + 2 = 2 + 2 + 1 = 3 + 1 + 1.$$

Ứng với mỗi khả năng trên tìm số cách chia tương ứng và theo nguyên lí cộng ta được số cách chia theo yêu cầu bài toán là 150.

*Phân tích lời giải:* Lời giải theo ý tưởng trên thực hiện sẽ khá phức tạp khi số đồ vật cho trước là khá lớn và số người được chia cũng khá lớn. Bài viết này xin được trình bày phương pháp giải bài toán tổng quát của bài toán 1.

**Bài toán 2.** *Có bao nhiêu cách phân phối $n$ đồ vật khác nhau cho $k$ người sao cho mỗi người nhận được ít nhất một đồ vật ($n, k \in \mathbb{N}^*$).*

Để giải quyết bài toán 2 chúng ta cần một số kiến thức bổ sung về sự phân hoạch một tập hợp:

### 1. Các khái niệm

Các tập hợp khác rỗng $A_1, A_2, \dots, A_k$ được gọi là *một phân hoạch* của tập hợp $A$ nếu:

$$\begin{cases} A = A_1 \cup A_2 \cup \dots \cup A_k \\ A_i \cap A_j = \varnothing \quad \forall i, j \in \{1, 2, \dots, k\},\; i \ne j \end{cases}$$

Mỗi tập con $A_i$ ($i = 1, 2, \dots, k$) được gọi là *một thành phần* của phân hoạch.

Kí hiệu $|A|$ là số các phần tử của tập hợp $A$ (lực lượng của tập $A$) và $S(n, k)$ là số tất cả các phân hoạch của tập $A$ gồm $n$ phần tử thành $k$ tập khác rỗng với các số $n, k$ nguyên dương và $k \le n$. Dễ dàng thấy $S(n, 1) = S(n, n) = 1$.

### 2. Công thức truy hồi của $S(n, k)$

Chứng minh rằng $S(n, k)$ thỏa mãn hệ thức sau:

$$S(n + 1, k) = k\,S(n, k) + S(n, k - 1) \quad \text{với } k \le n \quad (1)$$

*Lời giải.* Giả sử $A$ là tập hợp với $|A| = n + 1$; $A = \{a_1, a_2, \dots, a_n, a_{n+1}\}$. Gọi $P$ là tập tất cả các phân hoạch của tập $A$ thành $k$ tập khác rỗng thì ta có $|P| = S(n + 1, k)$ (2).

- $P_1$ là tập tất cả các phân hoạch của tập $A$ thành $k$ thành phần khác rỗng sao cho $\{a_{n+1}\}$ là một thành phần của phân hoạch đó.
- $P_2$ là tập tất cả các phân hoạch của tập $A$ thành $k$ thành phần khác rỗng sao cho $\{a_{n+1}\}$ không là một thành phần của các phân hoạch đó. Khi đó $\begin{cases} P = P_1 \cup P_2 \\ P_1 \cap P_2 = \varnothing \end{cases}$.

*Tính $|P_1|$:* Vì $\{a_{n+1}\}$ là một thành phần của mỗi phân hoạch trong $P_1$, nên mỗi phân hoạch trong $P_1$ tương ứng với đúng một phân hoạch của tập $A \setminus \{a_{n+1}\} = \{a_1, a_2, \dots, a_n\}$ thành $k - 1$ thành phần khác rỗng, do đó $|P_1| = S(n, k - 1)$ (3).

*Tính $|P_2|$:* Xét phân hoạch của $P_2$, chẳng hạn $\alpha = \{A_1, A_2, \dots, A_k\}$ với $a_{n+1} \in A_1$. Khi đó $A_1 \setminus \{a_{n+1}\} \ne \varnothing$ do $\{a_{n+1}\}$ không là một thành phần trong phân hoạch của $P_2$. Vì vậy $\alpha_1 = \{A_1 \setminus \{a_{n+1}\}, A_2, \dots, A_k\}$ tạo thành một phân hoạch gồm $k$ thành phần khác rỗng của tập $A \setminus \{a_{n+1}\}$. Xét tương tự khi $a_{n+1} \in A_i$ ($i = 2, 3, \dots, k$).

Ngược lại nếu $\beta = \{B_1, B_2, \dots, B_k\}$ là một phân hoạch của tập $A \setminus \{a_{n+1}\}$ thành $k$ thành phần khác rỗng thì:

$$\begin{cases} \beta_1 = \{B_1 \cup \{a_{n+1}\}, B_2, \dots, B_k\} \\ \beta_2 = \{B_1, B_2 \cup \{a_{n+1}\}, \dots, B_k\} \\ \cdots \\ \beta_k = \{B_1, B_2, \dots, B_k \cup \{a_{n+1}\}\} \end{cases}$$

là các phân hoạch của tập $A$ thành $k$ thành phần trong $P_2$ và do vậy ta có $|P_2| = k\,S(n, k)$ (4).

Từ (2), (3), (4) và theo nguyên lí cộng $|P| = |P_1| + |P_2|$ ta có $S(n + 1, k) = k\,S(n, k) + S(n, k - 1)$. Công thức được chứng minh.

Trở lại bài toán 2, ta thấy phép chia theo yêu cầu bài toán là một phép chọn qua hai bước:

- *Bước 1:* Số cách chia $n$ đồ vật khác nhau thành $k$ phần sao cho mỗi phần có ít nhất một đồ vật chính là số tất cả các phân hoạch của tập $A$ gồm $n$ phần tử thành $k$ tập khác rỗng, theo định nghĩa ở trên số cách chia của bước này là $S(n, k)$.
- *Bước 2:* Vì mỗi thành phần đem phân phối cho người khác nhau thì coi là khác nhau nên ứng với mỗi cách chia ở bước thứ nhất ta đem hoán vị các phần cho nhau thì được $k!$ cách phân phối đồ vật cho $k$ người.

Theo nguyên lí nhân suy ra số cách chia của bài toán 2 là: $k!\,S(n, k)$.

### 3. Tính giá trị $S(n, k)$

Từ $S(n, 1) = S(n, n) = 1$ và từ công thức truy hồi của $S(n, k)$ ta thấy $S(n, k)$ có những tính chất giống như đối với công thức tổ hợp $C_n^k$ nên ta cũng xây dựng được tam giác số để tìm giá trị của $S(n, k)$ ($1 \le k \le n$) tương tự như tam giác số Pascal đối với $C_n^k$. Trong bảng dưới đây dòng thứ $n$ là dãy số $S(n, 1), S(n, 2), \dots, S(n, n - 1), S(n, n)$:

| $n$ | $k=1$ | $k=2$ | $k=3$ | $k=4$ | $k=5$ | $k=6$ |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | | | | | |
| 2 | 1 | 1 | | | | |
| 3 | 1 | 3 | 1 | | | |
| 4 | 1 | 7 | 6 | 1 | | |
| 5 | 1 | 15 | 25 | 10 | 1 | |
| 6 | 1 | 31 | 90 | 65 | 15 | 1 |

Nhìn vào bảng giá trị của $S(n, k)$ ta thấy $S(5, 3) = 25$, vì vậy số cách chia của bài toán 1 là: $3!\,S(5, 3) = 6 \cdot 25 = 150$ (cách).

Cuối cùng để giải quyết trọn vẹn vấn đề đã đặt ra, ta tìm công thức tổng quát của $S(n, k)$ tính theo $n$ và $k$.

### 4. Công thức tổng quát của $S(n, k)$

Chứng minh rằng:

$$S(n, k) = \frac{1}{k!}\sum_{j=1}^{k}(-1)^{k-j} C_k^j \cdot j^n \quad (5)$$

với các số nguyên dương $n, k$ và $k \le n$.

*Lời giải.* Chứng minh quy nạp theo $n$.

- Với $n = 1$ thì $k = 1$ và có $S(1, 1) = (-1)^0 \cdot 1 = 1$ đúng theo định nghĩa.
- Giả sử công thức (5) được chứng minh đúng cho $n$ và mọi số nguyên dương $k \le n$. Ta cần chứng minh công thức (5) cũng đúng cho $n + 1$ và mọi số nguyên dương $k \le n + 1$. Ta chứng minh với $k \le n$ thì:

$$S(n + 1, k) = \frac{1}{k!}\sum_{j=1}^{k}(-1)^{k-j} C_k^j \cdot j^{n+1} \quad (6)$$

Thật vậy áp dụng bổ đề và với $k \le n$ ta có:

$$S(n + 1, k) = k \cdot S(n, k) + S(n, k - 1) = k \cdot \frac{1}{k!}\sum_{j=1}^{k}(-1)^{k-j} C_k^j j^n + \frac{1}{(k - 1)!}\sum_{j=1}^{k-1}(-1)^{k-1-j} C_{k-1}^j j^n$$
$$= \frac{1}{k!}\left[k\sum_{j=1}^{k}(-1)^{k-j} C_k^j j^n + k\sum_{j=1}^{k-1}(-1)^{k-1-j} C_{k-1}^j j^n\right]$$
$$= \frac{1}{k!}\left[k\sum_{j=1}^{k-1}(-1)^{k-j} j^n (C_k^j - C_{k-1}^j) + (-1)^{k-k} C_k^k k^{n+1}\right]$$
$$= \frac{1}{k!}\left[k\sum_{j=1}^{k-1}(-1)^{k-j} C_{k-1}^{j-1} j^n + (-1)^{k-k} C_k^k k^{n+1}\right] \quad (\text{do } C_k^j = C_{k-1}^j + C_{k-1}^{j-1})$$
$$= \frac{1}{k!}\left[\sum_{j=1}^{k-1}(-1)^{k-j}\left(\frac{k}{j}C_{k-1}^{j-1}\right) j^{n+1} + (-1)^{k-k} C_k^k k^{n+1}\right] = \frac{1}{k!}\sum_{j=1}^{k}(-1)^{k-j} C_k^j j^{n+1} \quad (\text{do } k C_{k-1}^{j-1} = j C_k^j).$$

Vậy (6) được chứng minh. Với $k = n + 1$ ta còn chứng minh:

$$1 = S(n + 1, n + 1) = \frac{1}{(n + 1)!}\sum_{j=1}^{n+1}(-1)^{n+1-j} C_{n+1}^j \cdot j^{n+1} \quad (7)$$

Bạn đọc nào chứng minh được công thức (7) ngắn gọn xin gửi về Tòa soạn THTT.

Theo nguyên lí quy nạp toán học với $k \le n$ có: $S(n, k) = \dfrac{1}{k!}\displaystyle\sum_{j=1}^{k}(-1)^{k-j} C_k^j j^n$. Các công thức tính số phân hoạch của một tập hợp $S(n, k)$ sẽ còn giúp ích cho các bạn giải nhiều bài toán tổ hợp khác.
