---
layout: thtt_article
title: "Giải đáp thắc mắc: Hai tiếp tuyến vuông góc với parabol"
slug: "05-giai-dap-thac-mac-parabol-tiep-tuyen-vuong-goc"
section: "Giải đáp thắc mắc"
author: "Nguyễn Anh Dũng"
issue: 368
month: "02"
year: 2008
magazine_pages: "8"
pages: "8"
lang: vi
permalink: /thtt/368/05-giai-dap-thac-mac-parabol-tiep-tuyen-vuong-goc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/368/photos/banner-giaidap.webp' | relative_url }}" alt="Chuyên mục Giải đáp thắc mắc">
</figure>

*LTS. Để giúp cho các bạn lớp 12 ôn thi tốt nghiệp THPT và thi vào Đại học, Cao đẳng, từ số này Tạp chí mở thêm chuyên mục này. Rất mong sự hưởng ứng của các bạn. Sau đây, xin giới thiệu câu hỏi của bạn Nguyễn Thị Thùy Linh lớp 12A trường Phổ thông chuyên Ngoại ngữ Hà Nội.*

### Câu hỏi

*Trong mặt phẳng với hệ tọa độ Descartes vuông góc cho parabol có phương trình $y^2 = 4x$ $(P)$. Giả sử $A, B$ là hai điểm thay đổi trên $(P)$ sao cho các tiếp tuyến tại $A$ và $B$ vuông góc với nhau. Chứng minh rằng đường thẳng $AB$ luôn đi qua một điểm cố định.*

### Trả lời

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/368/figures/fig-05-01.svg' | relative_url }}" alt="Parabol y^2 = 4x với hai tiếp tuyến vuông góc cắt nhau tại M trên đường chuẩn">
</figure>

Giả sử tung độ của các điểm $A, B$ lần lượt là $a, b$ thì $A\!\left(\dfrac{a^2}{4};\, a\right)$, $B\!\left(\dfrac{b^2}{4};\, b\right)$ với $a \ne b$.

PT tiếp tuyến với $(P)$ tại $A$ và $B$ lần lượt là:

$$2x - ay + \frac{a^2}{2} = 0 \quad (d_1); \qquad 2x - by + \frac{b^2}{2} = 0 \quad (d_2).$$

Các vectơ pháp tuyến của $d_1$ và $d_2$ lần lượt là $\vec{n}_1 = (2;\, -a)$, $\vec{n}_2 = (2;\, -b)$.

Vì $d_1 \perp d_2$ nên $\vec{n}_1 \cdot \vec{n}_2 = 0 \Leftrightarrow ab = -4$.

Ta có PT đường thẳng $AB$:

$$\frac{x - \dfrac{a^2}{4}}{\dfrac{b^2}{4} - \dfrac{a^2}{4}} = \frac{y - a}{b - a} \Leftrightarrow 4x - (a + b)y + ab = 0.$$

Thay $ab = -4$, ta được $4x - (a + b)y - 4 = 0$.

Dễ dàng thấy đường thẳng $AB$ luôn đi qua điểm cố định $(1;\, 0)$ (là tiêu điểm của parabol).

**Lưu ý.** Ta có thể chứng minh tổng quát rằng: Nếu $A, B$ là hai điểm thay đổi trên một parabol bất kì sao cho các tiếp tuyến tại $A, B$ vuông góc với nhau, thì đường thẳng $AB$ luôn đi qua tiêu điểm của parabol. Hơn nữa, nếu $M$ là giao của hai tiếp tuyến đó thì $M$ nằm trên đường chuẩn của parabol (xem hình vẽ).
