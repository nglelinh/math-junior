---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài toán 70 & Đề bài toán 72"
slug: "11-du-lich-the-gioi-qua-cac-bai-toan-hay-70"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu"
issue: 541
month: 7
year: 2022
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/541/11-du-lich-the-gioi-qua-cac-bai-toan-hay-70/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/541/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải bài toán 70 (AMC, 2020)

**BÀI TOÁN 70 (AMC, 2020).** *Cho dãy số nguyên không âm $a_1 < a_2 < \dots < a_k$ thỏa mãn*
$$\dfrac{2^{289} + 1}{2^{17} + 1} = 2^{a_1} + 2^{a_2} + \dots + 2^{a_k}.$$
*Giá trị của $k$ là bao nhiêu?*

**Lời giải.** Để ý rằng yêu cầu bài toán tương đương với việc xác định số chữ số khác $0$ trong biểu diễn nhị phân của số
$$\dfrac{2^{289} + 1}{2^{17} + 1} = 2^{a_1} + 2^{a_2} + \dots + 2^{a_k} \quad (1).$$

Đặt $m = 2^{17}$, khi đó ta có thể viết lại vế trái của (1) dưới dạng:
$$\dfrac{2^{289} + 1}{2^{17} + 1} = \dfrac{m^{17} + 1}{m + 1} = m^{16} - m^{15} + m^{14} - m^{13} + \dots + m^2 - m + 1.$$

Ta sẽ đánh giá từng cặp hai số hạng liên tiếp:
$$m^{16} - m^{15} = m^{15}(m - 1) = m^{15}(2^{17} - 1) = (2^{17})^{15}(2^{16} + 2^{15} + 2^{14} + \dots + 2^1 + 2^0) = 2^{17 \cdot 15 + 16} + 2^{17 \cdot 15 + 15} + \dots + 2^{17 \cdot 15 + 1} + 2^{17 \cdot 15 + 0}.$$

Bằng các phép biến đổi tương tự, ta thấy rằng mỗi hiệu $(m^{2i} - m^{2i - 1})$ đều có thể viết dưới dạng tổng $17$ lũy thừa của $2$, hơn nữa các số hạng đó đôi một phân biệt.

Lần lượt thay $i = 8, 7, 6, \dots, 1$, ta thấy rằng có thể biểu diễn $\dfrac{2^{289} + 1}{2^{17} + 1}$ dưới dạng tổng $17 \times 8 = 136$ lũy thừa đôi một phân biệt với số mũ nguyên dương của cơ số $2$.

Lưu ý rằng ta cũng cần quan tâm đến số hạng $2^0 = 1$. Như vậy, số chữ số $1$ trong biểu diễn nhị phân của $\dfrac{2^{289} + 1}{2^{17} + 1}$ hay giá trị của $k$ là:
$$136 + 1 = 137.$$

*Nhận xét.* Các bạn có lời giải đúng: Trần Thị Thanh Thư (Thừa Thiên Huế), Nguyễn Hùng Cường (Bình Định). — **Như Hoàng**

## Bài tập đề nghị — Bài toán 72

*Sau đây là bài tập đề nghị. Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 31.8.2022.*

**BÀI TOÁN 72.** *Hãy tìm số dư khi chia $1776^{1492!}$ cho $2000$.*

**Khánh Hữu (Hà Nội)**
