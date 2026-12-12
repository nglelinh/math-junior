---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp «Tìm giới hạn» & Chọn đáp án nào?"
slug: sai-lam-o-dau-chon-dap-an-nao
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Hữu Dự"
issue: 478
month: "04"
year: 2017
magazine_pages: "39"
pages: [41]
lang: vi
permalink: /thtt/478/sai-lam-o-dau-chon-dap-an-nao/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/478/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Tìm giới hạn

*(Đề đăng trên TH&TT số 474, tháng 12 năm 2016)*

**Phân tích.** Lời giải trên đã giải sai ở chỗ, khi $x$ dần về $-\infty$, biểu thức $2x + 1 < 0$, do đó khi đưa vào trong căn bậc hai phải đổi dấu, mà trong lời giải đã không làm việc này.

**Lời giải đúng.**

$$\begin{aligned}
\lim_{x \to -\infty} (2x + 1)\sqrt{\frac{2x + 3}{x^3 + x + 1}} &= \lim_{x \to -\infty} \left(-\sqrt{\frac{(2x + 1)^2(2x + 3)}{x^3 + x + 1}}\right) \\
&= -\lim_{x \to -\infty} \sqrt{\frac{x^3\left(2 + \dfrac{1}{x}\right)^2\left(2 + \dfrac{3}{x}\right)}{x^3\left(1 + \dfrac{1}{x^2} + \dfrac{1}{x^3}\right)}} \\
&= -\lim_{x \to -\infty} \sqrt{\frac{\left(2 + \dfrac{1}{x}\right)^2\left(2 + \dfrac{3}{x}\right)}{1 + \dfrac{1}{x^2} + \dfrac{1}{x^3}}} \\
&= -\sqrt{8} = -2\sqrt{2}.
\end{aligned}$$

*Nhận xét:* Các bài gửi về Tòa soạn đều phát hiện ra sai lầm, nhưng một vài bạn đưa ra phân tích sai lầm chưa chặt chẽ. Trừ một bạn thì tất cả đều đưa ra lời giải đúng. Tòa soạn khen ngợi các bạn gửi lời giải đúng đến từ Hưng Yên, Hải Dương, Hà Nam, Thừa Thiên Huế, Bình Định, Tiền Giang, Vĩnh Long, Cà Mau và Long An.

**KIHIVI**

## Chọn đáp án nào?

**Nguyễn Hữu Dự** *(Xóm 3, Quỳnh Liên, TX. Hoàng Mai, Nghệ An)*

Có $4$ bạn cùng vần T: *Thích, Toán, Tuổi, Trẻ* sinh hoạt nhóm giải quyết bài toán dạng trắc nghiệm sau đây:

*Cho các số thực dương $x, y$ thỏa mãn $x + y \ge 3$. Giá trị nhỏ nhất của biểu thức $S = x + y + \dfrac{1}{2x} + \dfrac{2}{y}$ là:*

- **A.** $4$
- **B.** $4\dfrac{1}{3}$
- **C.** $4\dfrac{2}{3}$
- **D.** $5$
- **E.** Một kết quả khác

Một bạn đề xuất đáp án **B** với lời giải như sau:

$$\begin{aligned}
S = x + y + \frac{1}{2x} + \frac{2}{y} &\ge x + y + 2\sqrt{\frac{1}{xy}} && \text{(BĐT Cauchy)} \\
&= x + y + \frac{2}{\sqrt{xy}} \ge x + y + \frac{4}{x + y}. && \text{(BĐT Cauchy)}
\end{aligned}$$

Xét hàm số $f(t) = t + \dfrac{4}{t}$ với $t = x + y \ge 3$. Ta có:

$$f'(t) = 1 - \frac{4}{t^2} = \frac{t^2 - 4}{t^2} > 0 \quad \text{với } \forall t \ge 3$$

$\Rightarrow$ hàm $f(t)$ đồng biến trên $[3; +\infty)$

$\Rightarrow \min_{[3; +\infty)} f(t) = f(3) = 3 + \dfrac{4}{3} = 4\dfrac{1}{3} \Rightarrow$ chọn đáp án **B**.

**Các bạn có đồng ý với lời giải trên không, nếu không thì bạn làm thế nào?**
