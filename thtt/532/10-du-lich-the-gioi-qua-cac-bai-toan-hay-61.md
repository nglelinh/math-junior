---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Bài toán 61 & Bài toán 63"
issue: 532
order: 10
section: "Du lịch thế giới qua các bài toán hay"
authors: "Như Hoàng – Khánh Hữu"
pages: "46"
permalink: /thtt/532/du-lich-the-gioi-qua-cac-bai-toan-hay-61/
---

<figure class="thtt-fig thtt-banner">
  <img src="{{ '/public/thtt/532/photos/sec-du-lich.webp' | relative_url }}" alt="Du lịch thế giới qua các bài toán hay" loading="lazy">
</figure>

## Giải Bài toán 61

**BÀI TOÁN 61.** *Một điểm trong mặt phẳng tọa độ Đề Các vuông góc được gọi là điểm hỗn hợp (mixed point) nếu một trong hai thành phần tọa độ của nó là số hữu tỷ, thành phần kia là số vô tỷ. Tìm tất cả các đa thức với hệ số thực sao cho đồ thị của đa thức đó không chứa bất kỳ điểm hỗn hợp nào.*

**Lời giải.** Xét đa thức tổng quát dạng
$$P(x) = a_n x^n + a_{n-1}x^{n-1} + \cdots + a_1 x + a_0$$
với $a_i \in \mathbb{R},\ \forall i = \overline{0, n}$ và $n \in \mathbb{N}$. Ta có các trường hợp sau đây xảy ra:

- **TH1:** $n = 0$, khi đó $P(x) = c,\ c \in \mathbb{R}$. Dễ thấy trường hợp này không thỏa mãn bài toán (chẳng hạn: với $c$ hữu tỷ thì điểm $(\sqrt{2}, c)$ thuộc đồ thị của đa thức, với $c$ vô tỷ thì điểm $(0, c)$ cũng thuộc đồ thị của đa thức).
- **TH2:** $n = 1$, khi đó $P(x) = ax + b,\ a, b \in \mathbb{R},\ a \ne 0$. Trong trường hợp này đa thức cần tìm có dạng $P(x) = ax + b,\ a, b \in \mathbb{Q},\ a \ne 0$. Thật vậy, nếu $x$ hữu tỷ thì do $a, b$ hữu tỷ nên $P(x) = ax + b$ hữu tỷ; nếu $x$ vô tỷ thì do $a, b$ hữu tỷ, $a \ne 0$ nên $P(x) = ax + b$ vô tỷ. Do đó các điểm $(x, P(x))$ không là điểm hỗn hợp và đồ thị của $P(x)$ không chứa bất cứ điểm hỗn hợp nào.
- **TH3:** $n \ge 2$, khi đó yêu cầu của bài toán là tìm đa thức bậc $n \ge 2$ sao cho $P(x)$ nhận giá trị hữu tỷ với mọi $x$ hữu tỷ và $P(x)$ nhận giá trị vô tỷ với mọi $x$ vô tỷ. Ta sẽ chứng minh không có đa thức nào thỏa mãn các điều kiện này.

  Ta có bổ đề quen thuộc sau: *Giả sử $x \in \mathbb{R},\ x \ne 0$, khi đó hệ $\{1, x, x^2, \ldots, x^n\}$ với $n \ge 2$ là độc lập tuyến tính.*

  + *Xét yêu cầu thứ nhất:* $P(x)$ nhận giá trị hữu tỷ với mọi $x$ hữu tỷ, ta cần chứng minh tất cả các hệ số của $P(x)$ là số hữu tỷ. Thật vậy, giả sử có một hệ số $a_m,\ 0 \le m \le n$ là vô tỷ. Ta có:
    $$P(1) = a_n + a_{n-1} + \cdots + a_m + \cdots + a_1 + a_0 \in \mathbb{Q},$$
    $$P(2) = 2^n a_n + 2^{n-1}a_{n-1} + \cdots + 2^m a_m + \cdots + 2a_1 + a_0 \in \mathbb{Q},$$
    $$\cdots$$
    $$P(n + 1) = (n + 1)^n a_n + \cdots + (n + 1)^m a_m + \cdots + a_0 \in \mathbb{Q}.$$
    Sử dụng hệ phương trình tuyến tính Vandermonde với các số hữu tỷ $P(1), P(2), \ldots, P(n + 1)$ ta giải được $a \cdot a_m = b$ với $a, b \in \mathbb{Q},\ a \ne 0$, vô lý. Vậy tất cả các hệ số của $P(x)$ là số hữu tỷ.
  + *Xét yêu cầu thứ hai:* Ta chứng minh không thể xảy ra với mọi $a \in \mathbb{Q}$ phương trình $P(x) = a$ (với $n \ge 2,\ a_i \in \mathbb{Q}$) luôn có ít nhất một nghiệm hữu tỷ. Thật vậy, chọn $m > 0$ là số hữu tỷ đủ lớn để tất cả các phương trình sau có nghiệm hữu tỷ $b_1, b_2, \ldots, b_{n+1}$:
    $$P(b_1) - m = 0,\quad P(b_2) - 2m = 0,\quad \ldots,\quad P(b_{n+1}) - (n + 1)m = 0.$$
    (Cách trình bày ngắn gọn hơn: chọn $q \in \mathbb{Q}$ thích hợp sao cho $P(x) = q$ có nghiệm thực $x_0 \notin \mathbb{Q}$ — tồn tại vì $P(\mathbb{R})$ chứa một khoảng mở không đếm được còn $P(\mathbb{Q})$ đếm được; bản in sử dụng lập luận khử tuyến tính trên $b_1, \ldots, b_{n+1}$ để chỉ ra vô lý.)

Vậy tất cả các đa thức cần tìm là $P(x) = ax + b$ với $a, b \in \mathbb{Q},\ a \ne 0$.

*Nhận xét (Như Hoàng):* Lời giải trên là của bạn Nguyễn Hùng Cường, xã Nhơn Mỹ, TX. An Nhơn, Bình Định. Xin hoan nghênh bạn.

## Bài tập đề nghị — Bài toán 63

**BÀI TOÁN 63.** *Tìm tất cả các cặp số nguyên dương $(x; y)$ sao cho $x^{y^2} = y^x$.*

*(Khánh Hữu – Hà Nội. Hạn gửi lời giải về Tòa soạn TH&TT trước ngày 30/11/2021.)*
