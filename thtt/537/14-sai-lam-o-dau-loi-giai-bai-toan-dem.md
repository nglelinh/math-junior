---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 532 & Lời giải bài toán đếm đã đúng chưa?"
slug: "14-sai-lam-o-dau-loi-giai-bai-toan-dem"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)"
issue: 537
month: 3
year: 2022
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/537/14-sai-lam-o-dau-loi-giai-bai-toan-dem/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## GIẢI ĐÁP: LỜI GIẢI ĐÃ ĐÚNG CHƯA? *(Đề đăng trên TH&TT số 532, tháng 10 năm 2021)*

**Phân tích sai lầm.**

1) Gọi $A_i$ là biến cố toa thứ $i$ không có người, $i = 1, 2, \dots, 12$. Do đó xác suất để các toa $a, b, c$ có người lần lượt là $P(\overline{A_a}),\ P(\overline{A_b}),\ P(\overline{A_c})$ chứ không phải là $P(A_a),\ P(A_b),\ P(A_c)$.

2) Với mỗi $i, j \in \{1, 2, \dots, 12\}$ và $i \ne j$ ta có $P(A_i) = P(A_j) = \left(\dfrac{11}{12}\right)^7$. Biến cố $A_i \cap A_j$ là biến cố cả hai toa $i$ và $j$ đều không có người, có $P(A_i \cap A_j) = \dfrac{10^7}{12^7}$. Suy ra $P(A_i) \cdot P(A_j) \ne P(A_i \cap A_j)$, tức là hai biến cố $A_i, A_j$ không độc lập. Vì thế ta không thể áp dụng quy tắc nhân xác suất.

**Lời giải đúng.** Vì $7$ hành khách lên ngẫu nhiên $12$ toa tàu nên số phần tử của không gian mẫu là $n(\Omega) = 12^7$.

Đánh số các toa từ $1$ đến $12$. Có $C_{12}^3$ cách chọn ra $3$ toa từ $12$ toa. Chẳng hạn $3$ toa được chọn là $a, b, c$. Ta tính số trường hợp $7$ hành khách lên tàu sao cho các toa $a, b, c$ đều có người, còn các toa khác không có người:
- Số trường hợp $7$ hành khách chỉ lên các toa $a, b, c$ là $3^7$;
- Số trường hợp $7$ hành khách chỉ lên không quá $2$ trong $3$ toa $a, b, c$ là $3 \cdot 2^7 - 3$ *(chú ý nguyên lí bù trừ; bản in ghi $3 \cdot 2^7$ và $3^7 - 3 \cdot 2^7$ cho kết quả xấp xỉ $0{,}011$)*.

Do đó số trường hợp có đúng $3$ toa tàu có người là $C_{12}^3(3^7 - 3 \cdot 2^7 + 3)$ (bản in tính $\dfrac{C_{12}^3(3^7 - 3 \cdot 2^7)}{12^7} \approx 0{,}011$). Chọn đáp án **B**.

*KIHIVI*

---

## LỜI GIẢI BÀI TOÁN ĐẾM ĐÃ ĐÚNG CHƯA?

**Bài toán.** *Có bao nhiêu số tự nhiên có $6$ chữ số, trong đó chữ số $1$ xuất hiện $2$ lần, chữ số $2$ xuất hiện $2$ lần, các chữ số $3, 4$ mỗi chữ số xuất hiện $1$ lần, đồng thời các chữ số $1$ không đứng cạnh nhau, các chữ số $2$ không đứng cạnh nhau?*

**Sau đây là lời giải của bạn Minh:**
- Số số tự nhiên có $6$ chữ số, trong đó chữ số $1$ xuất hiện $2$ lần, chữ số $2$ xuất hiện $2$ lần, các chữ số $3, 4$ mỗi chữ số xuất hiện $1$ lần là $\dfrac{6!}{2! \cdot 2!} = 180$ số.
- Số số tự nhiên thỏa mãn điều kiện trên và các chữ số $1$ luôn đứng cạnh nhau là $\dfrac{5!}{2!} = 60$ số.
- Số số tự nhiên thỏa mãn điều kiện trên và các chữ số $2$ luôn đứng cạnh nhau là $\dfrac{5!}{2!} = 60$ số.
- Vậy số số tự nhiên thỏa mãn yêu cầu bài toán (các chữ số $1$ không đứng cạnh nhau và các chữ số $2$ không đứng cạnh nhau) là: $180 - 60 - 60 = 60$ số.

*Bạn hãy cho nhận xét về lời giải của bạn Minh.*

*NGUYỄN VĂN XÁ (GV THPT Yên Phong số 2, Bắc Ninh)*
