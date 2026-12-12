---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 527 (Số điểm cực trị của hàm f(|x|)) & Lời giải có thiếu sót?"
slug: "12-sai-lam-o-dau-531"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Thanh Giang"
issue: 531
month: 9
year: 2021
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/531/12-sai-lam-o-dau-531/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/531/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Số điểm cực trị của hàm $f(\lvert x \rvert)$
*(Đề đăng trên TH&TT số 527, tháng 5 năm 2021)*

**Phân tích.** Bạn *Ánh* đã ngộ nhận rằng đạo hàm của $f(\lvert x \rvert)$ là $f'(\lvert x \rvert)$. Nếu hàm $f(x)$ có đạo hàm trên khoảng $(a; b)$, hàm $u(x)$ có đạo hàm trên khoảng $(c; d)$ và $u(x) \in (a; b),\ \forall x \in (c; d)$, thì hàm $f(u(x))$ có đạo hàm trên khoảng $(c; d)$ là $\left(f(u(x))\right)' = f'(u(x)) \cdot u'(x),\ \forall x \in (c; d)$. Như vậy đạo hàm của $f(\lvert x \rvert)$ không phải là $f'(\lvert x \rvert)$.

**Lời giải đúng.** Ta có:
$$f'(x) = 0 \Leftrightarrow (x + 1)^4(x - 2)^5(x + 3)^3 = 0 \Leftrightarrow \left[\begin{aligned} x &= -1 \\ x &= 2 \\ x &= -3. \end{aligned}\right.$$

Bảng biến thiên của hàm số $f(x)$ như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/531/figures/fig-12-bbt-fx.svg' | relative_url }}" alt="Bảng biến thiên của hàm số f(x)">
</figure>

Ta có bảng biến thiên của hàm số $f(\lvert x \rvert)$ như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/531/figures/fig-12-bbt-fabsx.svg' | relative_url }}" alt="Bảng biến thiên của hàm số f(|x|)">
</figure>

Vậy số điểm cực trị của hàm số $f(\lvert x \rvert)$ là $3$. Chọn đáp án **B**.

*Nhận xét.* Bạn Nguyễn Hùng Cường (TX. An Nhơn, Bình Định) đã phát hiện đúng sai lầm và đưa ra lời giải chính xác. — *KIHIVI*

## Bài mới: Lời giải có thiếu sót?

Trong giờ luyện tập thầy giáo ra đề bài như sau:

**Bài toán.** *Tìm các giá trị của $m$ để hệ phương trình*
$$\begin{cases} xy - x + y = 2 \\ m(x + y) - xy + 1 = 0 \end{cases}$$
*có nghiệm duy nhất.*

Sau một lúc giải, nhiều học sinh có kết quả $m = 1;\ \pm\dfrac{\sqrt{5}}{2}$. Thầy giáo gọi một học sinh lên bảng trình bày lời giải. Sau đây là lời giải được học sinh đó trình bày trên bảng:

Ta có:
$$\begin{cases} xy - x + y = 2 \\ m(x + y) - xy + 1 = 0 \end{cases} \Leftrightarrow \begin{cases} y(x + 1) = x + 2 & (1) \\ m(x + y) - xy + 1 = 0 & (2). \end{cases}$$
Dễ thấy $x = -1$ không thỏa mãn (1) do đó $(1) \Leftrightarrow y = \dfrac{x + 2}{x + 1}$.

Thay (1) vào (2) ta có:
$$(2) \Leftrightarrow (m - 1)x^2 + (2m - 1)x + 2m + 1 = 0.$$
Vì $y$ xác định duy nhất theo (1) bởi $x$ nên hệ có nghiệm duy nhất khi (2) có nghiệm duy nhất $x \ne -1$.
- Với $m = 1$ ta có $(2) \Leftrightarrow x + 3 = 0 \Leftrightarrow x = -3 \Rightarrow$ hệ có nghiệm duy nhất $(x; y) = \left(-3; \dfrac{1}{2}\right) \Rightarrow m = 1$ là giá trị cần tìm.
- Với $m \ne 1$, phương trình (2) là phương trình bậc hai. Hệ có nghiệm duy nhất khi (2) có nghiệm kép $x \ne -1$. Điều đó xảy ra khi
  $$\begin{cases} \Delta = -4m^2 + 5 = 0 \\ -\dfrac{2m - 1}{2(m - 1)} \ne -1 \end{cases} \Leftrightarrow \begin{cases} m = \pm\dfrac{\sqrt{5}}{2} \\ -1 \ne -2 \end{cases} \Leftrightarrow m = \pm\frac{\sqrt{5}}{2}.$$

Vậy hệ có nghiệm duy nhất khi $m = 1;\ \pm\dfrac{\sqrt{5}}{2}$.

*Sau khi xem lời giải thầy giáo kết luận lời giải có thiếu sót. Theo bạn lời giải có thiếu sót ở đâu?*

*NGUYỄN THANH GIANG (GV THPT chuyên Hưng Yên)*
