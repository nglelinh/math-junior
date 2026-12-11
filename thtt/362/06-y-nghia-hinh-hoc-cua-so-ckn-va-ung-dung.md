---
layout: thtt_article
title: "Ý nghĩa hình học của số C_n^k và ứng dụng"
slug: "06-y-nghia-hinh-hoc-cua-so-ckn-va-ung-dung"
section: "Phương pháp giải toán"
author: "Đỗ Thanh Hân (GV THPT chuyên Bạc Liêu)"
issue: 362
month: "08"
year: 2007
magazine_pages: "7–9"
pages: "7–9"
lang: vi
permalink: /thtt/362/06-y-nghia-hinh-hoc-cua-so-ckn-va-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/photos/banner-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Không ít các bài toán đại số, khi giải bằng phương pháp hình học, lời giải trở nên gọn và đẹp hơn. Bài viết này giới thiệu ý nghĩa hình học của số $C_n^k$ và một số bài toán áp dụng, giúp các bạn thêm một công cụ hữu ích khi giải toán tổ hợp.

### I. Ý nghĩa hình học của số $C_{k+n}^k$

Trong mặt phẳng tọa độ $Oxy$, xét điểm $A(k; n)$ (h. 1). Ta gọi *đường đi ngắn nhất* từ $O(0; 0)$ đến $A(k; n)$ là đường đi tuân theo quy tắc: chỉ di chuyển theo hướng dương của các trục tọa độ và chỉ được đổi hướng tại các điểm có tọa độ nguyên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/figures/ckn-hinh-1.svg' | relative_url }}" alt="Hình 1 — Đường đi ngắn nhất từ O(0; 0) đến A(k; n)">
  <figcaption>Hình 1</figcaption>
</figure>

**Mệnh đề.** *Số đường đi ngắn nhất từ $O(0; 0)$ đến $A(k; n)$ là $C_{k+n}^k$.*

*Chứng minh.* Mỗi đường đi ngắn nhất từ $O(0; 0)$ đến $A(k; n)$ gồm $k + n$ đoạn đơn vị, trong đó có $k$ đoạn ngang và $n$ đoạn dọc. Các đường đi chỉ khác nhau ở thứ tự xuất hiện của các đoạn ngang và đoạn dọc. Vì vậy số đường đi ngắn nhất bằng số cách chọn $k$ đoạn ngang trong tổng số $k + n$ đoạn, tức là $C_{k+n}^k$ (đpcm).

*Chú ý:* Chọn $n$ đoạn dọc thay vì $k$ đoạn ngang cho ta đẳng thức quen thuộc $C_{k+n}^k = C_{k+n}^n$.

- **Hệ quả 1.** Số đường đi ngắn nhất từ $I(p; q)$ đến $A(k; n)$ là $C_{(k-p)+(n-q)}^{k-p} = C_{(k-p)+(n-q)}^{n-q}$ (với $0 \le p \le k, \, 0 \le q \le n; \, p, q, k, n \in \mathbb{N}$).
- **Hệ quả 2.** Số đường đi ngắn nhất từ $O(0; 0)$ đến $A(k; n)$ đi qua $I(p; q)$ bằng $C_{p+q}^p \cdot C_{(k-p)+(n-q)}^{k-p}$.

### II. Một số bài toán áp dụng

#### Thí dụ 1

*Chứng minh rằng nếu $k, n \in \mathbb{N}, \, 1 \le k \le n$ thì $C_n^k = C_{n-1}^{k-1} + C_{n-1}^k$ (Quy tắc Pascal).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/figures/ckn-hinh-2.svg' | relative_url }}" alt="Hình 2 — Chứng minh quy tắc Pascal">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Số đường đi ngắn nhất từ $O(0; 0)$ đến $A(k; n - k)$ là $C_{k+(n-k)}^k = C_n^k$. Ta chia các đường đi đó thành hai lớp rời nhau (h. 2):
- Lớp thứ nhất đi qua $A_1(k; n - k - 1)$: có $C_{k+(n-k-1)}^k = C_{n-1}^k$ đường đi.
- Lớp thứ hai đi qua $A_2(k - 1; n - k)$: có $C_{(k-1)+(n-k)}^{k-1} = C_{n-1}^{k-1}$ đường đi.

Theo quy tắc cộng, ta suy ra $C_n^k = C_{n-1}^{k-1} + C_{n-1}^k$ (đpcm). $\square$

#### Thí dụ 2

*Chứng minh rằng $C_n^k = C_{n-1}^{k-1} + C_{n-2}^{k-1} + \dots + C_{k-1}^{k-1}$ (với $1 \le k \le n$).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/figures/ckn-hinh-3.svg' | relative_url }}" alt="Hình 3 — Phân hoạch theo đường thẳng x = 1/2">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Số đường đi ngắn nhất từ $O(0; 0)$ đến $A(k; n - k)$ là $C_n^k$. Ta chia các đường đi thành $n - k + 1$ lớp rời nhau: lớp thứ $i$ ($i = 0, 1, 2, \dots, n - k$) gồm các đường đi cắt đường thẳng $x = \dfrac{1}{2}$ tại điểm $\left(\dfrac{1}{2}; i\right)$ (h. 3).

