---
layout: thtt_article
title: "Tư duy về một bài toán tam giác đều và phép quay"
slug: "06-tu-duy-ve-mot-bai-toan-tam-giac-deu-va-phep-quay"
section: "Bạn đọc tìm tòi"
author: "Phạm Đăng Long (GV ĐHKHTN, ĐHQG Hà Nội)"
issue: 518
month: 8
year: 2020
magazine_pages: "16–19"
pages: "16–19"
lang: vi
permalink: /thtt/518/06-tu-duy-ve-mot-bai-toan-tam-giac-deu-va-phep-quay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Hồi học cấp hai ở quê huyện Vĩnh Bảo, Hải Phòng, tôi được học với thầy *Trần Trọng Nhận*, quê ở xã Liên Am. Thầy ra cho cả lớp bài toán sau:

**Bài toán 1.** *Cho ba đường thẳng $a, b$ và $c$ song song với nhau. Hãy dựng một tam giác đều $ABC$ sao cho $A, B$ và $C$ lần lượt nằm trên $a, b$ và $c$ tương ứng? (h.1).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-06-01.svg' | relative_url }}" alt="Hình 1: Tam giác đều ABC có ba đỉnh nằm trên ba đường thẳng song song a, b, c">
  <figcaption>Hình 1</figcaption>
</figure>

Cả lớp không ai làm ra. Tôi cũng chịu. Chờ một lúc, thầy mới gợi mở dần dần.... Cuối cùng thầy giảng giải:

Giả sử hình đã dựng xong, ta thấy $C$ là ảnh của $B$ trong phép quay quanh $A$ một góc $60^\circ$, mà $B$ thuộc $b$, nên quay $b$ đi quanh $A$ góc $60^\circ$, khi đó đường thẳng $b$ biến thành đường thẳng $b'$ thì $C$ chính là giao của $b'$ và $c$.

Cả lớp rất vui và nhớ mãi vì biết được lời giải hay.

**Cách dựng (h.2).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-06-02.svg' | relative_url }}" alt="Hình 2: Cách dựng tam giác đều ABC bằng phép quay đường thẳng b quanh A góc 60 độ">
  <figcaption>Hình 2</figcaption>
</figure>

- *Bước 1.* Dựng $b'$ bằng cách hạ $AH$ vuông góc với $b$, dựng tam giác đều $AHH'$ (tức là quay $AH$ quanh $A$ thành $AH'$ góc $60^\circ$), rồi dựng $b'$ vuông góc với $AH'$ tại $H'$.
- *Bước 2.* Lấy $C$ là giao điểm của $b'$ và $c$.
- *Bước 3.* Dựng $B$ bằng cách quay $C$ quanh $A$ theo chiều ngược lại, cắt $b$ tại $B$.

Mọi thủ tục còn lại của bài toán dựng hình trên thì không còn khó nữa!

Nhờ bài toán này, phương pháp này, mà tôi đã áp dụng được nhiều trong quá trình làm toán. Đây là phương pháp áp dụng các phép biến hình để giải các bài toán hình học.

Nói vậy thì quá rộng, nên tôi chỉ nêu một vài mẫu bài toán liên quan đến tam giác đều cùng phép quay một góc $\pm 60^\circ$ mà thôi. Chẳng hạn: Cho điểm $A$ và hai hình $F_1$ và $F_2$. Hãy dựng tam giác đều $ABC$, mà $B \in F_1$ và $C \in F_2$. Với mẫu này, bạn có thể cụ thể hóa $F_1$ và $F_2$ là những hình quen biết.

**Bài toán 2.** *Cho $F_1$ là hình vuông $DEFG$ và $F_2$ là đường tròn $(O; R)$. Hãy dựng tam giác đều $ABC$, mà $B \in F_1$ và $C \in F_2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-06-03.svg' | relative_url }}" alt="Hình 3: Dựng tam giác đều ABC với B thuộc hình vuông DEFG và C thuộc đường tròn (O; R)">
  <figcaption>Hình 3</figcaption>
</figure>

**Phân tích.** Giả sử hình đã dựng xong (h.3). Ta thấy $B$ là ảnh của $C$ trong phép quay $Q$ quanh $A$ góc $-60^\circ$. Mà $C \in F_2$ nên $B$ phải thuộc $F_2'$, ảnh của $F_2$ trong phép quay đó.

Mặt khác $B \in F_1$ nên $B$ thuộc giao của $F_1$ và $F_2'$.

**Cách dựng.**
- Dựng $O'$ là ảnh của $O$ trong phép quay $Q$.
- Vẽ $F_2'$, tức là đường tròn $(O'; R)$.
- Lấy giao của $F_1$ với $F_2'$, tức là cung $MN$.
- Điểm $B$ thuộc cung $MN$.
- $C$ là nghịch ảnh của $B$.

