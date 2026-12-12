---
layout: thtt_article
title: "Vì sao hầu hết các vật dụng đựng chất lỏng trong cuộc sống là hình trụ có chiều cao lớn hơn hoặc bằng đường kính của đáy"
slug: 06-vi-sao-hau-het-cac-vat-dung-dung-chat-long-la-hinh-tru
section: "Toán học & Đời sống"
author: "Phan Thế Hải (GV trường CĐSP Bà Rịa - Vũng Tàu)"
issue: 498
month: "12"
year: 2018
magazine_pages: "15–17"
pages: [17, 18, 19]
lang: vi
permalink: /thtt/498/06-vi-sao-hau-het-cac-vat-dung-dung-chat-long-la-hinh-tru/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/photos/header-toan-hoc-va-doi-song.webp' | relative_url }}" alt="Mục Toán học và Đời sống">
</figure>

Trong cuộc sống hàng ngày, nếu chúng ta để ý một chút về hình dạng của các vật dụng đựng chất lỏng như lon bia, lon nước ngọt, chai nước, bể chứa dầu, ... thì chúng ta thấy chúng hầu hết đều có dạng hình trụ và có chiều cao lớn hơn hoặc bằng đường kính của đáy. Một câu hỏi được đặt ra ở đây là: Tại sao các vật dụng lại được sản xuất với hình dạng như vậy và chúng ta có thể sản xuất theo một hình dạng khác được không? Bài viết này nhằm đi tìm câu trả lời và tìm hiểu thêm một số vấn đề liên quan khác thông qua các bài toán và các nhận xét sau đây:

## 1. Nhận xét 1

Khi sản xuất hàng loạt sản phẩm nào đó thì các nhà sản xuất đều phải tính toán để chi phí sản xuất là thấp nhất. Giả sử ta cần sản xuất 3 chiếc hộp là H1, H2 và H3 đều có cùng chiều cao $h$ và cùng diện tích đáy $S$ nhưng hình dạng của các đáy là khác nhau. H1 là hình lăng trụ tam giác đều, H2 là hình lăng trụ tứ giác đều và H3 là hình trụ. Vì diện tích của các đáy đều là $S$ nên chu vi của hình tam giác đều là $\dfrac{6}{\sqrt[4]{3}}\sqrt{S}$, chu vi của hình vuông là $4\sqrt{S}$ và chu vi của hình tròn là $2\sqrt{\pi}\sqrt{S}$.

Do $\dfrac{6}{\sqrt[4]{3}}\cdot\sqrt{S} > 4\cdot\sqrt{S} > 2\sqrt{\pi}\cdot\sqrt{S}$ nên hình tam giác đều có chu vi lớn nhất, hình vuông có chu vi nhỏ hơn và hình tròn có chu vi nhỏ nhất. Do vậy, trong các vật dụng chứa cùng một dung tích, có độ cao bằng nhau thì vật dụng có dạng hình trụ sẽ tốn ít vật liệu nhất (do diện tích xung quanh nhỏ nhất) so với vật dụng là hình lăng trụ tam giác đều hoặc hình lăng trụ tứ giác đều.

Đúng ra, các vật dụng chứa cùng một dung tích thì vật dụng được làm theo dạng hình cầu còn tiết kiệm được vật liệu hơn cả vật dụng được làm theo dạng hình trụ. Tuy nhiên, trong thực tế người ta không sản xuất các vật dụng hình cầu vì chúng dễ lăn, không vững, nắp đậy khó làm và khi sắp xếp sẽ tạo ra nhiều khoảng trống, dẫn tới lãng phí bến bãi, công vận chuyển, ...

Trong phần tiếp theo, chúng tôi sẽ phân tích về mối quan hệ giữa chiều cao và đường kính của đáy đối với các vật dụng có dạng hình trụ. Trước hết, chúng ta xét bài toán sau đây:

## 2. Bài toán 2

*Một công ty xăng dầu cần xây một bể chứa dầu hình trụ có nắp để đựng một thể tích $V$ lít dầu. Tìm chiều cao và đường kính của đáy để bể có diện tích toàn phần nhỏ nhất.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/figures/hinh-04-hinh-tru.svg' | relative_url }}" alt="Hình trụ bán kính đáy r và chiều cao h">
</figure>

**Lời giải.** Gọi $r$ và $h$ lần lượt là bán kính đáy và chiều cao của bể ($r, h > 0$), (xem hình bên). Khi đó, diện tích toàn phần của bể là

$$S = 2\pi rh + 2\pi r^2.$$

