---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp & Giá trị nào của a để giới hạn là −∞!"
slug: "12-sai-lam-o-dau-gia-tri-nao-cua-a"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Anh Vũ (GV THPT chuyên Chu Văn An, Bình Định)"
issue: 560
month: 2
year: 2024
magazine_pages: "47, 43"
lang: vi
permalink: /thtt/560/12-sai-lam-o-dau-gia-tri-nao-cua-a/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

### Giải đáp: Giá trị nhỏ nhất bằng bao nhiêu?

*(Đề đăng trên TH&TT số 554, tháng 10 năm 2023)*

**Phân tích sai lầm.** Lời giải đã không tìm đúng miền giá trị của $t$ khi đặt $t = 4^{\sqrt{1 - x^2}}$ với $x \in [-1; 1]$. Hơn nữa $f(t) = -57$ khi $t = 8$ hay $4^{\sqrt{1 - x^2}} = 8 \Leftrightarrow 2^{\sqrt{1 - x^2}} = 2^3 \Leftrightarrow \sqrt{1 - x^2} = 3 \Leftrightarrow x^2 = -8$ (không có $x$), như vậy hàm số không nhận giá trị $-57$.

**Lời giải đúng như sau.** Đặt $t = 4^{\sqrt{1 - x^2}}$, khi đó xét $h(x) = \sqrt{1 - x^2}$; $h'(x) = \dfrac{-x}{\sqrt{1 - x^2}} = 0 \Leftrightarrow x = 0$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-12-bbt1.svg' | relative_url }}" alt="Bảng biến thiên của h(x) = sqrt(1 - x^2) trên [-1; 1]">
  <figcaption>Bảng biến thiên của $h(x)$</figcaption>
</figure>

Do đó $0 \le \sqrt{1 - x^2} \le 1 \Rightarrow 4^0 \le 4^{\sqrt{1 - x^2}} \le 4^1 \Rightarrow 1 \le t \le 4$.

Xét hàm số $f(t) = t^2 - 16t + 13$ trên $[1; 4]$ có $f'(t) = 2t - 16$; $f'(t) = 0 \Leftrightarrow t = 8$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-12-bbt2.svg' | relative_url }}" alt="Bảng biến thiên của f(t) = t^2 - 16t + 13 trên [1; 4]">
  <figcaption>Bảng biến thiên của $f(t)$</figcaption>
</figure>

Do đó $\min_{[-1; 1]} y = \min_{[1; 4]} f(t) = -35$ khi $t = 4$ hay $4^{\sqrt{1 - x^2}} = 4 \Leftrightarrow \sqrt{1 - x^2} = 1 \Leftrightarrow x = 0$.

Vậy $\min_{[-1; 1]} y = -35$.

*Nhận xét.* Rất tiếc là không có bạn nào phát hiện được sai lầm trong lời giải bài này.
— *KIHIVI*

---

### Giá trị nào của $a$ để giới hạn là $-\infty$!

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/photos/ill-sai-lam-gioi-han.webp' | relative_url }}" alt="Minh họa mục Sai lầm ở đâu? — Giá trị nào của a để giới hạn là −∞">
</figure>

Trong giờ ôn tập cuối học kì 1 về phần giới hạn hàm số ở lớp 11 Anh, thầy giáo có nêu bài toán sau: *Tìm tất cả các giá trị của số $a$ để*
$$\lim_{x \to +\infty} \frac{(a - 2)x - 4}{\sqrt{x^2 + 1} - x} = -\infty.$$

Sau khi ghi đề bài lên bảng, bạn *Anh Quân* xung phong lên bảng giải, sau đây là lời giải của bạn *Anh Quân*:

Ta có:
$$\lim_{x \to +\infty} \frac{(a - 2)x - 4}{\sqrt{x^2 + 1} - x} = \lim_{x \to +\infty} \frac{x\left(a - 2 - \dfrac{4}{x}\right)}{x\left(\sqrt{1 + \dfrac{1}{x^2}} - 1\right)} = \lim_{x \to +\infty} \frac{a - 2 - \dfrac{4}{x}}{\sqrt{1 + \dfrac{1}{x^2}} - 1}$$
mà $\lim_{x \to +\infty}\left(a - 2 - \dfrac{4}{x}\right) = a - 2$, $\lim_{x \to +\infty}\left(\sqrt{1 + \dfrac{1}{x^2}} - 1\right) = 0$ và $x \to +\infty \Rightarrow x > 0$ nên $\sqrt{1 + \dfrac{1}{x^2}} - 1 > 0, \ \forall x > 0$.

Từ đó, ta có để $\lim_{x \to +\infty} \dfrac{(a - 2)x - 4}{\sqrt{x^2 + 1} - x} = -\infty$ thì $a - 2 < 0 \Leftrightarrow a < 2$. Vậy tất cả các giá trị $a$ cần tìm là $a < 2$.

Trong lúc thầy giáo cùng các bạn trong lớp 11 Anh đang xem xét lời giải của bạn *Anh Quân*, thì bạn *Anh Khoa* ý kiến, em có cách giải khác. Sau đây là lời giải của bạn *Anh Khoa*:

Ta có:
$$\begin{aligned}
\lim_{x \to +\infty} \frac{(a - 2)x - 4}{\sqrt{x^2 + 1} - x}
&= \lim_{x \to +\infty} \frac{\left[(a - 2)x - 4\right]\left(\sqrt{x^2 + 1} + x\right)}{\left(\sqrt{x^2 + 1} - x\right)\left(\sqrt{x^2 + 1} + x\right)} \\
&= \lim_{x \to +\infty} \left\{\left[(a - 2)x - 4\right]\left(\sqrt{x^2 + 1} + x\right)\right\} \\
&= \lim_{x \to +\infty} x^2\left(a - 2 - \frac{4}{x}\right)\left(\sqrt{1 + \frac{1}{x^2}} + 1\right).
\end{aligned}$$
Mà $\lim_{x \to +\infty} x^2 = +\infty$, $\lim_{x \to +\infty}\left(a - 2 - \dfrac{4}{x}\right)\left(\sqrt{1 + \dfrac{1}{x^2}} + 1\right) = (a - 2)2$.

Do đó, để $\lim_{x \to +\infty} \dfrac{(a - 2)x - 4}{\sqrt{x^2 + 1} - x} = -\infty$ thì $(a - 2)2 < 0 \Leftrightarrow a < 2$. Vậy tất cả các giá trị $a$ cần tìm là $a < 2$.

Sau khi bạn *Anh Khoa* giải xong, các bạn trong lớp 11 Anh thấy hai cách giải đều ra đáp số giống nhau, nên đã tỏ thái độ đồng ý với kết quả của hai bạn. Khi thầy giáo hỏi, các em có nghi ngờ gì về kết quả của hai bạn *Anh Quân* và *Anh Khoa* không? Cả lớp trả lời đồng thanh: dạ không ạ, đúng rồi ạ!

**Ý kiến của bạn thế nào?**
— *Nguyễn Anh Vũ (GV THPT chuyên Chu Văn An, Bình Định)*
