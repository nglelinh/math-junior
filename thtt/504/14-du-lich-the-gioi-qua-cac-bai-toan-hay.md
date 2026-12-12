---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài 33 & Bài 35)"
slug: du-lich-the-gioi-qua-cac-bai-toan-hay
section: Du lịch thế giới qua các bài toán hay
author: Như Hoàng (Hà Nội) & Hoàng Lê Nhật Tùng
issue: 504
month: "06"
year: 2019
magazine_pages: "46"
pages: [48]
lang: vi
permalink: /thtt/504/du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/504/photos/header-du-lich.webp' | relative_url }}" alt="Tiêu đề mục Du lịch thế giới qua các bài toán hay">
</figure>

Dưới đây là lời giải bài toán được đưa ra trong phần bài tập đề nghị ở TH&TT số 502, T4.2019.

## Giải Bài 33 (*Pi in the Sky*, 12.2005)

**Đề bài.** Tìm giá trị lớn nhất của biểu thức
$$A = \frac{1}{m + n + 1} - \frac{1}{(m + 1)(n + 1)},$$
trong đó $m, n$ là các số nguyên dương.

**Lời giải.** Theo bất đẳng thức Cauchy, ta có:
$$(m + 1)(n + 1) \le \frac{(m + n + 2)^2}{4}, \quad \text{suy ra } \frac{1}{(m + 1)(n + 1)} \ge \frac{4}{(m + n + 2)^2}.$$
Do đó:
$$A = A_{m,n} = \frac{1}{m + n + 1} - \frac{1}{(m + 1)(n + 1)} \le \frac{1}{m + n + 1} - \frac{4}{(m + n + 2)^2}.$$
Đẳng thức xảy ra $\Leftrightarrow m = n$.

Đặt $k = m + n + 2$. Khi đó có thể kiểm tra rằng $f(k) = \dfrac{1}{k - 1} - \dfrac{4}{k^2}$ là hàm số giảm với $k \ge 6$, hay với $m + n \ge 4$.

Chú ý rằng: $A_{1,1} = A_{1,2} = A_{2,1} = \dfrac{1}{12} = 0{,}08(3)$; $A_{3,1} = A_{1,3} = 0{,}075$; $A_{2,2} = \dfrac{4}{45} = 0{,}0(8) \Rightarrow A_{m,n} \le \dfrac{4}{45}$ với $\forall m, n \in \mathbb{N}^*$.

Vậy $\max_{m,n \in \mathbb{N}^*} A_{m,n} = \dfrac{4}{45}$.

*Nhận xét.* Bài toán đơn giản nhưng hay. Có hai bạn làm đúng bài này, đó là các bạn: *Hà Trọng Tài*, 10T6, THPT chuyên Bình Long, Bình Phước; *Hoàng Tùng*, 12T, THPT chuyên KHTN, ĐHQG Hà Nội, Hà Nội.

*NHƯ HOÀNG (Hà Nội)*

## Bài tập đề nghị

*Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 30.7.2019.*

**Bài 35.** Cho $a_2, a_3, \dots, a_n$ là $n - 1$ số thực dương thỏa mãn $a_2 a_3 \cdots a_n = 1$. Chứng minh rằng:
$$(1 + a_2)^2 (1 + a_3)^3 \cdots (1 + a_n)^n > n^n.$$

*HOÀNG LÊ NHẬT TÙNG (SV K61, ngành SP Toán, ĐHQG Hà Nội)*
