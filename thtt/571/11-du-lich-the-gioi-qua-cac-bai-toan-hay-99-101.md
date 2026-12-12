---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Giải bài toán 99 – Đề bài toán 101)"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-99-101"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 571
month: 1
year: 2025
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/571/du-lich-the-gioi-qua-cac-bai-toan-hay-99-101/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## BÀI TOÁN 99 *(Thi vô địch Quốc gia Hungari, 2000)*

*Gọi $X, Y, Z$ là chân các đường phân giác của tam giác $ABC$. Đường tròn ngoại tiếp tam giác $XYZ$ cắt các cạnh $AB, BC, CA$ tạo thành ba đoạn thẳng. Chứng minh rằng tổng hai trong số ba độ dài đoạn thẳng này bằng độ dài đoạn thẳng thứ ba.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/figures/fig-11-1.svg' | relative_url }}" alt="Hình vẽ lời giải Bài toán 99">
</figure>

Đặt $\overline{BC} = a,\ \overline{CA} = b,\ \overline{AB} = c,\ x = \overline{PX},\ y = \overline{QY},\ z = \overline{RZ}$ với $a, b, c > 0$. Theo tính chất đường phân giác ta có:
$$\overline{YA} = \frac{bc}{c + a},\qquad \overline{AZ} = \frac{bc}{a + b}.$$

Từ đó:
$$\overline{QA} = \overline{YA} - \overline{YQ} = \frac{bc}{c + a} + y,\qquad \overline{AR} = \overline{AZ} - \overline{RZ} = \frac{bc}{a + b} - z.$$

Theo phương tích của điểm $A$ đối với đường tròn $(XYZ)$ ta có $\overline{AQ} \cdot \overline{AY} = \overline{AR} \cdot \overline{AZ}$:
$$\frac{bc}{c + a}\left(\frac{bc}{c + a} + y\right) = \frac{bc}{a + b}\left(\frac{bc}{a + b} - z\right).$$

Khai triển và nhân hai vế với $\dfrac{a}{bc}$ ta được:
$$\frac{a}{c + a} y + \frac{a}{a + b} z = \frac{abc}{(a + b)^2} - \frac{abc}{(c + a)^2} \quad (1).$$

Tương tự ta có:
$$\frac{b}{a + b} z + \frac{b}{b + c} x = \frac{abc}{(b + c)^2} - \frac{abc}{(a + b)^2} \quad (2),$$
$$\frac{c}{b + c} x + \frac{c}{c + a} y = \frac{abc}{(c + a)^2} - \frac{abc}{(b + c)^2} \quad (3).$$

Cộng theo vế (1), (2), (3) ta được:
$$\left(\frac{b}{b + c} + \frac{c}{b + c}\right)x + \left(\frac{a}{c + a} + \frac{c}{c + a}\right)y + \left(\frac{a}{a + b} + \frac{b}{a + b}\right)z = 0 \iff x + y + z = 0.$$

Suy ra hai trong ba đại lượng $x, y, z$ cùng dấu và trái dấu với đại lượng thứ ba. Do đó tổng giá trị tuyệt đối của hai đại lượng đó bằng giá trị tuyệt đối của đại lượng thứ ba (đpcm).

*Nhận xét:* Rất tiếc Tòa soạn không nhận được lời giải nào cho bài toán này. — **Như Hoàng**

## BÀI TẬP ĐỀ NGHỊ

*Bạn đọc gửi lời giải về Tòa soạn trước ngày 28/2/2025.*

**Bài toán 101.** Cho phương trình bậc ba
$$x^3 + \square x^2 + \square x + \square = 0.$$
Bạn $F$ và bạn $T$ chơi một trò chơi gồm ba lượt; ở mỗi lượt trước tiên bạn $F$ chọn một số thực, sau đó bạn $T$ điền số thực đó vào một trong ba ô trống trong phương trình. Sau ba lượt, trò chơi kết thúc. Bạn $F$ thắng nếu phương trình cuối có ba nghiệm nguyên phân biệt, ngược lại bạn $T$ thắng. Theo em, ai có chiến lược chiến thắng?
— *Khánh Hữu (Hà Nội)*
