---
layout: thtt_article
title: "Bàn tiếp về điều kiện để tứ giác nội tiếp"
slug: "01-ban-tiep-ve-dieu-kien-de-tu-giac-noi-tiep"
section: "Dành cho các bạn Trung học cơ sở"
author: "Ngô Văn Thái (GV Trường Bán công Quỳnh Phụ, Thái Bình)"
issue: 258
month: "12"
year: 1998
magazine_pages: "1"
pages: "1"
lang: vi
permalink: /thtt/258/01-ban-tiep-ve-dieu-kien-de-tu-giac-noi-tiep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/258/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Trên tạp chí TH và TT số 6 năm 1998 trong bài *Tứ giác nội tiếp và ngoại tiếp đường tròn*, tác giả Lê Quốc Hán có viết: *"Hệ thức 6 là điều kiện đủ để tứ giác $ABCD$ nội tiếp được trong một đường tròn"* nhưng chưa chứng minh. Trong bài viết này tôi xin bổ sung bằng hai cách chứng minh mệnh đề đó để các bạn học sinh có thêm tư liệu làm toán.

Trước hết ta hãy phát biểu lại mệnh đề đó dưới dạng cần và đủ:

> *"Điều kiện cần và đủ để tứ giác nội tiếp một đường tròn là chân ba đường vuông góc hạ từ một đỉnh của tứ giác xuống ba cạnh của tam giác tạo bởi ba đỉnh còn lại là thẳng hàng."*

Ở mệnh đề này điều kiện cần chính là nội dung định lí về đường thẳng Simson mà các bạn đã quen thuộc, tôi không chứng minh lại.

Bây giờ ta hãy chứng minh điều kiện đủ:

Cho tứ giác $ABCD$, gọi $H, I, K$ là chân ba đường vuông góc hạ từ $D$ xuống ba cạnh $AB, AC, BC$ theo thứ tự. Biết $H, I, K$ thẳng hàng, chứng minh tứ giác $ABCD$ nội tiếp trong một đường tròn.

### Cách chứng minh thứ nhất

Vì $H, I, K$ thẳng hàng mà $I$ nằm trong góc $ABC$ nên $I$ nằm giữa $H$ và $K$. Dựng đường tròn $(T)$ đi qua ba điểm $A, B, C$.

- Nếu $D$ thuộc đường tròn $(T)$ mệnh đề được chứng minh.
- Nếu $D$ không thuộc đường tròn $(T)$ thì $D$ nằm trong hoặc $D$ nằm ngoài đường tròn $(T)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/258/figures/fig-01-cach-1.svg' | relative_url }}" alt="Hình minh họa Cách chứng minh thứ nhất: đường tròn (T) ngoại tiếp tam giác ABC và điểm D nằm trong (T)">
  <figcaption>Minh họa Cách chứng minh thứ nhất (trường hợp $D$ nằm trong đường tròn $(T)$).</figcaption>
</figure>

**Xét trường hợp $D$ nằm trong đường tròn $(T)$:**

Kéo dài $ID$ cắt đường tròn $(T)$ ở $D_1$ ($D_1$ và $I$ khác phía so với $D$). Gọi $Hx, Ky$ là hai tia nằm trên đường thẳng $AB, BC$ và $Hx, Ky$ cùng nằm ở nửa mặt phẳng chứa $D_1$ và $D$ so với bờ là đường thẳng $HK$. Từ $D_1$ hạ đường vuông góc với $AB, BC$ lần lượt tại $H_1, K_1$ ($D_1H_1 \parallel DH$, $D_1K_1 \parallel DK$) suy ra $H_1 \in Hx$, $K_1 \in Ky$ nên hai điểm $H_1, K_1$ thuộc nửa mặt phẳng chứa $D_1$ và $D$ bờ là đường thẳng $HK$. Do đó đoạn thẳng $H_1K_1$ không cắt đường thẳng $HK$ $(1)$.

Mặt khác $I$ là điểm nằm giữa $HK$, $I$ nằm trong góc $HDK$ suy ra $I$ nằm trong góc $H_1D_1K_1$.

Vì tứ giác $ABCD_1$ nội tiếp đường tròn $(T)$, theo định lí về đường thẳng Simson ba điểm $H_1, I, K_1$ thẳng hàng và $I$ nằm giữa $H_1, K_1$; điều này chứng tỏ đoạn $H_1K_1$ cắt đường thẳng $HK$ tại $I$, mâu thuẫn với $(1)$.

*Trường hợp $D$ nằm ngoài đường tròn $(T)$* ta chứng minh tương tự cũng dẫn tới mâu thuẫn.

### Cách chứng minh thứ hai

Dựng hai đường tròn đường kính $AD, CD$. Hai đường tròn này cắt nhau ở điểm thứ hai khác $D$ là $I$.

Đường tròn đường kính $AD$ cắt đường thẳng $AB$ ở $H$. Đường tròn đường kính $CD$ cắt đường thẳng $BC$ ở $K$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/258/figures/fig-01-cach-2.svg' | relative_url }}" alt="Hình minh họa Cách chứng minh thứ hai: hai đường tròn đường kính AD và CD">
  <figcaption>Minh họa Cách chứng minh thứ hai (dựng hai đường tròn đường kính $AD$ và $CD$).</figcaption>
</figure>

Dễ thấy rằng $H, I, K$ chính là chân ba đường vuông góc hạ từ $D$ xuống ba cạnh của $\triangle ABC$.

Theo giả thiết $H, I, K$ thẳng hàng, xét tứ giác nội tiếp $HAID$ có:
$$\widehat{HAD} = \widehat{HID} \quad (\text{hoặc } \widehat{HAD} + \widehat{HID} = 180^\circ)$$
mà $\widehat{HID} = \widehat{IKD} + \widehat{IDK}$.

Từ đó $\widehat{HID} = \widehat{KCD}$ (hoặc $\widehat{HID} + \widehat{KCD} = 180^\circ$).

Suy ra $\widehat{BCD} + \widehat{DAB} = 180^\circ$. Vậy tứ giác $ABCD$ nội tiếp một đường tròn.
