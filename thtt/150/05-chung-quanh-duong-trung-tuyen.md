---
layout: thtt_article
title: "Chung quanh đường trung tuyến"
slug: "05-chung-quanh-duong-trung-tuyen"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Tường"
issue: 150
month: "7–8"
year: 1986
magazine_pages: "11–12"
lang: vi
permalink: /thtt/150/05-chung-quanh-duong-trung-tuyen/
---

Về đường trung tuyến thì còn có vấn đề gì nữa để nói với các bạn? Đường trung tuyến chia tam giác ra làm hai phần có diện tích bằng nhau, đường trung tuyến là quỹ tích của những điểm có tỉ số khoảng cách đến hai cạnh kề của tam giác thì tỉ lệ nghịch với độ dài của hai cạnh, quỹ tích này còn có thêm một đường thẳng nữa đi qua đỉnh và song song với cạnh đối diện của tam giác, ba đường trung tuyến của tam giác thì đồng qui tại một điểm gọi là trọng tâm của tam giác v.v... Quả là các bạn đã biết hết mọi chuyện về đường trung tuyến, thế thì còn có vấn đề gì để nói nữa? Ấy thế mà vẫn còn có vấn đề để nói nữa đây. Đó là những vấn đề có liên quan đến đường trung tuyến.

Trong hình tam giác thường $ABC$, xuất phát từ đỉnh $A$, ta vẽ đường trung tuyến $AM$ và đường thẳng $AS$ đối xứng với đường trung tuyến $AM$ qua đường phân giác $AD$ ($S$ là giao điểm của $AS$ với cạnh $BC$ của tam giác). Ta sẽ gọi tên đường $AS$ là đường *đối trung* của tam giác $ABC$, xuất phát từ đỉnh $A$ (dĩ nhiên trong tam giác có ba đường đối trung tương ứng với ba đường trung tuyến). Câu chuyện «Chung quanh đường trung tuyến» mà tôi muốn ngỏ cùng với các bạn là những vấn đề thuộc về đường đối trung này.

**1.** Đường đối trung xuất phát từ một đỉnh của tam giác là quỹ tích của những điểm có tỉ số khoảng cách đến hai cạnh kề của tam giác tỉ lệ thuận với độ dài của hai cạnh, tức là $P \in AS \iff \dfrac{x}{c} = \dfrac{y}{b}$ (xem hình 1). Ta cũng dễ dàng nhận thấy quỹ tích này còn có thêm một đường thẳng nữa là đường tiếp tuyến với đường tròn ngoại tiếp của tam giác tại đỉnh xuất phát của đường đối trung.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/150/figures/fig-05-h1.svg' | relative_url }}" alt="Hình 1: Đường đối trung AS, phân giác AD và trung tuyến AM của tam giác ABC">
  <figcaption>Hình 1</figcaption>
</figure>