**Biện luận.** Nếu $F_2'$ không cắt $F_1$ thì bài toán vô nghiệm. Trái lại bài toán có một nghiệm hoặc vô số nghiệm.

Nói chung cứ cho $F_1$ và $F_2$ là các hình cố định, như đường thẳng, đoạn thẳng, đường tròn hay một hình bất kỳ, ...

Gần đây tôi nhận được từ anh *Đỗ Minh Khoa*, cựu học sinh $A_0$ (Khối chuyên Toán, Trường Đại học Tổng hợp Hà Nội) một bài toán khá lý thú như sau:

**Bài toán 3.** *Cho tam giác đều $ABC$ cạnh $a$. Ở trong tam giác có một điểm $M$ mà $MA = 3\text{cm}$, $MB = 4\text{cm}$, $MC = 5\text{cm}$. Tính $a$? (h.4).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-06-04.svg' | relative_url }}" alt="Hình 4: Tam giác đều ABC cạnh a với điểm M bên trong có MA=3, MB=4, MC=5">
  <figcaption>Hình 4</figcaption>
</figure>

**Tìm lời giải.** Tôi đã mất nhiều thời gian, tìm đủ cách, kể cả giải phương trình lượng giác loằng ngoằng, loay hoay mãi mới tìm ra cách giải thỏa đáng.

Đó là dùng phương pháp biến hình như ở các thí dụ vắn tắt nêu trên. Không những thế mà còn tạo ra những bài toán mới tương tự cũng coi như là hay.

**Phân tích.** Gần giống như bài toán 1: Dựng tam giác đều $ABC$, nhưng $A, B$ và $C$ không nằm trên ba đường thẳng $a, b$ và $c$, mà nằm trên ba đường tròn đồng tâm $M$ (h.5).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-06-05.svg' | relative_url }}" alt="Hình 5: Ba đỉnh A, B, C nằm trên ba đường tròn đồng tâm M bán kính 3, 4, 5">
  <figcaption>Hình 5</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-06-06.svg' | relative_url }}" alt="Hình 6: Quay đường tròn (M; 4) quanh A góc +60 độ thành (M'; 4) cắt (M; 5) tại C">
  <figcaption>Hình 6</figcaption>
</figure>

Trên hình đó, ta thấy $C$ là ảnh của $B$ (thuộc đường tròn $(M; 4)$) trong phép quay tâm $A$ góc $+60^\circ$, mà $C$ lại nằm trên đường tròn $(M; 5)$.

Do vậy, sau khi quay đường tròn $(M; 4)$ đi thành đường tròn $(M'; 4)$, và cắt đường tròn $(M; 5)$ ở đâu thì đó chính là đỉnh $C$ (h.6).

Nghịch ảnh của $C$, tức là quay $C$ quanh $A$ theo chiều ngược lại, thì đó chính là $B$.

Có $2$ giao điểm $C$, nhưng chỉ điểm $C$ trên Hình 6 chấp nhận được vì $M$ phải ở miền trong tam giác $ABC$. Như vậy, tam giác $ABC$ hoàn toàn xác định.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-06-07.svg' | relative_url }}" alt="Hình 7: Vị trí giao điểm còn lại tương ứng với M ở ngoài tam giác ABC">
  <figcaption>Hình 7</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-06-08.svg' | relative_url }}" alt="Hình 8: Hình trích từ hình 6 với tam giác đều AMM' và tam giác vuông M'MC">
  <figcaption>Hình 8</figcaption>
</figure>

Trích từ hình 6 ta được hình 8 cho dễ nhìn. Ta có thể có lời giải gọn gàng hơn!

**Lời giải (h.8).**

Vẽ tam giác đều $AMM'$. Nối $M'C$. Xét tam giác $ABM$ và tam giác $ACM'$ có $AB = AC$, $\widehat{BAM} = \widehat{CAM'}$, $AM = AM'$, do đó chúng bằng nhau. Từ đó suy ra $M'C = MB = 4\text{ cm}$. Theo định lý Pythagore đảo thì tam giác $M'MC$ vuông tại $M'$. Thêm điểm $H, I$ như trên hình. Ta có ngay $AC$ là cạnh huyền của tam giác vuông $HAC$, có
$$HC = M'I = \frac{3}{2}, \qquad AH = AI + IH = AI + M'C = \frac{3\sqrt{3}}{2} + 4 = \frac{8 + 3\sqrt{3}}{2},$$
từ đó
$$AC^2 = AH^2 + HC^2 = \left(\frac{3}{2}\right)^2 + \left(\frac{8 + 3\sqrt{3}}{2}\right)^2 = 25 + 12\sqrt{3}.$$
Do đó $a = AC = \sqrt{25 + 12\sqrt{3}} \approx 6{,}677432568$.

