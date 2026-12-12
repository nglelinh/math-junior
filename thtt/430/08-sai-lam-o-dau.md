---
layout: thtt_article
title: "Giải đáp bài «Tại sao bạn Nam lại cười?» & Về lời giải một bài toán Hình học giải tích"
slug: "08-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển, Nguyễn Văn Bình (GV THPT Số 2 Quảng Trạch, Quảng Bình)"
issue: 430
month: "04"
year: 2013
magazine_pages: "15"
pages: "15"
lang: vi
permalink: /thtt/430/08-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/430/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## Giải đáp bài: Tại sao bạn Nam lại cười?

*(Đề đăng trên THTT số 426, tháng 12 năm 2012)*

Lời giải của bạn Bình phạm sai lầm ở chỗ kết luận hàm số $g(x)$ nghịch biến trên $D = \mathbb{R} \setminus \left\{\dfrac{1}{2}\right\}$. Rõ ràng hàm số $g(x)$ chỉ nghịch biến trên từng khoảng $\left(-\infty; \dfrac{1}{2}\right)$; $\left(\dfrac{1}{2}; +\infty\right)$. Việc bạn Bình khẳng định phương trình $f(x) = g(x)$ có không quá một nghiệm là không chính xác, do đó đã bỏ sót mất một nghiệm của phương trình (1).

**Lời giải đúng.** Xét hai trường hợp:

- **Trường hợp 1.** Với $x \in \left(-\infty; \dfrac{1}{2}\right)$ thì hàm $f(x)$ đồng biến, hàm $g(x)$ nghịch biến trên $\left(-\infty; \dfrac{1}{2}\right)$. Mặt khác $x = 0$ là một nghiệm của PT (1). Do vậy PT (1) có nghiệm duy nhất $x = 0$ trên khoảng $\left(-\infty; \dfrac{1}{2}\right)$.
- **Trường hợp 2.** Với $x \in \left(\dfrac{1}{2}; +\infty\right)$ thì hàm $f(x)$ đồng biến, hàm $g(x)$ nghịch biến trên $\left(\dfrac{1}{2}; +\infty\right)$. Ta thấy $x = 1$ là một nghiệm của PT (1). Do đó PT (1) có nghiệm duy nhất $x = 1$ trên khoảng $\left(\dfrac{1}{2}; +\infty\right)$.

Tóm lại, PT (1) có hai nghiệm $x = 0, x = 1$.

*Nhận xét (Ngọc Hiển):* Các bạn có đáp án và lời bình tốt hơn cả: Đinh Châu Anh (Hà Nội), Bùi Đình Hiếu, Nguyễn Tiến Bằng (Thái Bình), Phan Xuân Đức (Nghệ An), Nguyễn Mậu Thành (Hà Tĩnh), Lưu Giang Nam (Cà Mau).

## Về lời giải một bài toán Hình học giải tích

Bạn hãy cho lời bình về lời giải một bài toán hình học giải tích sau:

*Viết phương trình mặt phẳng $(\alpha)$ chứa đường thẳng $d: \dfrac{x - 1}{2} = \dfrac{y + 3}{1} = \dfrac{z - 4}{-4}$ sao cho khoảng cách từ điểm $A(0; -7; 13)$ đến mặt phẳng $(\alpha)$ là lớn nhất.*

**Lời giải.** Ta thấy $B(1; -3; 4) \in d$ mà $d \subset (\alpha)$ nên $B \in (\alpha)$. Gọi $\vec{n}(a; b; c)$ (với $a^2 + b^2 + c^2 \ne 0$) là vectơ pháp tuyến của mặt phẳng $(\alpha)$. Khi đó PT của $(\alpha)$ là $a(x - 1) + b(y + 3) + c(z - 4) = 0$.

Ta có $d(A, (\alpha)) = \dfrac{|-a - 4b + 9c|}{\sqrt{a^2 + b^2 + c^2}}$. Theo BĐT Bunyakovsky thì

$$|-a - 4b + 9c| \le \sqrt{(1 + 16 + 81)(a^2 + b^2 + c^2)}.$$

Do đó $d(A, (\alpha)) \le \sqrt{98}$; $\max d(A; (\alpha)) = \sqrt{98} \Leftrightarrow \dfrac{a}{-1} = \dfrac{b}{-4} = \dfrac{c}{9}$. Chọn $a = 1$ thì $b = 4$ và $c = -9$.

Vậy PT mặt phẳng $(\alpha)$ là $(x - 1) + 4(y + 3) - 9(z - 4) = 0$, hay là $x + 4y - 9z + 47 = 0$.

Cách giải của bạn như thế nào?

*Nguyễn Văn Bình (GV THPT Số 2 Quảng Trạch, Quảng Bình)*
