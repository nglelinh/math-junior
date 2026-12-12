---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp «Lời giải ngắn gọn!» (Số 476) & Bài toán lũy thừa!"
slug: 16-sai-lam-o-dau-bai-toan-luy-thua
section: "Sai lầm ở đâu?"
author: "Kihivi, Nguyễn Anh Vũ (GV THPT Nguyễn Bỉnh Khiêm, Hoài Ân, Bình Định)"
issue: 480
month: "06"
year: 2017
magazine_pages: "39"
pages: [41]
lang: vi
permalink: /thtt/480/16-sai-lam-o-dau-bai-toan-luy-thua/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/480/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## Giải đáp: Lời giải ngắn gọn!
*(Đề đăng trên TH&amp;TT số 476, tháng 2 năm 2017)*

**Phân tích.**

1) Trong PT của $d_1, d_2$ đều kí hiệu tham số là $t$ nhưng ta phải hiểu rằng hai giá trị $t$ đó hoàn toàn độc lập với nhau. Khi gọi $A = \Delta \cap d_1$, $B = \Delta \cap d_2$ thì $A$ là điểm thuộc $d_1$ ứng với giá trị $t = a$, còn $B$ là điểm thuộc $d_2$ ứng với giá trị $t = b$, chưa chắc $a = b$. Vì thế việc gọi tọa độ của điểm $A, B$ cùng phụ thuộc vào chung một tham số $t$ dẫn tới việc tính $\overrightarrow{AB} = (-3t; -1 + 3t; -4t)$ là không đúng.

2) Nếu $\overrightarrow{AB} \ne \vec{0}$ là một vtcp của $\Delta$ và $\Delta$ đi qua $M(1; 0; 5)$ thì đường thẳng này có PT tham số $\begin{cases} x = 1 + x_{\overrightarrow{AB}} \cdot t \\ y = y_{\overrightarrow{AB}} \cdot t \\ z = 5 + z_{\overrightarrow{AB}} \cdot t \end{cases} (t \in \mathbb{R})$. Do đó, nếu trong lời giải trên, giả sử việc xác định $\overrightarrow{AB} = (-3t; -1 + 3t; -4t)$ là một vtcp của $\Delta$ là đúng thì PT tham số mà bạn học sinh đó thu được cũng không đúng.

**Lời giải đúng.** Gọi $A(1 + 2a; 3 - 2a; 1 + a) = \Delta \cap d_1$, $B(1 - b; 2 + b; 1 - 3b) = \Delta \cap d_2$. Vì $A, B, M$ thẳng hàng nên $\overrightarrow{MA} = (2a; 3 - 2a; a - 4)$ và $\overrightarrow{MB} = (-b; 2 + b; -3b - 4)$ cùng phương, tức là

$$\begin{cases} 2a(2 + b) = -b(3 - 2a) \\ 2a(-3b - 4) = -b(a - 4) \\ (3 - 2a)(-3b - 4) = (a - 4)(2 + b) \end{cases} \Leftrightarrow \begin{cases} a = \dfrac{2}{5} \\ b = -\dfrac{8}{15}. \end{cases}$$

Lúc này $\overrightarrow{MB} = \dfrac{2}{15}(4; 11; -18) \Rightarrow \vec{u} = (4; 11; -18)$ là một vtcp của $\Delta$. Vậy $\Delta$ có PT

$$\begin{cases} x = 1 + 4t \\ y = 11t \\ z = 5 - 18t \end{cases} \quad (t \in \mathbb{R}).$$

**Cách khác.** $d_1$ đi qua $M_1(1; 3; 1)$, có một vtcp $\vec{u}_1 = (2; -2; 1)$; $d_2$ đi qua $M_2(1; 2; 1)$, có một vtcp $\vec{u}_2 = (-1; 1; -3)$. Gọi $(P)$ là mp chứa $M$ và $d_1$. Ta có $\overrightarrow{M_1 M} = (0; -3; 4)$ và $\vec{n}_1 = \left[\overrightarrow{M_1 M}, \vec{u}_1\right] = (5; 8; 6)$ là một vtpt của $(P)$. Gọi $(Q)$ là mp chứa $M$ và $d_2$. Ta có $\overrightarrow{M_2 M} = (0; -2; 4)$, $\left[\overrightarrow{M_2 M}, \vec{u}_2\right] = (2; -4; -2)$ nên $\vec{n}_2 = (1; -2; -1)$ là một vtpt của $(Q)$. Vì $\Delta = (P) \cap (Q)$ nên $\vec{u} = [\vec{n}_1, \vec{n}_2] = (4; 11; -18)$ là một vtcp của $\Delta$.

Vậy $\Delta$ có PT tham số

$$\begin{cases} x = 1 + 4t \\ y = 11t \\ z = 5 - 18t \end{cases} \quad (t \in \mathbb{R}).$$

*Nhận xét.* Chỉ có bạn Nguyễn Trung Kiên, 11 Toán 2, THPT chuyên Quốc học Huế phát hiện được sai lầm và đưa ra cách giải đúng. *(Kihivi)*

## Bài toán lũy thừa!

Trong giờ bài tập lũy thừa ở lớp 12A1. Thầy giáo có nêu bài tập sau: *Rút gọn biểu thức*

$$K = \left(x^{\frac{1}{3}} - y^{\frac{1}{3}}\right)^3 \left(1 - 2\sqrt[3]{\frac{x}{y}} + \left(\frac{x}{y}\right)^{\frac{2}{3}}\right)^{-\frac{3}{2}}$$

*với $x, y > 0, x \ne y$.*

Sau khi ghi bài tập trên bảng, bạn *Tân* liền xung phong lên bảng giải. Sau đây là lời giải của bạn *Tân*:

**Bài giải của Tân:** Ta có

$$K = \left(x^{\frac{1}{3}} - y^{\frac{1}{3}}\right)^3 \left[\left(1 - \left(\frac{x}{y}\right)^{\frac{1}{3}}\right)^2\right]^{-\frac{3}{2}} = \left(x^{\frac{1}{3}} - y^{\frac{1}{3}}\right)^3 \left[\left(\frac{y^{\frac{1}{3}} - x^{\frac{1}{3}}}{y^{\frac{1}{3}}}\right)^2\right]^{-\frac{3}{2}}$$

$$= \left(x^{\frac{1}{3}} - y^{\frac{1}{3}}\right)^3 \cdot \left[\left(\frac{1}{y^{\frac{1}{3}}}\right)^2\right]^{-\frac{3}{2}} \cdot \left[\left(y^{\frac{1}{3}} - x^{\frac{1}{3}}\right)^2\right]^{-\frac{3}{2}}$$

$$= y\left(x^{\frac{1}{3}} - y^{\frac{1}{3}}\right)^3 \left[\left(x^{\frac{1}{3}} - y^{\frac{1}{3}}\right)^2\right]^{-\frac{3}{2}} = y\left(x^{\frac{1}{3}} - y^{\frac{1}{3}}\right)^3 \left(x^{\frac{1}{3}} - y^{\frac{1}{3}}\right)^{-3} = y.$$

Khi *Tân* giải xong, thầy giáo hỏi lớp có nhận xét gì? Cả lớp kiểm tra lại và đi đến kết luận lời giải của *Tân* là đúng. Thầy giáo nói lời giải của bài toán này chưa đúng. Các bạn hãy giúp các bạn ở lớp 12A1 tìm chỗ sai trong lời giải trên nhé.

*Nguyễn Anh Vũ (GV THPT Nguyễn Bỉnh Khiêm, Hoài Ân, Bình Định)*
