---
layout: thtt_article
title: "Trở về quá khứ có gì lợi?"
slug: "01-tro-ve-qua-khu-co-gi-loi"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Lê Quốc Hán"
issue: 120
month: "7–8"
year: 1981
magazine_pages: "1–3"
lang: vi
permalink: /thtt/120/01-tro-ve-qua-khu-co-gi-loi/
---

Bạn nào đã từng học lớp 7 mà quên được bài toán đơn giản nhưng thú vị sau đây:

**Bài toán 1.** *Chứng minh rằng, nếu $M$ là một điểm tùy ý trên đường tròn ngoại tiếp tam giác đều $ABC$, thì trong ba đoạn thẳng $MA$, $MB$, $MC$, có một đoạn có độ dài bằng tổng độ dài hai đoạn thẳng còn lại.*

Để định ý, ta giả sử điểm $M$ nằm trên cung nhỏ $BC$, và chứng minh $MA = MB + MC$. Muốn vậy, trên $MA$ ta lấy điểm $D$ sao cho $MD = MB$. Khi đó tam giác $MBD$ đều, nên $\triangle ABD = \triangle CBM$. Suy ra $AD = MC$, và do đó có đpcm.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/120/figures/fig-01-h1.svg' | relative_url }}" alt="Hình 1 — Điểm M trên đường tròn ngoại tiếp tam giác đều ABC">
  <figcaption>Hình 1</figcaption>
</figure>

Cách giải trên tuy đơn giản nhưng việc xác định thêm điểm $D$ không phải dễ dàng đối với đa số chúng ta. Thử hỏi còn cách nào đơn giản và tự nhiên hơn không? Với kiến thức lớp 7, câu trả lời là: không.

Nhưng rồi, lên lớp 8, ta được gặp định lý Ptôlêmê: *«Trong một tứ giác nội tiếp, tích các đường chéo bằng tổng các tích của các cạnh đối diện»*. Ta bỗng dưng nhớ tới bài toán trên. Phải rồi, bài toán ấy có cái gì tương tự: Nếu xem $MBAC$ là tứ giác nội tiếp thì $MA$ là đường chéo và $MB$, $MC$ là các cạnh. Áp dụng được định lý Ptôlêmê cho bài toán ấy chăng? Thật thế!

Từ

$$MA \cdot BC = MB \cdot AC + MC \cdot AB$$

và $AB = BC = CA \Rightarrow MA = MB + MC$.

Một lời giải quá ngắn gọn cho bài toán 1, nhưng bạn đã bao giờ nghĩ đến chưa? Vấn đề trở nên thú vị hơn, nếu ta nhớ lại rằng do mệnh đề đảo của định lý Ptôlêmê là đúng, nên mệnh đề đảo của bài toán chúng ta cũng đúng. Xin nhường bạn đọc phát biểu bài toán đó.

Tuy nhiên, không nên vội thỏa mãn với kết quả đã đạt được. Ngẫm nghĩ lại: bài toán của ta phát biểu về một tính chất của tam giác đều! Nếu mở rộng cho đa giác đều, có thu được một hệ thức tương tự không? Liệu định lý Ptôlêmê có còn giúp ích gì trong việc phát hiện và chứng minh những hệ thức tương tự đó?

Thận trọng hơn, ta xét thêm một trường hợp nữa: số cạnh của đa giác đều đó bằng bốn.

Xét tứ giác đều $A_1 A_2 A_3 A_4$ nội tiếp đường tròn $O$. Để định lý, hãy lấy điểm $M$ trên cung $A_1 A_4$. Đặt $MA_i = x_i$ ($i = 1, 2, 3, 4$) và gọi cạnh hình vuông là $a$. Ta hy vọng thu được hệ thức

$$x_1 + x_3 = x_2 + x_4.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/120/figures/fig-01-h2.svg' | relative_url }}" alt="Hình 2 — Điểm M trên đường tròn ngoại tiếp hình vuông A1A2A3A4">
  <figcaption>Hình 2</figcaption>
</figure>

Áp dụng định lý Ptôlêmê cho các tứ giác $MA_1 A_2 A_3$, $MA_1 A_2 A_4$, $MA_1 A_3 A_4$ và $MA_2 A_3 A_4$, ta có:

$$\begin{cases}
x_1 \cdot a + x_3 \cdot a = x_2 \cdot a\sqrt{2} \\
x_1 \cdot a\sqrt{2} + x_4 \cdot a = x_2 \cdot a \\
x_1 \cdot a + x_4 \cdot a\sqrt{2} = x_3 \cdot a \\
x_1 \cdot a + x_4 \cdot a = x_3 \cdot a\sqrt{2}
\end{cases}
\Rightarrow
\begin{cases}
x_1 + x_3 = x_2\sqrt{2} & (1) \\
x_2 - x_4 = x_1\sqrt{2} & (2) \\
x_3 - x_1 = x_4\sqrt{2} & (3) \\
x_2 + x_4 = x_3\sqrt{2} & (4)
\end{cases}$$

