---
layout: thtt_article
title: "Phương trình logarit vô nghiệm? & Giải đáp bài «Kì lạ!»"
slug: "13-sai-lam-o-dau-phuong-trinh-logarit-vo-nghiem"
section: "Sai lầm ở đâu?"
author: "Dương Thị Xuân An (GV trường THPT chuyên Bến Tre), Ngọc Hiển"
issue: 386
month: "08"
year: 2009
magazine_pages: "28"
pages: "28"
lang: vi
permalink: /thtt/386/13-sai-lam-o-dau-phuong-trinh-logarit-vo-nghiem/
---

## Phương trình logarit vô nghiệm?

*Dương Thị Xuân An (GV trường THPT chuyên Bến Tre)*

**Đề bài.** Giải phương trình

$$\log_2 x + \log_3 x = \log_3 2 \cdot \log_4 36.$$

**Lời giải của một học sinh.**

Điều kiện: $x > 0$.

Phương trình đã cho tương đương với:

$$\log_2 x + \log_3 x = \log_3 2 \cdot \left(\frac{1}{2} \cdot 2\log_2 6\right)$$

$$\Leftrightarrow \log_2 x + \log_3 x = \log_3 6.$$

Chú ý rằng $\log_3 6 = 1 + \log_3 2 = \log_2 2 + \log_3 2$, ta biến đổi tiếp:

$$\log_2 x - \log_2 2 = \log_3 2 - \log_3 x$$

$$\Leftrightarrow \log_2 \frac{x}{2} = -\log_3 \frac{x}{2}$$

$$\Leftrightarrow \frac{1}{\log_{\frac{x}{2}} 2} = -\frac{1}{\log_{\frac{x}{2}} 3}$$

$$\Leftrightarrow \log_{\frac{x}{2}} 3 = -\log_{\frac{x}{2}} 2$$

$$\Leftrightarrow \log_{\frac{x}{2}} 3 + \log_{\frac{x}{2}} 2 = 0$$

$$\Leftrightarrow \log_{\frac{x}{2}} 6 = 0 \Leftrightarrow 6 = \left(\frac{x}{2}\right)^0 \Leftrightarrow 6 = 1 \quad (\text{vô lí}).$$

Vậy phương trình đã cho vô nghiệm.

Theo bạn, có vấn đề gì trong lời giải trên không? Còn lời giải của bạn như thế nào?

---

## Giải đáp bài «Kì lạ!»

*(Đề đăng trên THTT số 383, tháng 5 năm 2009)* — *Ngọc Hiển*

Sai lầm của tác giả trong lời giải thứ hai là việc công nhận đường thẳng $d_2: y = \frac{1}{3}x$ là tiếp tuyến của hyperbol $(H): \frac{x^2}{9} - \frac{y^2}{1} = 1$.

Nguyên nhân dẫn đến sai lầm này là khi sử dụng điều kiện

$$A^2 a^2 - B^2 b^2 = C^2$$

để đường thẳng $Ax + By + C = 0$ tiếp xúc với hyperbol $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$, tác giả đã quên mất điều kiện $C \neq 0$.

Với $k = \frac{1}{3}$, ta có $C^2 = (1 - 3k)^2 = 0$. Khi đó đường thẳng $d_2: y = \frac{1}{3}x$ chính là một **đường tiệm cận** của hyperbol $(H)$, chứ không phải là tiếp tuyến của $(H)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/386/figures/13-hyperbol.svg' | relative_url }}" alt="Đồ thị hyperbol x^2/9 - y^2 = 1 cùng đường tiệm cận y = x/3">
  <figcaption>Đường thẳng $d_2: y = \frac{1}{3}x$ là đường tiệm cận của hyperbol $(H): \frac{x^2}{9} - y^2 = 1$, không phải tiếp tuyến.</figcaption>
</figure>

Như vậy, cách giải trong sách tham khảo đã nêu là hoàn toàn đúng.

*Các bạn đọc giải đúng sớm nhất:* Đinh Vân Anh, Nguyễn Thế Linh (Hà Nội), Trần Thị Ngọc An (Nghệ An), Nguyễn Quốc Trình (Quảng Ngãi), Lê Phúc Lữ (Bến Tre).
