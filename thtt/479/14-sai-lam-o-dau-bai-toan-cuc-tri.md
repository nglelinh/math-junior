---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp «Số hạng tổng quát của dãy số!» & Bài toán cực trị!"
slug: 14-sai-lam-o-dau-bai-toan-cuc-tri
section: "Sai lầm ở đâu?"
author: "Kihivi & Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)"
issue: 479
month: "05"
year: 2017
magazine_pages: "39"
pages: [41]
lang: vi
permalink: /thtt/479/14-sai-lam-o-dau-bai-toan-cuc-tri/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/479/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Số hạng tổng quát của dãy số!

*(Đề đăng trên TH&TT số 475, tháng 1 năm 2017)*

**Phân tích sai lầm.**

1) Đề bài toán đã xác định không đúng về phương pháp truy hồi khi cho dãy số. Rõ ràng $u_2$ không được xác định bởi $u_1$ là số hạng cho trước, $u_3$ không được xác định bởi $u_1$ và $u_2$, ...

Hơn nữa từ $u_n = \dfrac{u_n + 2 - \sqrt{3}}{1 + (\sqrt{3} - 2)u_n}$, $n = 2, 3, \dots$

$$\Rightarrow u_n + (\sqrt{3} - 2)u_n^2 = u_n + 2 - \sqrt{3} \Leftrightarrow (\sqrt{3} - 2)u_n^2 = 2 - \sqrt{3} \Leftrightarrow u_n^2 = -1 \text{ : vô lý.}$$

Vậy đề bài toán không chính xác.

2) Giả sử đề bài đúng là:

$$\begin{cases} u_1 = \dfrac{\sqrt{3}}{3} \\ u_n = \dfrac{u_{n-1} + 2 - \sqrt{3}}{1 + (\sqrt{3} - 2)u_{n-1}}, \quad n = 2, 3, \dots \end{cases}$$

Khi đó:

$$u_1 = \frac{\sqrt{3}}{3}; \quad u_2 = \frac{\dfrac{\sqrt{3}}{3} + 2 - \sqrt{3}}{1 + (\sqrt{3} - 2)\dfrac{\sqrt{3}}{3}} = 1; \quad u_3 = \frac{1 + 2 - \sqrt{3}}{1 + (\sqrt{3} - 2)\cdot 1} = \sqrt{3};$$

$$u_4 = \frac{\sqrt{3} + 2 - \sqrt{3}}{1 + (\sqrt{3} - 2)\sqrt{3}} = 2 + \sqrt{3}; \quad u_5 = \frac{2 + \sqrt{3} + 2 - \sqrt{3}}{1 + (\sqrt{3} - 2)(2 + \sqrt{3})} = \frac{2 + \sqrt{3}}{0}!$$

Như vậy mẫu số của $u_5$ bằng $0$ nên $u_5$ không xác định. Do đó không tồn tại $u_6, u_7, u_8, \dots$. Vậy dãy số chỉ có $4$ số hạng và công thức số hạng tổng quát trong lời giải chỉ áp dụng cho $4$ số hạng.

*Nhận xét (Kihivi):* Chỉ có bạn Hồ Thị Hải Yến (11 Toán 1, THPT chuyên Quốc Học Huế) đã có những phân tích và đưa ra lời giải chính xác, xác định được dãy số đã cho chỉ có 4 số hạng như đã trình bày ở trên.

---

## Bài toán cực trị!

Trong giờ môn Hình học, thầy giáo đưa ra một bài toán để cả lớp cùng suy nghĩ giải quyết.

*"Trong không gian $Oxyz$ cho điểm $H(1; 1; -1)$ và hai đường thẳng*

$$\Delta_1 : \begin{cases} x = 1 + t \\ y = 1 + 2t \\ z = 0 \end{cases}, \quad \Delta_2 : \begin{cases} x = -3 - 2t' \\ y = -1 - t' \\ z = 2 \end{cases} \quad (t, t' \in \mathbb{R}).$$

*Tìm điểm $A$ thuộc $\Delta_1$ và điểm $B$ thuộc $\Delta_2$ sao cho tổng $HA + HB$ đạt giá trị nhỏ nhất."*

Toàn là học sinh đề xuất hướng giải quyết đầu tiên. Lời giải của Toàn như sau:

Gọi $A(1 + a; 1 + 2a; 0) \in \Delta_1$, $B(-3 - 2b; -1 - b; 2) \in \Delta_2$.

Ta thấy $HA + HB \ge AB$ $(1)$. Tổng $HA + HB$ đạt giá trị nhỏ nhất khi đẳng thức ở $(1)$ xảy ra, tức là ba điểm $H, A, B$ thẳng hàng, hay $\overrightarrow{HA}, \overrightarrow{HB}$ cùng phương.

Dễ thấy $\overrightarrow{HA} = (a; 2a; 1)$, $\overrightarrow{HB} = (-4 - 2b; -2 - b; 3)$, nên $\overrightarrow{HA}, \overrightarrow{HB}$ cùng phương khi

$$\begin{cases} -4 - 2b = 3a \\ -2 - b = 6a \end{cases} \Leftrightarrow \begin{cases} a = 0 \\ b = -2. \end{cases}$$

Vậy $A(1; 1; 0)$, $B(1; 1; 2)$ là những điểm cần tìm.

**Các bạn có đồng ý với lời giải của bạn Toàn không, nếu không bạn làm thế nào?**

*NGUYỄN VĂN XÁ (GV THPT Yên Phong số 2, Bắc Ninh)*
