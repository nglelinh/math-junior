---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay – Bài 37 (APMO 1991) & Bài 39"
issue: 508
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Ngô Văn Thái"
pages: "46"
permalink: /thtt/508/du-lich-the-gioi-qua-cac-bai-toan-hay-bai-37/
---

<figure class="thtt-fig thtt-header">
  <img src="{{ '/public/thtt/508/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay" />
</figure>

## Lời giải Bài 37 (APMO 1991)

*(Đề bài đăng trong mục bài tập đề nghị ở TH&TT số 506, tháng 8/2019.)*

**Bài 37 (APMO 1991).** Cho các số thực dương $a_i, b_i > 0$ ($\forall i = \overline{1, n}$) thỏa mãn $\sum_{i=1}^n a_i = \sum_{i=1}^n b_i$. Chứng minh rằng:
$$\sum_{i=1}^n \frac{a_i^2}{a_i + b_i} \ge \frac{1}{2}\sum_{i=1}^n a_i.$$

**Cách 1.** Đặt $P = \sum_{i=1}^n \frac{a_i^2}{a_i + b_i}$ và $Q = \sum_{i=1}^n \frac{a_i b_i}{a_i + b_i}$. Dễ thấy:
$$P + Q = \sum_{i=1}^n \frac{a_i^2 + a_i b_i}{a_i + b_i} = \sum_{i=1}^n a_i. \tag{1}$$
Sử dụng bất đẳng thức $a_i b_i \le \left(\frac{a_i + b_i}{2}\right)^2$ với mọi $i = \overline{1, n}$ (2), ta có:
$$Q = \sum_{i=1}^n \frac{a_i b_i}{a_i + b_i} \le \sum_{i=1}^n \frac{(a_i + b_i)^2}{4(a_i + b_i)} = \frac{1}{4}\left(\sum_{i=1}^n a_i + \sum_{i=1}^n b_i\right) = \frac{1}{2}\sum_{i=1}^n a_i. \tag{3}$$
Từ $(1)$ và $(3)$ suy ra $\sum_{i=1}^n \frac{a_i^2}{a_i + b_i} \ge \frac{1}{2}\sum_{i=1}^n a_i$. Đẳng thức xảy ra khi và chỉ khi $a_i = b_i, \forall i = \overline{1, n}$.

**Cách 2.** Biến đổi từng số hạng rồi áp dụng bất đẳng thức $(2)$:
$$\frac{a_i^2}{a_i + b_i} = a_i - \frac{a_i b_i}{a_i + b_i} \ge a_i - \frac{(a_i + b_i)^2}{4(a_i + b_i)} = \frac{3a_i - b_i}{4}, \quad \forall i = \overline{1, n}.$$
Cộng theo $i$ từ $1$ đến $n$:
$$\sum_{i=1}^n \frac{a_i^2}{a_i + b_i} \ge \frac{1}{4}\left(3\sum_{i=1}^n a_i - \sum_{i=1}^n b_i\right) = \frac{1}{2}\sum_{i=1}^n a_i.$$

**Cách 3.** Áp dụng trực tiếp bất đẳng thức Cauchy–Schwarz dạng cộng mẫu:
$$\sum_{i=1}^n \frac{a_i^2}{a_i + b_i} \ge \frac{\left(\sum_{i=1}^n a_i\right)^2}{\sum_{i=1}^n (a_i + b_i)} = \frac{\left(\sum_{i=1}^n a_i\right)^2}{2\sum_{i=1}^n a_i} = \frac{1}{2}\sum_{i=1}^n a_i.$$

**Cách 4.** Nhận xét rằng:
$$\sum_{i=1}^n \frac{a_i^2}{a_i + b_i} - \sum_{i=1}^n \frac{b_i^2}{a_i + b_i} = \sum_{i=1}^n \frac{a_i^2 - b_i^2}{a_i + b_i} = \sum_{i=1}^n (a_i - b_i) = 0.$$
Do đó $\sum_{i=1}^n \frac{a_i^2}{a_i + b_i} = \sum_{i=1}^n \frac{b_i^2}{a_i + b_i}$. Suy ra:
$$2\sum_{i=1}^n \frac{a_i^2}{a_i + b_i} = \sum_{i=1}^n \frac{a_i^2 + b_i^2}{a_i + b_i} \ge \sum_{i=1}^n \frac{(a_i + b_i)^2}{2(a_i + b_i)} = \frac{1}{2}\sum_{i=1}^n (a_i + b_i) = \sum_{i=1}^n a_i,$$
nhờ bất đẳng thức $a_i^2 + b_i^2 \ge \frac{(a_i + b_i)^2}{2}$. Vậy $\sum_{i=1}^n \frac{a_i^2}{a_i + b_i} \ge \frac{1}{2}\sum_{i=1}^n a_i$.

*Nhận xét.* Cách 2 là đáp án của kỳ thi, Cách 3 được sưu tầm, còn Cách 1 và Cách 4 là của bạn Ngô Văn Thái (GV THPT Phạm Quang Thẩm, Thái Bình). — *Như Hoàng (Hà Nội)*

## Bài tập đề nghị

*(Gửi lời giải về Tòa soạn TH&TT trước ngày 30/11/2019.)*

**Bài 39.** Cho các số dương $a, b, c$ thỏa mãn $abc = 8$. Chứng minh rằng:
$$\frac{a^2}{\sqrt{(1 + a^3)(1 + b^3)}} + \frac{b^2}{\sqrt{(1 + b^3)(1 + c^3)}} + \frac{c^2}{\sqrt{(1 + c^3)(1 + a^3)}} \ge \frac{4}{3}.$$

*Ngô Văn Thái (GV THPT Phạm Quang Thẩm, Vũ Thư, Thái Bình)*
