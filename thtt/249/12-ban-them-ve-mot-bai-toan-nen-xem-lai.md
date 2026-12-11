---
layout: thtt_article
title: "Bàn thêm về \"Một bài toán nên xem lại\""
slug: "12-ban-them-ve-mot-bai-toan-nen-xem-lai"
section: "Diễn đàn dạy và học toán"
author: "Trần Văn Minh (PTTH Nguyễn Hữu Cầu, Hóc Môn, Tp Hồ Chí Minh)"
issue: 249
month: "03"
year: 1998
magazine_pages: "22"
pages: "22"
lang: vi
permalink: /thtt/249/12-ban-them-ve-mot-bai-toan-nen-xem-lai/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/249/photos/dien-dan-day-va-hoc-toan.webp' | relative_url }}" alt="Diễn đàn dạy và học toán — THTT Số 249">
</figure>

*Sau khi đăng bài "Một bài toán nên xem lại" của tác giả Đoàn Mai (10/1997) tòa soạn nhận được 2 ý kiến cùng một nội dung trao đổi của các bạn Vũ Trọng Trí (K36-ĐHSP Vinh) và Trần Văn Minh (PTTH Nguyễn Hữu Cầu, Hóc Môn, Tp Hồ Chí Minh). Dưới đây là ý kiến của bạn Trần Văn Minh.*

Nhân đọc bài "Một bài toán nên xem lại" (Mục "Ống kính cải cách dạy và học toán" — Số 10/1997) của Đoàn Mai - Hà Nội, tôi xin nêu thêm một cách phát biểu bài toán về chùm đường thẳng và cách chứng minh tổng quát nhằm giúp học sinh và đồng nghiệp có thêm tư liệu tham khảo.

**Định lí.** *Nếu 2 đường thẳng $(\Delta_1): A_1 x + B_1 y + C_1 = 0$ và $(\Delta_2): A_2 x + B_2 y + C_2 = 0$ cắt nhau tại $I$ thì phương trình của đường thẳng $(D)$ bất kì qua $I$ có dạng:*
$$m(A_1 x + B_1 y + C_1) + n(A_2 x + B_2 y + C_2) = 0 \quad (\text{trong đó } m^2 + n^2 > 0). \qquad (1)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/249/figures/fig-12-chum-duong-thang.svg' | relative_url }}" alt="Hình vẽ chùm đường thẳng qua giao điểm I của hai đường thẳng Δ1 và Δ2">
  <figcaption>Hình vẽ chứng minh phương trình chùm đường thẳng</figcaption>
</figure>

**Chứng minh.** Giả sử $I(x_0, y_0)$. Vì $I \in (\Delta_1) \cap (\Delta_2)$ nên:
$$\begin{cases} A_1 x_0 + B_1 y_0 + C_1 = 0 \\ A_2 x_0 + B_2 y_0 + C_2 = 0 \end{cases} \Rightarrow \begin{cases} C_1 = -(A_1 x_0 + B_1 y_0) \\ C_2 = -(A_2 x_0 + B_2 y_0). \end{cases} \qquad (*)$$
Tọa độ véctơ chỉ phương của $(\Delta_1)$ và $(\Delta_2)$ lần lượt là:
$$\vec{V}_1 = (-B_1, A_1),\qquad \vec{V}_2 = (-B_2, A_2).$$
Gọi $\vec{V}$ là véctơ chỉ phương của $(D)$. Theo định lí về véctơ phụ thuộc tuyến tính suy ra:
$$\vec{V} = m\vec{V}_1 + n\vec{V}_2 = (-mB_1 - nB_2;\; mA_1 + nA_2) \quad (\text{với } m^2 + n^2 > 0).$$
Phương trình của đường thẳng $(D)$ (qua $I$ và có véctơ chỉ phương $\vec{V}$) là:
$$(mA_1 + nA_2)(x - x_0) + (mB_1 + nB_2)(y - y_0) = 0$$
$$\Leftrightarrow (m(A_1 x + B_1 y) + n(A_2 x + B_2 y)) - m(A_1 x_0 + B_1 y_0) - n(A_2 x_0 + B_2 y_0) = 0$$
$$\Leftrightarrow m(A_1 x + B_1 y + C_1) + n(A_2 x + B_2 y + C_2) = 0 \quad (\text{áp dụng } (*)) \quad (\text{đpcm}).$$

**Trường hợp đặc biệt:** Ở phương trình (1), nếu $m = 0$ thì $n \ne 0$ và $(D) \equiv (\Delta_2)$. Do đó, nếu $(D) \ne (\Delta_2)$ thì $m \ne 0$. Khi đó (1) có thể viết:
$$A_1 x + B_1 y + C_1 + \frac{n}{m}(A_2 x + B_2 y + C_2) = 0$$
hay:
$$A_1 x + B_1 y + C_1 + \lambda(A_2 x + B_2 y + C_2) = 0. \qquad (2)$$

**Nhận xét.**
1) Phương trình (1) là phương trình đường thẳng bất kì qua $I$, kể cả $(\Delta_1)$ và $(\Delta_2)$; trong khi đó, phương trình (2) không thể nào là phương trình của $(\Delta_2)$.
2) Phương pháp chứng minh trên đây có thể vận dụng "nguyên si" để chứng minh phương trình của chùm mặt phẳng rất tốt.