**Bài toán 4.** *Cho tam giác đều $ABC$ cạnh $a$. Ở bên ngoài tam giác có một điểm $M$ mà $MA = 3\text{ cm}$, $MB = 4\text{ cm}$, $MC = 5\text{ cm}$. Tính $a$? (Hình 9).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-06-09.svg' | relative_url }}" alt="Hình 9: Điểm M nằm ngoài tam giác đều ABC với MA=3, MB=4, MC=5">
  <figcaption>Hình 9</figcaption>
</figure>

**Phân tích.** Vẽ các đường tròn $(M; 4)$ và $(M; 5)$. Điểm $C$ là ảnh của $B$ trong phép quay quanh $A$ góc $60^\circ$ (h.10). Ta quay $M$ thành $M'$ (tam giác $AMM'$ đều), ảnh của đường tròn $(M; 4)$ là đường tròn $(M'; 4)$, nó cắt đường tròn $(M; 5)$ tại $C$. Có hai điểm $C$, ta lấy $C$ ở vị trí thích hợp, nghịch ảnh của $C$ là $B$ (h.10). Tam giác $ABC$ được xác định. Vấn đề là tính cạnh $a$ nữa là xong.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-06-10.svg' | relative_url }}" alt="Hình 10: Cách dựng khi M ở ngoài tam giác đều ABC">
  <figcaption>Hình 10</figcaption>
</figure>

Bằng phương pháp tọa độ ta có ngay
$$A\left(-\frac{3}{2}; \frac{3\sqrt{3}}{2}\right) \text{ và } C(0; 4),$$
nên
$$AC^2 = \frac{9}{4} + \left(4 - \frac{3\sqrt{3}}{2}\right)^2 = 25 - 12\sqrt{3}.$$
$$a = AC = \sqrt{25 - 12\sqrt{3}} \approx 2{,}053141571.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-06-11.svg' | relative_url }}" alt="Hình 11: Hệ trục tọa độ tính cạnh a khi M ở ngoài tam giác">
  <figcaption>Hình 11</figcaption>
</figure>

Để ý là kết quả cạnh của tam giác $ABC$ ở trường hợp $M$ ở trong và ngoài là hai căn thức liên hợp. Lại gây tò mò!

Khái quát hơn nữa ta làm việc với bộ số Pythagore $(m, n, p)$ tùy ý xem sao!

**Bài toán 5.** *Cho tam giác đều $ABC$ cạnh $a$ và một điểm $M$ mà $MA = m$, $MB = n$, $MC = p$ mà $m^2 + n^2 = p^2$, ở đây $m, n$ và $p$ là các độ dài nguyên. Hãy tính cạnh $a$ trong hai trường hợp $M$ ở trong tam giác và $M$ ở ngoài tam giác? (h.12).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-06-12.svg' | relative_url }}" alt="Hình 12: Trường hợp tổng quát với bộ số Pythagore (m, n, p)">
  <figcaption>Hình 12</figcaption>
</figure>

**Giải vắn tắt.**

Với kinh nghiệm giải bài toán 3 và bài toán 4, ta đi đến đáp số:
$$a = \sqrt{p^2 \pm mn\sqrt{3}}.$$
Dấu $+/-$ cho trường hợp $M$ ở trong hay ngoài tam giác tương ứng. Nhưng nếu $M$ ở ngoài tam giác không cần điều kiện $\frac{m}{n} + \frac{n}{m} \ge \sqrt{3}$ (suy từ bất đẳng thức Cauchy).

## BÀI TẬP

**Bài 1.** Cho tam giác đều $ABC$, biết rằng bên trong nó có một điểm $M$ cách các đỉnh khoảng cách $5\text{ cm}$, $12\text{ cm}$ và $13\text{ cm}$. Tính cạnh của tam giác đều đã cho.

*Hướng dẫn* trên hình 13.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-06-13.svg' | relative_url }}" alt="Hình 13: Hướng dẫn Bài tập 1 với bộ số (5, 12, 13)">
  <figcaption>Hình 13</figcaption>
</figure>

**Bài 2.** Cho tam giác vuông cân $ABC$ vuông tại $A$. Giả sử có điểm $M$ ở ngoài tam giác sao cho $MA = 3\text{ cm}$, $MB = 4\text{ cm}$ và $MC = 5\text{ cm}$. Tính diện tích tam giác đã cho.

**Bài 3.** Cho tam giác cân $ABC$, cân tại $A$ và góc $\widehat{BAC} = 20^\circ$. Trên $AB$ lấy điểm $D$ sao cho $AD = BC$. Tính số đo góc $\widehat{BDC}$.
