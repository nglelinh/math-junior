---
layout: thtt_article
title: "Một phương pháp đánh giá tổng các phân thức"
slug: "07-mot-phuong-phap-danh-gia-tong-cac-phan-thuc"
section: "Dành cho Trung học cơ sở"
author: "Ngô Văn Thái (Trường PTTH bán công huyện Quỳnh Phụ, Thái Bình)"
issue: 270
month: "12"
year: 1999
magazine_pages: "6"
pages: "6"
lang: vi
permalink: /thtt/270/07-mot-phuong-phap-danh-gia-tong-cac-phan-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/270/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Có nhiều bất đẳng thức đòi hỏi phải đánh giá tổng các phân thức với các số hạng hoán vị vòng quanh, trong đó có *bất đẳng thức Nesbit mở rộng*: Cho $x_1, x_2, \dots, x_n$ ($x_i > 0\; \forall i$, $n \in \mathbb{N}, n \ge 3$) thì:
$$\frac{a_1}{a_2 + a_3} + \frac{a_2}{a_3 + a_4} + \dots + \frac{a_{n-1}}{a_n + a_1} + \frac{a_n}{a_1 + a_2} \ge \frac{n}{2} \qquad (*)$$

Bất đẳng thức $(*)$ trong trường hợp tổng quát là *không đúng* với mọi $n \ge 26$. Trên tạp chí THVTT cũng đã đăng lời giải cho trường hợp $n = 3, 4, 5, 6$. Sau đây là cách chứng minh cho trường hợp $n = 3, 4$ khá gọn dành cho các bạn THCS. Trong cách chứng minh dưới đây phải sử dụng đến bất đẳng thức Côsi của ba số không âm (chứng minh dành cho các bạn):

> "Cho $3$ số không âm $X_1, X_2, X_3$ thì $X_1 + X_2 + X_3 \ge 3\sqrt[3]{X_1 \cdot X_2 \cdot X_3}$."

Ta chứng minh bất đẳng thức $(*)$ với $n = 3$ và $n = 4$.

### 1) Cho $3$ số dương $a_1, a_2, a_3$ thì
$$M = \frac{a_1}{a_2 + a_3} + \frac{a_2}{a_3 + a_1} + \frac{a_3}{a_1 + a_2} \ge \frac{3}{2}.$$

**Lời giải.** Đặt:
$$P = \frac{a_2}{a_2 + a_3} + \frac{a_3}{a_3 + a_1} + \frac{a_1}{a_1 + a_2}, \qquad Q = \frac{a_3}{a_2 + a_3} + \frac{a_1}{a_3 + a_1} + \frac{a_2}{a_1 + a_2}.$$

Dễ thấy $P + Q = 3$, và:
$$M + P = \frac{a_1 + a_2}{a_2 + a_3} + \frac{a_2 + a_3}{a_3 + a_1} + \frac{a_3 + a_1}{a_1 + a_2},$$
$$M + Q = \frac{a_1 + a_3}{a_2 + a_3} + \frac{a_2 + a_1}{a_3 + a_1} + \frac{a_3 + a_2}{a_1 + a_2}.$$

Theo bất đẳng thức Côsi ta được $M + P \ge 3$; $M + Q \ge 3$.

Suy ra $2M + P + Q \ge 6 \Rightarrow 2M \ge 3 \Rightarrow M \ge \dfrac{3}{2}$.

Đẳng thức xảy ra khi và chỉ khi $a_1 = a_2 = a_3 > 0$.

### 2) Cho $4$ số dương $a_1, a_2, a_3, a_4$ thì
$$M = \frac{a_1}{a_2 + a_3} + \frac{a_2}{a_3 + a_4} + \frac{a_3}{a_4 + a_1} + \frac{a_4}{a_1 + a_2} \ge 2.$$

**Lời giải.** Đặt
$$P = \left(\frac{1}{a_2 + a_3} - \frac{1}{a_3 + a_4} + \frac{1}{a_4 + a_1} - \frac{1}{a_1 + a_2}\right).$$

Ta có:
$$M = \left(\frac{a_1 + a_2}{a_3 + a_4} + \frac{a_3 + a_4}{a_4 + a_1} + \frac{a_4 + a_1}{a_1 + a_2}\right) - 1 + a_1 \cdot P,$$
$$M = \left(\frac{a_1 + a_2}{a_2 + a_3} + \frac{a_2 + a_3}{a_4 + a_1} + \frac{a_4 + a_1}{a_1 + a_2}\right) - 1 - a_2 \cdot P.$$

Áp dụng bất đẳng thức Côsi của $3$ số dương trong từng ngoặc đơn ta suy ra:
$$M \ge 3 - 1 + a_1 \cdot P = 2 + a_1 \cdot P \qquad (2)$$
$$M \ge 3 - 1 - a_2 \cdot P = 2 - a_2 \cdot P \qquad (3)$$

Nếu $P \ge 0$ theo $(2)$ ta được $M \ge 2$.  
Nếu $P < 0$ theo $(3)$ ta được $M > 2$.  
Tóm lại $M \ge 2$.

Đẳng thức xảy ra khi và chỉ khi $a_1 = a_2 = a_3 = a_4 > 0$. Bất đẳng thức đã được chứng minh.

---

Với phương pháp đã trình bày ở trên, các bạn sẽ giải quyết được một cách ngắn gọn $3$ bài toán sau đây:

**Bài 1.** Cho $6$ số dương $x_1, x_2, x_3, x_4, x_5, x_6$ sao cho trong $6$ tổng sau $(x_1 + x_2)$, $(x_2 + x_3)$, $(x_3 + x_4)$, $(x_4 + x_5)$, $(x_5 + x_6)$, $(x_6 + x_1)$ có $(x_1 + x_2)$ nhỏ nhất, $(x_2 + x_3)$ lớn nhất. Chứng minh rằng:
$$\frac{x_1}{x_2 + x_3} + \frac{x_2}{x_3 + x_4} + \frac{x_3}{x_4 + x_5} + \frac{x_4}{x_5 + x_6} + \frac{x_5}{x_6 + x_1} + \frac{x_6}{x_1 + x_2} \ge 3.$$

**Bài 2.** Cho $x_i > 0$ ($\forall i$, $n \in \mathbb{N}, n \ge 3$). Đặt:
$$M = \frac{x_1}{x_2 + x_3} + \frac{x_2}{x_3 + x_4} + \dots + \frac{x_{n-1}}{x_n + x_1} + \frac{x_n}{x_1 + x_2},$$
$$N = \frac{x_2 x_3}{x_1(x_2 + x_3)} + \frac{x_3 x_4}{x_2(x_3 + x_4)} + \dots + \frac{x_n x_1}{x_{n-1}(x_n + x_1)} + \frac{x_1 x_2}{x_n(x_1 + x_2)}.$$
Chứng minh rằng $\max(M, N) \ge \dfrac{n}{2}$.

**Bài 3.** Cho $x_i > 0$ ($\forall i$, $n \in \mathbb{N}, n \ge 3$). Chứng minh rằng:
$$\frac{x_1}{x_2 + x_3} + \frac{x_2}{x_3 + x_4} + \dots + \frac{x_n}{x_1 + x_2} \ge \frac{3n}{4} - \frac{1}{4}\left(\frac{x_2}{x_1} + \frac{x_3}{x_2} + \dots + \frac{x_n}{x_{n-1}} + \frac{x_1}{x_n}\right).$$

Mong các bạn tiếp tục trao đổi.
