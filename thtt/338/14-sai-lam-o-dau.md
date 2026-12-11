---
layout: thtt_article
title: "Giải đáp bài: Phương trình có nghiệm duy nhất ư? & Có hợp lí không?"
slug: "14-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển, Thái Nhật Phượng"
issue: 338
month: "08"
year: 2005
magazine_pages: "29"
pages: "29"
lang: vi
permalink: /thtt/338/14-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/338/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp bài: PHƯƠNG TRÌNH CÓ NGHIỆM DUY NHẤT Ư?
*(Đề đăng ở THTT số 336, tháng 6 năm 2005)*

Bài giải đã cho đáp số sai $m \ge \dfrac{3}{8}$! Nguyên nhân dẫn đến sai lầm là việc nhận xét:

*"PT $x^2 + (x + 1)^2 = \dfrac{m}{x^2 + x + 1}$ (1) có nghiệm duy nhất khi PT $2t^2 - t = m$ (2) có nghiệm duy nhất với $t \ge \dfrac{3}{4}$ (!)"*

Rõ ràng nếu có một giá trị của $t$ mà $t > \dfrac{3}{4}$ thì theo cách đặt $t = x^2 + x + 1$ tương ứng sẽ có hai giá trị của $x$ thỏa mãn ràng buộc đó, dẫn đến PT ban đầu không thể có nghiệm duy nhất được.

Để khắc phục sai lầm ta phải thêm điều kiện PT (ẩn $x$): $x^2 + x + (1 - t) = 0$ có nghiệm duy nhất, khi đó phải có biệt thức $\Delta = 1 - 4(1 - t) = 0 \Leftrightarrow t = \dfrac{3}{4}$, lúc đó $x = -\dfrac{1}{2}$ là nghiệm duy nhất của PT (1) và $m = \dfrac{3}{8}$ là giá trị cần tìm.

Một số bạn giải lại bài toán bằng cách xét điều kiện cần và đủ sau khi đã nhận xét rằng PT (1) có nghiệm $x = x_0$ thì nó cũng nhận $x = (-1 - x_0)$ làm nghiệm, cũng đi đến đáp số đúng. Các bạn sau có đáp án tốt hơn cả: Nguyễn Mạnh Hưng (9B, THCS Từ Sơn, Bắc Ninh), Nguyễn Văn Hậu (11A1, THPT Yên Dũng II, Bắc Giang), Lê Công Truyền (11A1, THPT chuyên Vĩnh Phúc), Nguyễn Đình Tuấn (11PT3, THPT Nguyễn Huệ, Hà Tây), Lê Thị Tương (11B1, THPT Hoằng Hóa II, Thanh Hóa).

*NGỌC HIỂN*

---

## CÓ HỢP LÍ KHÔNG?

Gặp bài toán *"Cho tam giác $ABC$ vuông tại $A$, $AC = b$, $AB = c$. $M$ là một điểm trên cạnh $BC$. Gọi $E$ và $F$ lần lượt là tâm đường tròn ngoại tiếp tam giác $ABM$ và tam giác $ACM$. Xác định vị trí của $M$ để diện tích $\triangle AEF$ nhỏ nhất. Tính giá trị nhỏ nhất đó theo $b, c$"*, có một bạn đã giải như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/338/figures/sai-lam-338-co-hop-li.svg' | relative_url }}" alt="Hình vẽ mục Sai lầm ở đâu — Có hợp lí không?">
  <figcaption>Hình vẽ minh họa bài toán trong lời giải</figcaption>
</figure>

Dựng $AH \perp BC$ ($H \in BC$).

Ta có $\widehat{AEM} = 2\widehat{ABM}$, $\widehat{AFM} = 2\widehat{ACM}$, suy ra $\widehat{AEM} + \widehat{AFM} = 2(\widehat{ABM} + \widehat{ACM}) = 180^\circ$.

$\Rightarrow \widehat{EAF} = \widehat{EMF} = 90^\circ$, do đó tứ giác $AEMF$ nội tiếp trong đường tròn đường kính $EF$.

Ta thấy diện tích

$$S(AEF) = \frac{1}{2}S(AEMF) = \frac{1}{4}AM \cdot EF \ge \frac{1}{4}AM^2 \ge \frac{1}{4}AH^2 = \frac{1}{4}\left(\frac{b^2 c^2}{b^2 + c^2}\right).$$

Đẳng thức xảy ra $\Leftrightarrow M$ trùng với $H$. Do đó giá trị nhỏ nhất của $S(AEF)$ là $\dfrac{b^2 c^2}{4(b^2 + c^2)}$, đạt được khi và chỉ khi $M$ trùng với $H$.

Cách giải trên có hợp lí không? Lời giải của bạn như thế nào?

*THÁI NHẬT PHƯỢNG (GV THCS Cam Nghĩa, Cam Ranh, Khánh Hòa)*
