---
layout: thtt_article
title: "Toán học và đời sống: Bài toán kẹt xe"
slug: "14-toan-hoc-va-doi-song-bai-toan-ket-xe"
section: "Toán học và đời sống"
author: "Phan Thanh Quang (Dựa theo Math 2000 – Đại học Montréal)"
issue: 314
month: "08"
year: 2003
magazine_pages: "Bìa 4"
pages: "Bìa 4"
lang: vi
permalink: /thtt/314/14-toan-hoc-va-doi-song-bai-toan-ket-xe/
---

Tắc đường (kẹt xe) là chuyện thường ngày đối với các đô thị lớn. Vấn đề này không chỉ là mối quan tâm của các nhà quản lí, lực lượng cảnh sát, giao thông công chính, mà còn là một đề tài nghiên cứu của các nhà toán học. Bài toán tắc đường là một bài toán nhỏ cụ thể trong một bài toán tổng quát hơn, trừu tượng hơn thuộc lí thuyết vận trù, lí thuyết về graph, lí thuyết về nút v.v...

Sau đây là một số bài toán nhỏ về phân luồng xe để tránh tắc đường.

Người ta nghiệm thấy rằng thời gian để nhiều xe chạy hết một quãng đường nhất định theo 1 lộ trình là một hàm số (tăng) của lượng xe $x$ chạy trên quãng đường đó, kí hiệu hàm đó là $T(x)$. Một phương án đi từ $A$ đến $D$ gọi là *ổn định* nếu chọn được một cách phân luồng xe đi theo các đường nào đó sao cho mọi cách đi khác nó đều đòi hỏi thời lượng lớn hơn.

Ở sơ đồ bên đã cho các hàm $T(x)$ trên những quãng đường $AB, BD, AC, CD$, trong đó $x$ là số xe, $T(x)$ tính bằng phút.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/314/figures/bia4-so-do-ket-xe.svg' | relative_url }}" alt="Sơ đồ mạng giao thông A, B, C, D, E trong bài toán kẹt xe">
  <figcaption>Sơ đồ mạng đường giao thông từ $A$ đến $D$</figcaption>
</figure>

**Bài toán 1.** *Giả sử có $x = 6000$ xe mỗi sáng đi từ $A$ đến $D$. Tính $T(x)$ khi phân luồng để $x_1 = 3000$ xe đi theo $ABD$ và $x_2 = 3000$ xe đi theo $ACD$.*

**Lời giải.** Thời lượng của $3000$ xe đi từ $A$ đến $D$ theo 2 cách đều là $0,01 \cdot 3000 + 50 + 0,001 \cdot 3000 = 83$ (phút) *(nguyên bản in $0,001 \cdot 2000$ là lỗi in)* nên $T(x) = T(x_1) = T(x_2) = 83$ phút.
Các bạn dễ thấy rằng khi $x = x_1 + x_2$ mà $x_1 > 3000 > x_2$ thì $T(x) = T(x_1) > 83 > T(x_2)$. Vậy phương án ở bài toán 1 là ổn định.

**Bài toán 2.** *Một người có "sáng kiến" mở thêm con đường từ $B$ đến $C$, với dụng ý xẻ lượng $6000$ xe thành ba nhóm ($6000 = 2000 + 2000 + 2000$) đi theo ba luồng $ABD$, $ABCD$, $ACD$. Biết rằng trên $BC$ thì $T(x) = 10 + 0,001 x_{BC}$. Với cách phân làm ba luồng như thế thời gian tắc đường giảm được bao nhiêu phút?*

**Lời giải.** Thưa rằng, tình hình lại trầm trọng hơn! Các bạn biết vì sao không?
Muốn có $2000$ xe đi theo $ABD$ và $ABCD$ thì khi xuất phát từ $A$ đến $B$ phải có $4000$ xe. Đến $B$ thì có $2000$ xe đi theo $BD$, $2000$ xe đi theo $BC$. Sau khi đến $C$ thì $2000$ xe đó lại nhập cục với $2000$ xe đi từ $A$ đến $C$, thành ra từ $C$ đến $D$ lại có $4000$ xe. Tính ra thì số phút đi theo ba luồng đều bằng:
$$(4000 \times 0,01) + (50 + 2000 \times 0,001) = (4000 \times 0,01) + (10 + 2000 \times 0,001) + (4000 \times 0,01)$$
$$= (50 + 2000 \times 0,001) + (4000 \times 0,01) = 92 \text{ phút.}$$
Như thế là tăng thêm $9$ phút! Cho hay sáng kiến mà không có cơ sở khoa học thì đôi khi thành "tối kiến"!

Một người khác đề xuất một giải pháp sau với điều kiện địa hình cho phép.

**Bài toán 3.** *Nếu mở thêm đường từ $A$ qua $E$ đến $D$ với $T(x) = 71 + 0,002 x_{AED}$, $x = 6000$ xe thì cần phân luồng bao nhiêu xe đi theo 3 ngả đường $ABD, ACD, AED$ để $T(x)$ nhỏ nhất?*

**Lời giải.** Giả sử phân luồng $x_1, x_2, x_3$ xe theo thứ tự đi theo các ngả đường $ABD, ACD, AED$ thì $x_1 + x_2 + x_3 = x$. Ta thấy $T(x) = \max\{T(x_1), T(x_2), T(x_3)\}$ nên cần phân luồng để $T(x_1) = T(x_2) = T(x_3) = T(x)$. Vì $T(x_1) = T(x_2) \iff x_1 = x_2$ nên giải hệ phương trình $2x_1 + x_3 = 6000$ và $0,01 x_1 + 50 + 0,001 x_1 = 71 + 0,002 x_3$, được $x_1 = x_2 = 2200$ (xe) và $x_3 = 1600$ (xe); lúc đó $T(x) = T(x_1) = T(x_3) = 0,011 \cdot 2200 + 50 = 74,2$ (phút).

Với cách mở thêm đường $AED$ và phân luồng như trên thì thời gian tắc đường giảm được $8,8$ phút! Các bạn xét xem phương án này có ổn định không?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/314/photos/bia4-ket-xe-minh-hoa.webp' | relative_url }}" alt="Minh họa giao thông và nạn kẹt xe">
</figure>

*PHAN THANH QUANG (Dựa theo Math 2000 – Đại học Montréal)*
