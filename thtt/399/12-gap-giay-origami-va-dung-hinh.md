---
layout: thtt_article
title: "Gấp giấy (Origami) và dựng hình"
slug: "12-gap-giay-origami-va-dung-hinh"
section: "Toán học & đời sống"
author: "Đoàn Quỳnh (Hà Nội) – Phan Thị Minh Nguyệt (NXBGD Việt Nam)"
issue: 399
month: "09"
year: 2010
magazine_pages: "29–31"
pages: "29–31"
lang: vi
permalink: /thtt/399/12-gap-giay-origami-va-dung-hinh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/photos/header-thds.webp' | relative_url }}" alt="Toán học & Đời sống">
</figure>

Từ *"Origami"* tiếng Nhật có nghĩa là *"gấp giấy"*. Chủ yếu nó là một vấn đề của nghệ thuật. Nhưng đứng về góc độ toán học, ta có thể nhìn nhận *"gấp giấy"* như một thuật toán dựng hình trong mặt phẳng như sau:

Khi gấp tờ giấy một lần rồi mở ra, ta được một vết hằn trên giấy gọi là nếp gấp mà ta coi là một đường thẳng trong mặt phẳng tờ giấy. Đường thẳng đó ta gọi là *"đường thẳng dựng được"* (bằng cách gấp giấy). Giao điểm của hai đường thẳng dựng được gọi là *"điểm dựng được"*.

Bằng cách gấp giấy như thế, ta thừa nhận có thể làm các điều sau:

**1)** *Đường thẳng qua hai điểm dựng được là đường thẳng dựng được* (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/figures/12-hinh-1.svg' | relative_url }}" alt="Hình 1 — Đường thẳng qua hai điểm dựng được">
  <figcaption>Hình 1</figcaption>
</figure>

**2)** *Đường trung trực của đoạn thẳng nối hai điểm phân biệt dựng được $A, B$ (còn gọi là đoạn thẳng dựng được) là đường thẳng dựng được* (gấp giấy sao cho $A$ đến trùng với $B$, Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/figures/12-hinh-2.svg' | relative_url }}" alt="Hình 2 — Đường trung trực đoạn AB">
  <figcaption>Hình 2</figcaption>
</figure>

Từ hai điều đó suy ra trung điểm của đoạn thẳng nối hai điểm phân biệt dựng được $A, B$ là một điểm dựng được; vì theo 1), đường thẳng $AB$ dựng được, theo 2), đường trung trực của đoạn $AB$ dựng được nên giao của hai đường thẳng này, tức trung điểm của đoạn $AB$, là điểm dựng được.