Vì thể tích của bể là $V = \pi r^2 h$ nên $h = \dfrac{V}{\pi r^2}$, do đó $S = \dfrac{2V}{r} + 2\pi r^2$. Áp dụng bất đẳng thức Cauchy cho 3 số dương, ta có

$$S = \dfrac{2V}{r} + 2\pi r^2 = \dfrac{V}{r} + \dfrac{V}{r} + 2\pi r^2 \ge 3\sqrt[3]{\dfrac{V}{r}\cdot\dfrac{V}{r}\cdot 2\pi r^2} = 3\sqrt[3]{2\pi V^2}.$$

Dấu "$=$" xảy ra khi và chỉ khi

$$\dfrac{V}{r} = 2\pi r^2 \Leftrightarrow 2\pi r^3 = V \Leftrightarrow r = \sqrt[3]{\dfrac{V}{2\pi}}.$$

Do $h = \dfrac{V}{\pi r^2}$ nên để $S$ nhỏ nhất thì

$$h = \dfrac{V}{\pi\sqrt[3]{\dfrac{V^2}{(2\pi)^2}}} = \dfrac{V}{\sqrt[3]{\dfrac{\pi V^2}{4}}} = \sqrt[3]{\dfrac{4V}{\pi}} = 2\sqrt[3]{\dfrac{V}{2\pi}} = 2r.$$

Tóm lại, để diện tích toàn phần của bể nhỏ nhất thì $h = 2r = \sqrt[3]{\dfrac{4V}{\pi}}$. Nói cách khác, hình dạng của bể cần xây là một hình trụ có chiều cao bằng đường kính và bằng $\sqrt[3]{\dfrac{4V}{\pi}}$, trong đó $V$ là thể tích của bể.

## 3. Nhận xét 3

Trong thực tế, nếu chúng ta cần sản xuất các lon bia hay lon nước ngọt thì vật liệu để làm ra chúng sẽ được cắt ra từ các tấm kim loại. Các mặt bên của hình trụ sẽ được tạo thành bằng cách uốn cong các hình chữ nhật và các hình chữ nhật này được cắt ra từ các tấm kim loại gần như không phí phạm. Nhưng ở đáy và nắp là các hình tròn sẽ được cắt ra từ các hình vuông (xem hình dưới), do đó chúng ta sẽ phải bỏ đi một lượng kim loại đáng kể. Mặc dù phần bỏ đi có thể đem tái sử dụng nhưng nó gần như không có giá trị đối với các nhà sản xuất.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/figures/hinh-05-cat-hinh-vuong.svg' | relative_url }}" alt="Cắt các hình tròn từ các hình vuông">
</figure>

Trong trường hợp này, chúng ta sẽ tính toán xem tỷ lệ $\dfrac{h}{r}$ sẽ là bao nhiêu để chi phí sản xuất là thấp nhất.

Giả sử các lon bia có chiều cao là $h$ và có đáy là hình tròn với bán kính $r$. Khi đó, cạnh hình vuông cần cắt có chiều dài là $2r$. Vì vậy, tổng diện tích vật liệu để sản xuất một lon bia sẽ là $S = 2\pi rh + 2\cdot 4r^2$. Từ $V = \pi r^2 h$, ta có $h = \dfrac{V}{\pi r^2}$. Do đó, $S = \dfrac{2V}{r} + 8r^2$. Bằng phương pháp tìm giá trị nhỏ nhất của $S$ như trong Bài toán 2, ta có $S$ đạt giá trị nhỏ nhất khi $\dfrac{h}{r} = \dfrac{8}{\pi} \approx 2{,}5$.

## 4. Nhận xét 4

Để tiết kiệm kim loại hiệu quả hơn nữa khi chúng ta cắt các hình tròn từ các tấm kim loại thì chúng ta có thể chia tấm kim loại thành các hình lục giác đều và cắt các hình tròn từ các hình lục giác đều này (xem hình dưới).

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/figures/hinh-06-cat-luc-giac.svg' | relative_url }}" alt="Chia tấm kim loại thành các hình lục giác đều và tam giác OAB">
</figure>

Gọi cạnh của hình lục giác đều là $a$ thì ta có

$$a = 2r\tan\dfrac{\pi}{6} = \dfrac{2r}{\sqrt{3}}.$$

Như vậy, diện tích của tam giác $OAB$ là $\dfrac{1}{2}ar = \dfrac{r^2}{\sqrt{3}}$ và do đó, diện tích của lục giác đều là $6\cdot\dfrac{r^2}{\sqrt{3}} = 2\sqrt{3}r^2$. Trong trường hợp này, tổng diện tích vật liệu để sản xuất một hình trụ có chiều cao $h$ và có bán kính đáy $r$ là

