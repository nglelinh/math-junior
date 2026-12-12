---
layout: thtt_article
title: "Giải trí toán học: Đếm số theo vòng tròn, Bài toán về Ngày Nhà giáo Việt Nam & Giải đáp: Xây kim tự tháp"
slug: "08-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Đan Quỳnh, Lê Công Thuận, Phi Phi"
issue: 425
month: "11"
year: 2012
magazine_pages: "15"
pages: "15"
lang: vi
permalink: /thtt/425/08-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/425/photos/header-giaitri.webp' | relative_url }}" alt="Giải trí toán học">
</figure>

## Bài 1. Đếm số theo vòng tròn

Một lớp học gồm 60 học sinh đứng thành một vòng tròn, quay mặt vào giữa, để chơi trò đếm số theo chiều kim đồng hồ. Lớp trưởng bắt đầu đếm số 1, bạn đứng liền bên trái lớp trưởng đếm số 2, bạn tiếp theo đếm số 1, rồi bạn tiếp nữa đếm số 2 và tiếp tục đếm các số 1, 2 như thế. Bạn nào đếm số 2 xong thì phải rời ngay khỏi vòng tròn. Sau khi đếm hết mỗi vòng tròn thì các bạn còn lại vẫn tiếp tục thực hiện đếm và rời khỏi vòng tròn theo quy tắc trên. Bạn cần chọn vị trí nào trong vòng tròn ban đầu (tính từ lớp trưởng) để là người ở lại cuối cùng và được nhận tặng phẩm?

*ĐAN QUỲNH*

## Bài 2. Bài toán về Ngày Nhà giáo Việt Nam

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/425/photos/illus-giaitri-20-11.webp' | relative_url }}" alt="Minh họa Bài toán về Ngày Nhà giáo Việt Nam">
</figure>

*Nhân ngày hai mươi*
*Tháng mười một đến*
*Hai bạn thân mến*
*Thi nhau tranh tài*
*Tám mới hỏi Hai*
*Số nào lớn, bé*
*$(20112012!)^2$ hay $20112012^{20112012}$?*
*Mời các bạn trẻ*
*Chung lời giải hay.*

*LÊ CÔNG THUẬN (GV THCS Quang Lộc, Can Lộc, Hà Tĩnh)*

## Giải đáp: Xây kim tự tháp

*(Đề đăng trên TH&amp;TT số 422, tháng 8 năm 2012)*

Gọi số gạch ở tầng thứ $n$ ($n = 1, 2, \dots$) là $a_n$. Từ giả thiết có $a_1 = 2$, $a_2 = 4$, $a_3 = 6 + a_1 = 8$, $a_4 = 8 + a_2 = 12, \dots$ Tổng quát bằng phép quy nạp ta có $a_n = 2n + a_{n-2}$ với $n = 1, 2, \dots$

- Khi $n$ là số chẵn, $n = 2m$ có $a_{2m} = 2m(m + 1)$ với $m = 1, 2, \dots$
- Khi $n$ là số lẻ, $n = 2m - 1$ có $a_{2m-1} = 2m^2$ với $m = 1, 2, \dots$

Tổng số viên gạch đã xây 20 tầng tháp là

$$\begin{aligned}
S_{20} &= (a_1 + a_3 + \dots + a_{19}) + (a_2 + a_4 + \dots + a_{20}) \\
&= 2\sum_{m=1}^{10} m^2 + 2\sum_{m=1}^{10} m(m + 1) \\
&= 4\sum_{m=1}^{10} m^2 + 2\sum_{m=1}^{10} m = 1540 + 110 = 1650.
\end{aligned}$$

**Nhận xét.** Các bạn sau có lời giải đúng:
1) Nguyễn Quang Trọng, 12A1, THPT Tây Tiền Hải, **Thái Bình**.
2) Trần Nguyên Try, 11C3A, THPT chuyên Hùng Vương, TP. Pleiku, **Gia Lai**.

*PHI PHI*
