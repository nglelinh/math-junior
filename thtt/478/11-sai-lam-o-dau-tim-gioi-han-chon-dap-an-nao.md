---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp: Tìm giới hạn & Chọn đáp án nào?"
slug: "11-sai-lam-o-dau-tim-gioi-han-chon-dap-an-nao"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Hữu Dự (Xóm 3, Quỳnh Liên, TX. Hoàng Mai, Nghệ An)"
issue: 478
month: 4
year: 2017
magazine_pages: "39"
lang: vi
permalink: /thtt/478/11-sai-lam-o-dau-tim-gioi-han-chon-dap-an-nao/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/478/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

### Giải đáp: Tìm giới hạn (*KIHIVI*)
*(Đề đăng trên TH&TT số 474, tháng 12 năm 2016)*

**Phân tích.** Lời giải trên đã giải sai ở chỗ, khi $x$ dần về $-\infty$, biểu thức $2x + 1 < 0$, do đó khi đưa vào trong căn bậc hai phải đổi dấu, mà trong lời giải đã không làm việc này.

**Lời giải đúng:**
$$\begin{aligned}
\lim_{x\to-\infty} (2x + 1)\sqrt{\frac{2x + 3}{x^3 + x + 1}}
&= \lim_{x\to-\infty}\left(-\sqrt{\frac{(2x + 1)^2(2x + 3)}{x^3 + x + 1}}\right) \\
&= -\lim_{x\to-\infty}\sqrt{\frac{x^3\left(2 + \frac{1}{x}\right)^2\left(2 + \frac{3}{x}\right)}{x^3\left(1 + \frac{1}{x^2} + \frac{1}{x^3}\right)}} \\
&= -\lim_{x\to-\infty}\sqrt{\frac{\left(2 + \frac{1}{x}\right)^2\left(2 + \frac{3}{x}\right)}{1 + \frac{1}{x^2} + \frac{1}{x^3}}} = -\sqrt{8} = -2\sqrt{2}.
\end{aligned}$$

---

### Chọn đáp án nào? (*Nguyễn Hữu Dự*)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/478/photos/chon-dap-an-nao.webp' | relative_url }}" alt="Chọn đáp án nào?">
</figure>

Có $4$ bạn cùng vần T: Thích, Toán, Tuổi, Trẻ sinh hoạt nhóm giải quyết bài toán dạng trắc nghiệm sau đây:

*Cho các số thực dương $x, y$ thỏa mãn $x + y \ge 3$. Giá trị nhỏ nhất của biểu thức $S = x + y + \frac{1}{2x} + \frac{2}{y}$ là:*  
**A.** $4$ &emsp; **B.** $4\frac{1}{3}$ &emsp; **C.** $4\frac{2}{3}$ &emsp; **D.** $5$ &emsp; **E.** Một kết quả khác

Một bạn đề xuất đáp án **B** với lời giải như sau:
$$S = x + y + \frac{1}{2x} + \frac{2}{y} \ge x + y + 2\sqrt{\frac{1}{xy}} \quad \text{(BĐT Cauchy)}$$
$$= x + y + \frac{2}{\sqrt{xy}} \ge x + y + \frac{4}{x + y} \quad \text{(BĐT Cauchy)}.$$
Xét hàm số $f(t) = t + \frac{4}{t}$ với $t = x + y \ge 3$. Ta có $f'(t) = 1 - \frac{4}{t^2} = \frac{t^2 - 4}{t^2} > 0$ với $\forall t \ge 3 \Rightarrow$ hàm $f(t)$ đồng biến trên $[3; +\infty) \Rightarrow \min_{[3; +\infty)} f(t) = f(3) = 3 + \frac{4}{3} = 4\frac{1}{3} \Rightarrow$ chọn đáp án **B**.

*Các bạn có đồng ý với lời giải trên không, nếu không thì bạn làm thế nào?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/478/photos/sai-lam-suy-ngam.webp' | relative_url }}" alt="Minh họa suy ngẫm bài toán">
</figure>
