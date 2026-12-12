---
layout: thtt_article
title: "Tiếng Anh qua các bài toán – Bài số 126 – Bài dịch số 124"
slug: "tieng-anh-qua-cac-bai-toan-126"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan – Như Hoàng"
issue: 585
month: 3
year: 2026
magazine_pages: "43"
pages: "43"
lang: vi
permalink: /thtt/585/tieng-anh-qua-cac-bai-toan-126/
---

## Bài số 126

**PROBLEM.** *Given two sequences $$a_1, \dots, a_n$$ and $$b_1, \dots, b_n$$. Let*

$$B_1 = b_1, \quad B_2 = b_1 + b_2, \quad \dots, \quad B_n = b_1 + b_2 + \dots + b_n.$$

*Prove that*

$$a_1 b_1 + \dots + a_n b_n = (a_1 - a_2)B_1 + (a_2 - a_3)B_2 + \dots + (a_{n-1} - a_n)B_{n-1} + a_n B_n.$$

**Solution.** We expand and regroup the right hand side from the end. For example,

$$(a_{n-1} - a_n)B_{n-1} + a_n B_n = a_{n-1} B_{n-1} + a_n(B_n - B_{n-1}) = a_{n-1} B_{n-1} + a_n b_n.$$

Then, we continue in the same way to get the equality:

$$(a_{n-2} - a_{n-1})B_{n-2} + a_{n-1} B_{n-1} + a_n b_n = a_{n-2} B_{n-2} + a_{n-1}(B_{n-1} - B_{n-2}) + a_n b_n = a_{n-2} B_{n-2} + a_{n-1} b_{n-1} + a_n b_n.$$

Keep doing like that, we can transform the right hand side into the left hand side.

*Remark:* The above identity is usually called the Abel transformation which plays a key role in proving some inequalities.

### Từ vựng / Kí hiệu

- **expand**: khai triển
- **regroup**: nhóm lại
- **equality**: đẳng thức
- **transform**: biến đổi

*Nguyễn Phú Hoàng Lan (University of Education, VNU, Hanoi)*

---

## Bài dịch số 124

**BÀI TOÁN.** *Một học viên nghiên cứu đã cân các quả trứng thằn lằn (tính bằng gram) và ghi lại các kết quả. Biểu đồ hộp dưới đây tóm tắt các kết quả đó, trong đó $$L$$ và $$U$$ lần lượt là tứ phân vị dưới và tứ phân vị trên.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/585/figures/art08-fig01.svg' | relative_url }}" alt="Biểu đồ hộp tóm tắt khối lượng trứng thằn lằn — Bài dịch số 124">
</figure>

*Khoảng biến thiên tứ phân vị ($$\text{IQR}$$) là $$20\text{ gram}$$ và không có giá trị ngoại lai trong các kết quả. Hãy tìm giá trị nhỏ nhất có thể có của $$U$$.*

**Lời giải.** Vì không có các giá trị ngoại lai, ta có:

$$75 \le U + 1{,}5\,\text{IQR}, \quad \text{ở đó } \text{IQR} = U - L.$$

Vì vậy trong trường hợp này ta có: $$75 \le U + 1{,}5 \times 20 = U + 30$$.

Vì vậy $$U \ge 45$$ và giá trị nhỏ nhất của $$U$$ là $45$.

*Ghi chú:* Bài toán này được trích từ đề thi Toán của chương trình International Baccalaureate.

*Nhận xét:* Hoan nghênh bạn Dương Trường Giang (11 Toán 1, THPT chuyên Hưng Yên) và bạn Nguyễn Hùng Cường (phường An Nhơn, Gia Lai) đã có bài dịch tốt. — **Như Hoàng (Hà Nội)**