**2.** Đường đối trung xuất phát từ một đỉnh của tam giác đi qua giao điểm của hai đường tiếp tuyến với đường tròn ngoại tiếp của tam giác tại hai đỉnh kia (xem hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/150/figures/fig-05-h2.svg' | relative_url }}" alt="Hình 2: Đường đối trung AS đi qua giao điểm N của hai tiếp tuyến với đường tròn ngoại tiếp tại B và C">
  <figcaption>Hình 2</figcaption>
</figure>

*Chứng minh.* Gọi $N$ là giao điểm của hai đường tiếp tuyến với đường tròn ngoại tiếp tam giác $ABC$ tại $B$ và $C$, $I$ là giao điểm của đường phân giác $AD$ với đường tròn ngoại tiếp, $II'$ là đường kính.

Ta phải chứng minh $AN$ là đường đối trung, tức là đường thẳng $AN$ đối xứng với đường trung tuyến $AM$ qua đường phân giác $AD$. Rõ ràng hàng điểm $(MNII')$ là hàng điểm điều hòa (vì $OI^2 = OM \cdot ON$), góc $\widehat{IAI'} = 1\text{ vuông}$, suy ra $AI$ là đường phân giác của góc $\widehat{MAN}$. Vậy $AN$ đối xứng với $AM$ qua phân giác $AD$ hay $AN$ là đường đối trung của tam giác $ABC$ xuất phát từ đỉnh $A$.

**3.** Đường đối trung chia cạnh của tam giác thành hai đoạn thẳng tỉ lệ với bình phương độ dài của hai cạnh kề, tức là $\dfrac{SB}{SC} = \dfrac{c^2}{b^2}$. Chứng minh tính chất này dựa trên nhận xét:

$$\frac{SB}{SC} = \frac{\text{diện tích } ABS}{\text{diện tích } ASC}.$$

**4.** Ta có $\dfrac{AS}{AM} = \dfrac{2bc}{b^2 + c^2}$. Chứng minh dành cho bạn.

**5.** Tổng bình phương các khoảng cách từ một điểm bất kỳ nằm trên một cạnh của tam giác đến hai cạnh kia sẽ đạt cực tiểu khi điểm đó trùng với chân đường đối trung tương ứng với cạnh đó.

*Chứng minh.* Gọi $P$ là một điểm bất kỳ nằm trên cạnh $BC$ của tam giác $ABC$, $x$ và $y$ là khoảng cách từ $P$ đến cạnh $AB$ và $AC$, rõ ràng ta có $cx + by = 2s$ ($s$ là diện tích tam giác $ABC$). Áp dụng bất đẳng thức Bunhiacốpxki ta được:

$$(cx + by)^2 = 4s^2 \le (c^2 + b^2)(x^2 + y^2).$$

Từ đây suy ra $\displaystyle\min_{x, y} (x^2 + y^2) = \frac{4s^2}{c^2 + b^2}$ đạt tại điểm $P$ có tính chất $\dfrac{x}{c} = \dfrac{y}{b}$, tức là $P \equiv S$ (chân đường đối trung $AS$).

**6.** Ba đường đối trung của một tam giác đồng qui tại một điểm. Dễ dàng chứng minh tính chất này bằng cách sử dụng một trong các tính chất kể trên của đường đối trung.

**7.** Tổng bình phương các khoảng cách từ một điểm bất kỳ trong mặt phẳng tam giác đến ba cạnh của nó sẽ đạt cực tiểu khi điểm đó trùng với giao điểm của ba đường đối trung.

Chứng minh tính chất này tương tự như chứng minh tính chất 5.

**8.** Gọi giao điểm của ba đường đối trung của tam giác $ABC$ là $K$. Từ $K$ hạ ba đường vuông góc $KP, KQ, KR$ xuống ba cạnh của tam giác $ABC$. Điểm $K$ chính là trọng tâm của tam giác $PQR$.

*Chứng minh (xem hình 3).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/150/figures/fig-05-h3.svg' | relative_url }}" alt="Hình 3: Giao điểm K của ba đường đối trung là trọng tâm tam giác hình chiếu PQR">
  <figcaption>Hình 3</figcaption>
</figure>

Kéo dài $RK$ ra đoạn $KQ' = RK$.

Do tính chất 1: $KR/AB = KQ/AC$ hay $KQ'/AB = KQ/AC$ và $\widehat{QKQ'} = \widehat{A}$, suy ra hai tam giác $KQQ'$ và $ABC$ đồng dạng với nhau. Do đó góc $\widehat{KQQ'} = \widehat{C}$ hay $KP \parallel QQ'$, như vậy $KP$ đi qua điểm giữa của $RQ$ hay $KP$ nằm trên đường trung tuyến xuất phát từ đỉnh $P$ của tam giác $PQR$. Tương tự chứng minh đối với $KQ$ và $KR$. Vậy $K$ là trọng tâm của tam giác $PQR$.

**9.** Tam giác $PQR$ có diện tích bằng $\dfrac{12s^3}{(a^2 + b^2 + c^2)^2}$ trong đó $s$ là diện tích của tam giác $ABC$; $a, b, c$ là độ dài các cạnh.

**10.** Trong tất cả các hình tam giác nội tiếp trong tam giác $ABC$ thì tam giác $PQR$ là tam giác có tổng bình phương các cạnh là bé nhất.

Chứng minh tính chất này dựa trên nhận xét: Tổng bình phương các khoảng cách từ một điểm bất kỳ trên một đường thẳng cho trước đến hai điểm cố định cho trước sẽ đạt cực tiểu khi điểm đó trùng với chân đường vuông góc hạ từ điểm giữa của hai điểm cố định xuống đường thẳng cho trước.

Sơ bộ qua $10$ điều thú vị mà tôi đã ngỏ cùng các bạn trong câu chuyện «Chung quanh đường trung tuyến», câu chuyện sẽ còn dài, đề nghị các bạn hãy chứng minh tỉ mỉ các tính chất 1, 3, 4, 6, 7, 9, 10 xem đó là những bài tập phải hoàn thành ở nhà, chúc các bạn học giỏi môn Toán.