Số đường đi của lớp thứ $i$ bằng số đường đi từ $(1; i)$ đến $(k; n - k)$, tức là $C_{(k-1)+(n-k-i)}^{k-1} = C_{n-i-1}^{k-1}$. Theo quy tắc cộng suy ra $C_n^k = \displaystyle\sum_{i=0}^{n-k} C_{n-i-1}^{k-1}$ (đpcm). $\square$

#### Thí dụ 3

*Chứng minh rằng $(C_n^0)^2 + (C_n^1)^2 + \dots + (C_n^n)^2 = C_{2n}^n$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/figures/ckn-hinh-4.svg' | relative_url }}" alt="Hình 4 — Phân hoạch theo đường chéo phụ qua A_i(i; n-i)">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Số đường đi ngắn nhất từ $O(0; 0)$ đến $B(n; n)$ là $C_{n+n}^n = C_{2n}^n$. Ta chia tập đường đi thành $n + 1$ lớp rời nhau: lớp thứ $i$ ($i = 0, 1, \dots, n$) gồm các đường đi qua $A_i(i; n - i)$ (h. 4).

Số đường đi của lớp thứ $i$ là $C_{i+(n-i)}^i \cdot C_{(n-i)+i}^{n-i} = C_n^i \cdot C_n^{n-i} = (C_n^i)^2$. Theo quy tắc cộng suy ra $C_{2n}^n = \displaystyle\sum_{i=0}^n (C_n^i)^2$ (đpcm). $\square$

#### Thí dụ 4 *(Bài thi chọn Đội tuyển Việt Nam – 2003)*

*Cho các số nguyên dương $m, n, p, q$ với $p < m, \, q < n$. Trên mặt phẳng tọa độ lấy bốn điểm $A(0; 0)$, $B(p; 0)$, $C(m; q)$, $D(m; n)$. Xét các đường đi $f$ ngắn nhất từ $A$ đến $D$ và các đường đi $g$ ngắn nhất từ $B$ đến $C$. Gọi $S$ là số cặp đường đi $(f; g)$ mà $f$ và $g$ không có điểm chung. Chứng minh rằng*

$$S = C_{m+n}^n \cdot C_{m+q-p}^q - C_{m+q}^q \cdot C_{m+n-p}^n.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/362/figures/ckn-hinh-5.svg' | relative_url }}" alt="Hình 5 — Giao điểm K(i; j) của hai đường đi lưới">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** Số cặp đường đi $(f; g)$ tùy ý là

$$M = C_{m+n}^n \cdot C_{q+m-p}^q = C_{m+n}^n \cdot C_{m+q-p}^q \qquad (1)$$

Gọi $U$ là số cặp đường đi $(f'; g')$ với $f'$ là đường đi ngắn nhất từ $A$ đến $C$, $g'$ là đường đi ngắn nhất từ $B$ đến $D$ (h. 5). Số cặp $(f'; g')$ tùy ý là

$$U = C_{q+m}^q \cdot C_{n+m-p}^n = C_{m+q}^q \cdot C_{m+n-p}^n \qquad (2)$$

Vì $f'$ và $g'$ luôn có ít nhất một điểm chung $K(i; j)$ với $p \le i \le m$ và $0 \le j \le q$, bằng cách xét điểm chung đầu tiên (hoặc cuối cùng) $K$ rồi hoán đổi phần đuôi đường đi sau $K$, ta thiết lập được song ánh giữa tập các cặp $(f'; g')$ và tập các cặp $(f; g)$ có ít nhất một điểm chung. Nói cách khác, với mỗi $K(i; j)$, số cách ghép phần trước và sau $K$ cho $U$ và cho $T$ (số cặp $(f; g)$ có điểm chung) đều bằng nhau:

$$C_{j+i}^i \cdot C_{(q-j)+(m-i)}^{q-j} \cdot C_{j+(i-p)}^j \cdot C_{(n-j)+(m-i)}^{n-j} = C_{j+i}^i \cdot C_{(n-j)+(m-i)}^{n-j} \cdot C_{j+(i-p)}^j \cdot C_{(q-j)+(m-i)}^{q-j}.$$

Từ đó $T = U$. Vậy $S = M - U = C_{m+n}^n \cdot C_{m+q-p}^q - C_{m+q}^q \cdot C_{m+n-p}^n$ (đpcm). $\square$

### Bài tập áp dụng

Chứng minh rằng:

1) $C_n^m C_k^0 + C_{n-1}^{m-1} C_{k+1}^1 + \dots + C_{n-m}^0 C_{k+m}^m = C_{n+k+1}^m$.
2) $C_n^0 C_m^k + C_n^1 C_m^{k-1} + \dots + C_n^k C_m^0 = C_{m+n}^k$.