**3)** *Mỗi đường phân giác của góc tạo bởi hai đường thẳng dựng được, phân biệt, cắt nhau là một đường thẳng dựng được* (gấp giấy sao cho nếp gấp đi qua giao điểm $O$ của hai đường thẳng và đưa một điểm khác $O$ của một đường thẳng đến nằm trên đường thẳng kia, Hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/figures/12-hinh-3.svg' | relative_url }}" alt="Hình 3 — Đường phân giác của hai đường thẳng cắt nhau">
  <figcaption>Hình 3</figcaption>
</figure>

**4)** *Đường thẳng đi qua điểm dựng được $A$ vuông góc với đường thẳng dựng được $d$ là một đường thẳng dựng được* (gấp giấy sao cho nếp gấp đi qua $A$ (nhưng khác $d$ nếu $A$ thuộc $d$) và đưa một điểm nào đó của đường thẳng $d$ đến trùng một điểm khác thuộc đường thẳng đó, Hình 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/figures/12-hinh-4.svg' | relative_url }}" alt="Hình 4 — Đường thẳng qua A vuông góc với d">
  <figcaption>Hình 4</figcaption>
</figure>

**Nhận xét.** Từ bốn điều trên suy ra:
- Cho điểm dựng được $A$ và đường thẳng dựng được $d$ không đi qua $A$ thì đường thẳng đi qua $A$ song song với $d$ là đường thẳng dựng được (dựng đường thẳng $d'$ qua $A$ vuông góc với $d$, rồi dựng đường thẳng vuông góc với $d'$ tại $A$);
- Cho ba điểm dựng được $A, B, C$ không thẳng hàng thì điểm $D$ sao cho tứ giác $ABCD$ là một hình bình hành là một điểm dựng được;
- Cho hai điểm phân biệt dựng được $A, B$ thì điểm $C$ sao cho $B$ là trung điểm của đoạn $AC$ là một điểm dựng được (dựng bình hành $BADE$ rồi dựng đường thẳng qua $E$ song song với $DB$ cắt đường thẳng $AB$ tại $C$ cần dựng). Từ đó suy ra điểm đối xứng của một điểm dựng được qua một đường thẳng dựng được là một điểm dựng được.
- Cho hai điểm phân biệt dựng được $A, B$, cho điểm dựng được $A'$ trên đường thẳng dựng được $d$ thì các điểm $B', B''$ trên đường thẳng $d$ sao cho $A'B' = A'B'' = AB$ là các điểm dựng được. Thật vậy:
  - Khi $A$ trùng với $A'$: Nếu $B$ thuộc $d$ thì $B'$ trùng với $B$, còn $B''$ là điểm sao cho $A'$ là trung điểm của $B'B''$; nếu $B$ không thuộc $d$ thì dựng các đường phân giác $m', m''$ của góc giữa $d$ và đường thẳng $AB$, dựng các đường thẳng qua $B$ vuông góc với $m', m''$, chúng cắt $d$ theo thứ tự tại các điểm $B', B''$ cần dựng;
  - Khi $A$ khác $A'$: Nếu $A, B, A'$ không thẳng hàng, dựng bình hành $A'ABB_1$ thì $A'B_1 = AB$ và đưa về trường hợp trên; nếu $A, B, A'$ thẳng hàng, dựng hình bình hành $ABB_1A_1$ được $A_1B_1 = AB$ mà $A_1, B_1, A'$ không thẳng hàng và đưa về trường hợp vừa xét.
- Cho hai đường thẳng dựng được phân biệt cắt nhau $d_1, d_2$; cho điểm dựng được $O$ trên đường thẳng dựng được $d$ thì các đường thẳng $d', d''$ đi qua $O$ sao cho các góc giữa các cặp đường thẳng $d$ với $d'$, $d$ với $d''$, $d_1$ với $d_2$ bằng nhau là các đường thẳng dựng được.

Bây giờ ta thừa nhận thêm bằng cách gấp giấy ta có điều 5) sau đây:

**5)** *Cho hai điểm phân biệt dựng được $A, B$ và đường thẳng dựng được $d$ không đi qua $A$ thì đường thẳng $m$ qua $B$ sao cho điểm đối xứng của $A$ qua $m$ là một điểm thuộc $d$ (nếu có $m$ như thế) là một đường thẳng dựng được* (gấp giấy sao cho nếp gấp đi qua $B$ và đưa $A$ đến nằm trên $d$, Hình 5).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/figures/12-hinh-5.svg' | relative_url }}" alt="Hình 5 — Tiên đề 5 Origami">
  <figcaption>Hình 5</figcaption>
</figure>

Để ý rằng nếu có đường thẳng $m$ thì điểm đối xứng của $A$ qua $m$ là điểm $A'$ thuộc $d$ mà $BA' = BA$, tức là $A'$ là một giao điểm của $d$ với đường tròn tâm $B$ bán kính bằng $BA$. Về mặt hình học, cũng có thể nói $m$ là tiếp tuyến qua $B$ của parabol nhận $A$ làm tiêu điểm và $d$ làm đường chuẩn. Từ các điều 1)–5), ta đi đến kết luận: *Mọi bài toán dựng hình dựng được bằng thước và compa đều dựng được bằng gấp giấy (thỏa mãn năm điều từ 1 đến 5) và ngược lại.*

Hơn nữa, ta thừa nhận thêm bằng cách gấp giấy, ta có điều 6) sau đây:

**6)** *Cho hai điểm phân biệt dựng được $A, B$ và hai đường thẳng dựng được $d_1, d_2$ (giả sử $A$ không thuộc $d_1$ và $B$ không thuộc $d_2$) thì đường thẳng $m$ sao cho điểm đối xứng của $A$ qua $m$ thuộc $d_1$ và điểm đối xứng của $B$ qua $m$ thuộc $d_2$ (nếu có đường thẳng $m$ như thế) là một đường thẳng dựng được* (gấp giấy đưa $A$ đến nằm trên $d_1$ và đồng thời đưa $B$ đến nằm trên $d_2$, Hình 6).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/figures/12-hinh-6.svg' | relative_url }}" alt="Hình 6 — Tiên đề 6 Origami">
  <figcaption>Hình 6</figcaption>
