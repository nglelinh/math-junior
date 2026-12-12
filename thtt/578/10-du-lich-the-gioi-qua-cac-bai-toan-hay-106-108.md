---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay – Giải bài toán 106 và Đề bài toán 108"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-106-108"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng, Khánh Hữu"
issue: 578
month: 8
year: 2025
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/578/du-lich-the-gioi-qua-cac-bai-toan-hay-106-108/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/578/photos/sec-dulich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải Bài toán 106

**Bài toán 106.** Các số $$1000, 1001, \dots, 2999$$ được viết trên một cái bảng. Mỗi lần được phép xóa hai số, chẳng hạn $$a$$ và $$b$$, và thay chúng bởi số $$\frac{1}{2}\min(a, b)$$. Sau $$1999$$ lần thực hiện như vậy trên bảng còn đúng một số $$c$$. Chứng minh $$c < 1$$.

**Lời giải.** *(Như Hoàng, Hà Nội)*

Do tính chất đối xứng ta có thể giả sử $$a \le b$$. Khi đó $$\frac{1}{2}\min(a, b) = \frac{a}{2}$$.

Ta có:

$$
\frac{1}{a} + \frac{1}{b} \le \frac{2}{a} = \frac{1}{\frac{a}{2}},
$$

từ đây suy ra tổng nghịch đảo của tất cả các số trên bảng là đại lượng không giảm sau mỗi bước biến đổi.

Ban đầu tổng này là:

$$
S = \frac{1}{1000} + \frac{1}{1001} + \dots + \frac{1}{2999} \le \frac{1}{c},
$$

trong đó $$\frac{1}{c}$$ là tổng sau cùng. Chú ý rằng với mọi $$1 \le k \le 999$$ thì:

$$
\frac{1}{2000 - k} + \frac{1}{2000 + k} = \frac{4000}{2000^2 - k^2} > \frac{4000}{2000^2} = \frac{1}{1000}.
$$

Sắp xếp ghép cặp các số hạng trong $$S$$, ta được:

$$
\frac{1}{c} \ge \frac{1}{1000} + \left(\frac{1}{1001} + \frac{1}{2999}\right) + \left(\frac{1}{1002} + \frac{1}{2998}\right) + \dots + \left(\frac{1}{1999} + \frac{1}{2001}\right) + \frac{1}{2000} > \frac{1}{1000} \times 1000 + \frac{1}{2000} > 1.
$$

Do đó $$c < 1$$ (đpcm).

*Nhận xét:* Ghi nhận bạn Nguyễn Hùng Cường (Bình Định) có lời giải đúng bằng phương pháp phản chứng.

---

## Đề Bài toán 108

**Bài toán 108.** Cho hai dãy số thực $$x_1, x_2, \dots$$ và $$y_1, y_2, \dots$$ được xác định như sau:

$$
x_1 = y_1 = \sqrt{3}, \qquad x_{n+1} = x_n + \sqrt{1 + x_n^2}, \qquad y_{n+1} = \frac{y_n}{1 + \sqrt{1 + y_n^2}}
$$

với mọi $$n \ge 1$$. Chứng minh rằng $$2 < x_n y_n < 3$$ với mọi $$n > 1$$.

*(Khánh Hữu, Hà Nội)*