Từ $(1)$ ta thấy: muốn có $x_1 + x_3 = x_2 + x_4$, thì phải có $x_4 = (\sqrt{2} - 1)x_2$; nhưng điều này lại không luôn đúng với mọi vị trí của điểm $M$. Do đó, hy vọng của ta không đạt được. Phải chăng điều đó làm chúng ta thất vọng? Hãy nhìn lại bốn hệ thức đã thu được: chúng không thú vị nhưng không phải là vô ích. Nếu bạn có một «con mắt nhạy cảm toán học» bạn sẽ thấy ngay $(1)$ và $(3)$ cho ta:

$$(x_1 + x_3)^2 + (x_1 - x_3)^2 = 2x_2^2 + 2x_4^2,$$

hay

$$x_1^2 + x_3^2 = x_2^2 + x_4^2.$$

Tìm ra rồi! Hệ thức này khá đẹp, và dĩ nhiên có thể chứng minh rằng nó không phụ thuộc vào vị trí điểm $M$ nằm ở cung nào. Do đó, ta đi đến:

**Bài toán 2.** *Nếu $M$ là một điểm tùy ý nằm trên đường tròn ngoại tiếp hình vuông $ABCD$, thì ta có $MA^2 + MC^2 = MB^2 + MD^2$.*

Sau phút sung sướng đầu tiên, hãy bình tâm lại đánh giá đúng đắn giá trị của bài toán 2. Hệ thức đạt được quả là đẹp thật, song nếu bạn tinh ý, bạn sẽ thấy ngay rằng: có thể thu được nó bằng cách sử dụng định lý Pitago, vì mỗi vế bằng $4R^2$, trong đó $R$ là bán kính đường tròn ngoại tiếp hình vuông. Bài toán 2 trở nên quá dễ!

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/120/figures/fig-01-h3.svg' | relative_url }}" alt="Hình 3 — Điểm M trên đường tròn ngoại tiếp lục giác đều A1A2A3A4A5A6">
  <figcaption>Hình 3</figcaption>
</figure>

Nản lòng ư? Không! Mang sẵn tinh thần tiến công cách mạng trong khoa học, chúng ta đâu có nản lòng. Ta nhớ lại: bài toán đã cho (bài toán 1) xét với số cạnh $n = 3$. Thế thì thử xem với số cạnh gấp đôi, hệ thức có «tầm thường» không (với nhiều nghĩa của từ này). Ta hãy giả sử $M$ nằm trên cung $A_1 A_6$ của đường tròn ngoại tiếp lục giác đều $A_1 A_2 A_3 A_4 A_5 A_6$. Áp dụng định lý Ptôlêmê vào các tứ giác nội tiếp $MA_1 A_2 A_3$, $MA_1 A_3 A_4$, $MA_1 A_3 A_5$ và $MA_1 A_3 A_6$, ta có:

$$\begin{cases}
x_1 + x_3 = x_2\sqrt{3} \\
x_3 - 2x_1 = x_6\sqrt{3} \\
x_1 + x_5 = x_3 \\
2x_3 - x_1 = x_4\sqrt{3}
\end{cases}$$

từ đó:

$$\begin{aligned}
(x_1 + x_3)^2 + (x_3 - 2x_1)^2 + (2x_3 - x_1)^2 &= 3(x_2^2 + x_4^2 + x_6^2) \\
\Rightarrow x_1^2 + x_3^2 + (x_1 - x_3)^2 &= x_2^2 + x_4^2 + x_6^2 \\
\Rightarrow x_1^2 + x_3^2 + x_5^2 &= x_2^2 + x_4^2 + x_6^2.
\end{aligned}$$

Đây chính là hệ thức mà ta cần tìm, và ta đi đến:

**Bài toán 3.** *Giả sử $M$ là một điểm tùy ý trên vòng tròn ngoại tiếp lục giác đều $A_1 A_2 A_3 A_4 A_5 A_6$, thì ta có*

$$MA_1^2 + MA_3^2 + MA_5^2 = MA_2^2 + MA_4^2 + MA_6^2.$$

Nếu như ai không biết quá trình suy luận trên để dẫn tới bài toán 3, thì khi phải giải bài toán đó, ắt chẳng có thể xem thường nó (chắc gì đã biết dùng định lý Ptôlêmê để giải cho nhanh?!).

Đến đây, hẳn bạn cũng như tôi đều nghĩ rằng bài toán 2 và bài toán 3 có thể khái quát hóa thành:

**Bài toán 4.** *Nếu $M$ là một điểm tùy ý trên đường tròn ngoại tiếp đa giác đều $2m$ cạnh $A_1 A_2 \dots A_{2m}$, thì ta có*

$$MA_1^2 + MA_3^2 + \dots + MA_{2m-1}^2 = MA_2^2 + MA_4^2 + \dots + MA_{2m}^2.$$

Bài toán 4 có đúng không, mong rằng các bạn sẽ kiểm tra nó!

Các bạn trẻ yêu toán thân mến! Hẳn bây giờ các bạn đã thấy tầm quan trọng của việc dùng những tri thức mới lĩnh hội được để soi sáng những vấn đề trong quá khứ rồi nhỉ?!
