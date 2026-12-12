---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Bài toán 69 & Đề bài toán 71"
slug: "11-du-lich-the-gioi-qua-cac-bai-toan-hay-69"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu"
issue: 540
month: 6
year: 2022
magazine_pages: "45"
pages: "45"
lang: vi
permalink: /thtt/540/11-du-lich-the-gioi-qua-cac-bai-toan-hay-69/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/540/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Du lịch thế giới qua các bài toán hay">
</figure>

## Giải bài toán 69 (USAMO, 1978)

**Đề bài.** Giả sử $x$ là nghiệm của phương trình:

$$(3 + 2\sqrt{2})^x = (\sqrt{2} - 1)^x + 3.$$

Chứng minh rằng khi đó $x$ cũng là nghiệm của phương trình:

$$(\sqrt{2} + 1)^x = 2\cos\frac{\pi}{9}.$$

**Lời giải.** *(Như Hoàng)*

Nhận xét $3 + 2\sqrt{2} = (\sqrt{2} + 1)^2$ và $\sqrt{2} - 1 = \frac{1}{\sqrt{2} + 1}$, phương trình đã cho tương đương với:

$$(\sqrt{2} + 1)^{2x} = \frac{1}{(\sqrt{2} + 1)^x} + 3. \quad (*)$$

Đặt $2t = (\sqrt{2} + 1)^x > 0$, phương trình $(*)$ trở thành:

$$4t^2 = \frac{1}{2t} + 3 \iff 4t^3 - 3t = \frac{1}{2}. \quad (**)$$

Xét các nghiệm $t \in (-1; 1)$ của $(**)$ bằng cách đặt $t = \cos\alpha$ với $\alpha \in (0; \pi)$:

$$4\cos^3\alpha - 3\cos\alpha = \frac{1}{2} \iff \cos 3\alpha = \frac{1}{2} \iff 3\alpha = \pm\frac{\pi}{3} + k2\pi \iff \alpha = \pm\frac{\pi}{9} + \frac{k2\pi}{3}, \quad k \in \mathbb{Z}.$$

Do $\alpha \in (0; \pi)$ nên $\alpha \in \left\{\frac{\pi}{9}; \frac{5\pi}{9}; \frac{7\pi}{9}\right\}$, cho ta ba nghiệm phân biệt của phương trình bậc ba $(**)$ là:

$$t_1 = \cos\frac{\pi}{9}, \qquad t_2 = \cos\frac{5\pi}{9}, \qquad t_3 = \cos\frac{7\pi}{9}.$$

Vì $(**)$ là phương trình bậc ba nên tập nghiệm của nó chính là $\{t_1, t_2, t_3\}$. Do $t_2 < 0$ và $t_3 < 0$ không thỏa mãn điều kiện $t > 0$, nên duy nhất $t = t_1 = \cos\frac{\pi}{9}$ được nhận, tức là:

$$(\sqrt{2} + 1)^x = 2\cos\frac{\pi}{9}.$$

*Nhận xét.* Bạn Lê Ngô Nhật Huy (111A, khu phố 1, phường 7, đường Hùng Vương, TP. Bến Tre, Bến Tre) cũng có lời giải đúng.

## Bài tập đề nghị — Bài toán 71

**BÀI TOÁN 71.** Cho elip có phương trình:

$$\frac{(x - 19)^2}{19} + \frac{(y - 98)^2}{98} = 1998.$$

Gọi $R_1, R_2, R_3, R_4$ lần lượt là diện tích các phần của elip nằm trong các góc phần tư thứ nhất, thứ hai, thứ ba, thứ tư tương ứng trên đồ thị. Hãy xác định giá trị $R_1 - R_2 + R_3 - R_4$.

*(Khánh Hữu, Hà Nội)*
