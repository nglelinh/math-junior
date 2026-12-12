---
layout: thtt_article
title: "Giải đáp: Bài toán có hai nghiệm hình? & Lời giải mang đậm chất kỹ thuật?"
slug: "13-sai-lam-o-dau-455"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển (Hà Nội) & Nguyễn Anh Vũ (Bình Định)"
issue: 455
month: "05"
year: 2015
magazine_pages: "31"
pages: "31"
lang: vi
permalink: /thtt/455/13-sai-lam-o-dau-455/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## Giải đáp: Bài toán có hai nghiệm hình?

*(Đề đăng trên TH&amp;TT số 445, tháng 7 năm 2014 — Ngọc Hiển, Hà Nội)*

Lưu ý rằng với đẳng thức $4AB^2 = AC^2$ thì vẫn có thể xảy ra khả năng ba điểm $A, B, C$ thẳng hàng. Bạn Hùng do không thử lại nên đã để thừa ra một nghiệm hình là $A\left(\dfrac{2}{3}; -\dfrac{1}{3}\right), B(1; 2), C(0; -5)$ — rõ ràng cả ba điểm này đều thuộc đường thẳng $7x - y - 5 = 0$, không tạo thành tam giác.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/figures/sailam-455.svg' | relative_url }}" alt="Hình vẽ giải đáp Bài toán có hai nghiệm hình">
</figure>

**Lời giải đúng** *(theo bạn Vương Hoài Thanh, 10A2T, THPT chuyên Nguyễn Thị Minh Khai, Sóc Trăng).*

Theo cách giải của Hùng, ta có $C(0; -5)$ (1). Gọi $F$ là điểm đối xứng của $B$ qua $AK$ thì $F \in AC$. Phương trình $BF$: $x - 2y + 3 = 0$. Tọa độ $H$ là nghiệm hệ:

$$\begin{cases} x - 2y + 3 = 0 \\ 2x + y - 1 = 0 \end{cases} \Rightarrow H\left(-\frac{1}{5}; \frac{7}{5}\right).$$

Do $H$ là trung điểm $BF$ nên $F\left(-\dfrac{7}{5}; \dfrac{4}{5}\right)$ (2). Từ (1) và (2) suy ra phương trình $AC$: $29x + 7y + 35 = 0$. Giao điểm $A$ là nghiệm hệ:

$$\begin{cases} 29x + 7y + 35 = 0 \\ 2x + y - 1 = 0 \end{cases} \Rightarrow A\left(-\frac{14}{5}; \frac{33}{5}\right).$$

Vậy $A\left(-\dfrac{14}{5}; \dfrac{33}{5}\right);\; C(0; -5)$. $\blacksquare$

*Nhận xét.* Ngoài bạn Thanh, các bạn sau cũng có đáp án đúng: Nguyễn Triều Minh (Thái Nguyên), Kim Văn Hùng (Hà Nội), Nguyễn Hữu Hoàng Hải (Đà Nẵng).

## Lời giải mang đậm chất kỹ thuật?

*(Nguyễn Anh Vũ — GV THPT Nguyễn Bỉnh Khiêm, Hoài Ân, Bình Định)*

Trong tiết ôn tập lớp 12, thầy giáo yêu cầu giải bài toán: *Trong không gian $Oxyz$, cho điểm $A(2; 5; 3)$ và đường thẳng $d: \dfrac{x - 1}{2} = \dfrac{y}{1} = \dfrac{z - 2}{2}$. Viết phương trình mặt phẳng $(\alpha)$ chứa $d$ sao cho khoảng cách từ $A$ đến $(\alpha)$ lớn nhất.*

Bạn Long trình bày lời giải như sau:
- Vectơ chỉ phương của $d$ là $\vec{u} = (2; 1; 2)$. Lấy $M(1; 0; 2) \in d$ và gọi $\vec{n} = (a; b; c)$ ($a^2 + b^2 + c^2 > 0$) là vectơ pháp tuyến của $(\alpha)$.
- Do $(\alpha)$ chứa $d$ nên $M(1; 0; 2) \in (\alpha)$ và $\vec{n} \perp \vec{u}$. Phương trình $(\alpha)$ là $ax + by + cz - a - 2c = 0$ (1) với $2a + b + 2c = 0$.
- Từ $2a + b + 2c = 0 \Rightarrow b = 2(a + b + c)$ *(lỗi dấu/biến đổi!)*, khi đó:

$$d(A; (\alpha)) = \frac{|a + 5b + c|}{\sqrt{a^2 + b^2 + c^2}} = \frac{|9(a + b + c)|}{\sqrt{a^2 + b^2 + c^2}} \le 9\sqrt{3}.$$

- Dấu bằng xảy ra khi $a = b = c \neq 0$, chia (1) cho $c$ được $(\alpha): x + y + z - 3 = 0$.

*Các bạn có nhận xét gì về lời giải mang đậm chất kỹ thuật của Long? Cách giải của bạn như thế nào?*
