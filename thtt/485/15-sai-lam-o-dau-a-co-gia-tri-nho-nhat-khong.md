---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp «Giải hệ phương trình!» & A có giá trị nhỏ nhất không?"
slug: 15-sai-lam-o-dau-a-co-gia-tri-nho-nhat-khong
section: "Sai lầm ở đâu?"
author: "Kihivi, Nguyễn Anh Vũ"
issue: 485
month: "11"
year: 2017
magazine_pages: "47"
pages: [49]
lang: vi
permalink: /thtt/485/15-sai-lam-o-dau-a-co-gia-tri-nho-nhat-khong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/485/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## GIẢI ĐÁP: GIẢI HỆ PHƯƠNG TRÌNH!
*(Đề đăng trên TH&TT số 481, tháng 7 năm 2017)*

**Phân tích.** Sai lầm của bạn Đông là không chỉ rõ hệ PT ban đầu tương đương với hệ PT nào. Chú ý rằng PT (3) là PT hệ quả của hệ (1), (2). Do đó khi ghép PT $x = y$ với PT (1) để được hệ $\begin{cases} x = y \\ x^3 = 3y^2 - 3x \end{cases}$ có nghiệm $(x; y) = (0; 0)$ là chính xác. Nhưng khi xét PT $x^2 + xy + y^2 + 3x + 3y + 3 = 0$ thì bạn Đông không ghép với PT (1) hoặc (2) để có một hệ tương đương với hệ đã cho. Điều này dẫn đến kết luận $(-1; -1)$ cũng là nghiệm của hệ đã cho là không chính xác.

**Lời giải đúng.**

*Cách 1 (Cải tiến từ lời giải của bạn Đông).* Trừ theo vế các PT (1), (2) suy ra
$$x^3 - y^3 = 3(y^2 - x^2) + 3(y - x) \Leftrightarrow (x - y)(x^2 + xy + y^2 + 3x + 3y + 3) = 0.$$

- Xét $x = y$, thay vào PT (1) ta có: $x^3 - 3x^2 + 3x = 0 \Leftrightarrow x(x^2 - 3x + 3) = 0 \Leftrightarrow x = 0$. Do đó hệ có nghiệm $(x, y) = (0, 0)$.
- Xét $x^2 + xy + y^2 + 3x + 3y + 3 = 0 \Leftrightarrow x^2 + (3 + y)x + y^2 + 3y + 3 = 0$. Ta có $\Delta_x = (3 + y)^2 - 4(y^2 + 3y + 3) = -3(y + 1)^2 \le 0$. PT có nghiệm khi $\Delta_x = 0 \Leftrightarrow y = -1$. Khi đó PT trở thành $x^2 + 2x + 1 = 0 \Leftrightarrow x = -1$.

Thay cặp số $(x; y) = (-1; -1)$ vào PT (1) (hoặc (2)) ta thấy không thỏa mãn. Vậy HPT có nghiệm duy nhất $(x; y) = (0; 0)$.

*Cách 2 (Lê Hoàng Bảo, 11 Toán, THPT chuyên Tiền Giang).* Viết lại HPT ban đầu dưới dạng
$$\begin{cases} x^3 + 3x = 3y^2 \\ y^3 + 3y = 3x^2 \end{cases}.$$

Cộng chéo hai vế của hệ trên ta được:
$$x^3 + 3x^2 + 3x = y^3 + 3y^2 + 3y. \quad (*)$$

Xét hàm số $f(t) = t^3 + 3t^2 + 3t$ có $f'(t) = 3t^2 + 6t + 3 = 3(t + 1)^2 \ge 0$ với $\forall t$ nên $f$ là hàm số đồng biến. Do $(*) \Leftrightarrow f(x) = f(y)$ nên $x = y$. Từ đó giải PT: $x^3 + 3x = 3x^2 \Leftrightarrow x(x^2 - 3x + 3) = 0 \Leftrightarrow x = 0$. Vậy hệ có nghiệm duy nhất $(x; y) = (0; 0)$.

*Nhận xét (Kihivi).* Ngoài bạn Bảo, các bạn đã phát hiện được sai lầm và đưa ra lời giải đúng đến từ Bắc Giang, Hưng Yên, Hải Dương, Hà Nội, Thừa Thiên Huế, Bến Tre.

---

## A CÓ GIÁ TRỊ NHỎ NHẤT KHÔNG?

Trong giờ bài tập Đại số ở lớp 10A1, thầy giáo có ra bài tập sau:

*Biểu thức $A = (x - 1)(x - 3)(x^2 - 4x + 7)$ có đạt giá trị nhỏ nhất không? Vì sao?*

Bạn Diệu Linh đã thực hiện lời giải như sau:

Ta có: $A = (x - 1)(x - 3)(x^2 - 4x + 7) = (x^2 - 4x + 3)(x^2 - 4x + 7)$.

Đặt $t = x^2 - 4x + 3$, khi đó
$$A = t(t + 4) = t^2 + 4t = (t + 2)^2 - 4 \ge -4, \quad \forall t.$$

Suy ra $A$ nhận giá trị nhỏ nhất là $-4$ khi $t + 2 = 0 \Leftrightarrow t = -2 \Rightarrow x^2 - 4x + 3 = -2 \Leftrightarrow x^2 - 4x + 5 = 0$: phương trình này vô nghiệm. Vậy biểu thức $A$ không đạt giá trị nhỏ nhất.

Cả lớp tỏ ra khen ngợi bạn Diệu Linh về lời giải nhanh và rõ ràng.

**Các bạn có đồng ý với lời giải trên không, nếu không bạn giải thế nào?**

*NGUYỄN ANH VŨ (GV THPT Nguyễn Bỉnh Khiêm, Hoài Ân, Bình Định)*