</figure>

Khi đó, có những bài toán dựng hình không dựng được bằng thước và compa nhưng lại dựng được bằng cách gấp giấy, chẳng hạn hai bài toán nổi tiếng là **bài toán chia ba một góc tùy ý** và **bài toán gấp đôi khối lập phương**.

### 1. Bài toán chia ba một góc tùy ý

*Cho góc tạo bởi hai đường thẳng phân biệt dựng được $Ou, Ov$, cần dựng đường thẳng $Ow$ sao cho $\widehat{uOw} = \dfrac{1}{3}\widehat{uOv}$.*

Dễ dàng giải cho trường hợp góc $\widehat{uOv}$ vuông, ta chỉ cần giải cho trường hợp $\widehat{uOv}$ nhọn. Muốn thế, trên đường thẳng vuông góc với $Ou$ tại $O$ lấy điểm $A$ khác $O$ ($A$ nằm cùng phía với tia $Ov$ đối với đường thẳng $Ou$), dựng trung điểm $B$ của $OA$, dựng đường thẳng $d$ qua $B$ song song với $Ou$, rồi theo 6), dựng đường thẳng $m$ sao cho điểm $A'$ đối xứng của $A$ qua $m$ thuộc $Ov$ và điểm $O'$ đối xứng của $O$ qua $m$ thuộc $d$ sao cho tia $OO'$ nằm trong góc nhọn $\widehat{uOv}$. Bạn đọc hãy chứng minh rằng đường thẳng qua $O$ vuông góc với $m$, tức đường thẳng $OO'$, là đường thẳng $Ow$ cần dựng, nghĩa là $\widehat{uOO'} = \dfrac{1}{3}\widehat{uOv}$ (Hình 7).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/figures/12-hinh-7.svg' | relative_url }}" alt="Hình 7 — Chia ba một góc tùy ý bằng gấp giấy">
  <figcaption>Hình 7</figcaption>
</figure>

### 2. Bài toán gấp đôi khối lập phương

*Dựng một khối lập phương có thể tích gấp đôi thể tích của một khối lập phương cho trước.*

Bài toán này đưa về việc dựng một đoạn thẳng có độ dài bằng $\sqrt[3]{2}$ (khi đã dựng được đoạn thẳng có độ dài bằng $1$). Điều này không thực hiện được bằng thước và compa, nhưng có thể dựng được bằng cách gấp giấy qua miêu tả sau đây (của Peter Messer, Hình 8).

($ABCD$ là hình vuông bất kì, $a$ là độ dài ta đặt sau khi gấp. Từ đó, dựng được $\sqrt[3]{2}$ là đoạn thẳng tỉ lệ thứ tư của ba đoạn thẳng đã dựng được: $a\sqrt[3]{2}$, $a$ và $1$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/figures/12-hinh-8.svg' | relative_url }}" alt="Hình 8 — Cách gấp giấy dựng căn bậc ba của 2 của Peter Messer">
  <figcaption>Hình 8</figcaption>
</figure>

Những điều thừa nhận từ 1) đến 6) được lấy từ các *tiên đề Origami* được nhà toán học người Ý gốc Nhật Humiaki Huzita đưa ra năm 1992.

Người ta còn xét vấn đề gấp giấy thành hình trong không gian (gấp con chim, chiếc thuyền, máy bay,...) dưới góc độ ánh xạ từ hình vuông, hình chữ nhật trong mặt phẳng vào không gian thỏa mãn một số điều kiện nào đó và ứng dụng vào những lí thuyết toán học cao cấp như *phương trình đạo hàm riêng*. Để làm quen với *"Origami"*, các bạn hãy thử gấp hình chiếc máy bay và con hạc giấy nhé (Hình 9).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/figures/12-hinh-9.svg' | relative_url }}" alt="Hình 9 — Máy bay và hạc giấy Origami">
  <figcaption>Hình 9</figcaption>
</figure>