$$S = 2\pi rh + 2\cdot 2\sqrt{3}r^2 = 2\pi rh + 4\sqrt{3}r^2.$$

Vì $V = \pi r^2 h$ nên $h = \dfrac{V}{\pi r^2}$. Do đó $S = \dfrac{2V}{r} + 4\sqrt{3}r^2$.

Bằng phương pháp tìm giá trị nhỏ nhất của $S$ như trong Bài toán 2, ta có $S$ đạt giá trị nhỏ nhất khi $\dfrac{h}{r} = \dfrac{4\sqrt{3}}{\pi} \approx 2{,}2$.

## 5. Nhận xét 5

Như vậy, theo các tính toán ở trên, chúng ta thấy rằng để tiết kiệm kim loại thì các vật dụng hình trụ cần được sản xuất theo tỷ lệ giữa chiều cao và bán kính là $\dfrac{h}{r} = 2$ (Bài toán 2) hoặc tỷ số này có thể là $2{,}5$ (Nhận xét 3) hay $2{,}2$ (Nhận xét 4).

Tuy nhiên, trên thực tế, nếu chúng ta đi chợ hoặc đi siêu thị hoặc đo các vật dụng trong nhà có dạng hình trụ, chúng ta sẽ thấy chiều cao thường lớn hơn đường kính đáy. Cụ thể hơn, tỷ số $\dfrac{h}{r}$ thường biến thiên trong khoảng từ $2$ đến $5$, tức là các nhà sản xuất ngày càng có xu hướng cho ra mắt những lon nhôm với kiểu dáng thon dài, dù chúng tốn nguyên liệu hơn. Thực tế này có thể được giải thích từ nhiều nguyên nhân khác nhau nhưng theo chúng tôi, chúng có thể được xuất phát từ một số nguyên nhân cơ bản sau đây:

*Thứ nhất:* Con người chúng ta thường dễ bị đánh lừa thị giác bởi các thiết kế thẳng đứng. Ví dụ, khi nhìn vào hình bên thì đa số sẽ cho rằng thanh thẳng đứng dài hơn thanh nằm ngang, trong khi thật ra chúng bằng nhau.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/figures/hinh-07-ao-giac-chu-t.svg' | relative_url }}" alt="Ảo giác thị giác chữ T ngược">
</figure>

Do đó, khách hàng có thể không mua lon nước thấp hơn vì cho rằng chúng đựng được ít nước hơn.

*Thứ hai:* Thực ra, nếu ảo giác là nguyên nhân như đã nói ở trên thì các công ty sản xuất chỉ cần hạ thấp các lon nước và dán nhãn để thông báo rằng chúng có khối lượng không đổi so với các lon nước có bán kính nhỏ hơn nhưng có chiều cao lớn hơn. Việc hạ thấp các lon nước sẽ làm giảm nguyên liệu, tiết kiệm chi phí và tạo lợi thế cạnh tranh về giá trên thị trường. Tuy nhiên, trong thực tế ảo giác không phải là nguyên nhân duy nhất vì khi chất lượng cuộc sống của chúng ta ngày được nâng cao thì việc được ăn nhiều, uống nhiều không còn là điều cốt yếu nữa. Người tiêu dùng ngày nay thường chuộng các lon nước dáng cao, thon dài hơn vì nhìn chúng có vẻ "thời thượng".

*Thứ ba:* Do cấu tạo bàn tay của con người không thể cầm được các vật to nên các lon nước ngọt hoặc lon bia được thiết kế hơi thon dài cũng để tạo điều kiện cho con người dễ cầm. Ngoài ra, các hình dạng hơi thon dài có thể còn liên quan đến các tiêu chí khác như việc đóng gói, vận chuyển, lưu trữ, sức hấp dẫn thẩm mỹ và các yếu tố khác liên quan đến vấn đề tiếp thị.

**Kết luận.** Trong cuộc sống hàng ngày, chúng ta luôn tiếp xúc với vô vàn đồ vật. Tuy nhiên, vì sự tất bật trong cuộc sống mà ít khi chúng ta để ý tới hình dạng của chúng và lại càng ít hơn để mỗi chúng ta tự hỏi rằng, tại sao chúng lại có hình dạng như vậy. Nếu mỗi người luôn tự đặt ra các câu hỏi như trên và cố gắng để giải thích chúng thì có nghĩa là chúng ta đang làm một chiếc cầu nối có ích giữa toán học với cuộc sống. Điều này cũng sẽ làm cho toán học sinh động hơn, có ý nghĩa thực tiễn và gần hơn với cuộc sống hàng ngày.
