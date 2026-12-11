---
layout: thtt_article
title: "Học toán như thế nào"
slug: "01-hoc-toan-nhu-the-nao"
section: "Dành cho các bạn Trung học cơ sở"
author: "Nguyễn Văn Vĩnh (ĐHSP TP Hồ Chí Minh)"
issue: 222
month: "12"
year: 1995
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/222/01-hoc-toan-nhu-the-nao/
---

Học toán như thế nào, đó là vấn đề khá rộng. Trong bài này, xin bàn về một khía cạnh. Đối với lời giải của một bài toán có ba yêu cầu có tính chất bắt buộc là:

- Lời giải không có sai lầm.
- Lập luận phải có căn cứ.
- Lời giải phải đầy đủ, không thiếu, không thừa.

Bốn yêu cầu sau đây cũng rất quan trọng đối với việc rèn tư duy lôgic, phương pháp học toán thông minh, sáng tạo:

- Lời giải cần ngắn gọn, đơn giản, hay nhất.
- Lời giải phải rõ ràng, sáng sủa và hợp lí cả về nội dung lẫn hình thức trình bày.
- Cần biết giải thích con đường dẫn đến lời giải, làm cho lời giải dễ hiểu, nhất là khi trình bày miệng lời giải.
- Biết nhận xét, khái quát hóa lời giải, mở rộng bài toán, phát hiện thêm các bài toán mới.

Trong bài toán này chúng tôi muốn trao đổi cùng các bạn về yêu cầu phải biết nhận xét, khái quát hóa lời giải, mở rộng bài toán và phát hiện thêm các bài toán mới.

Chúng ta bắt đầu từ *Bài toán 1*.

### Bài toán 1

Cho hình vuông $ABCD$. $I$ là một điểm bất kì ở trên cạnh $AB$ ($I$ khác $A$ và $B$). Tia $DI$ cắt tia $CB$ tại $E$. Đường thẳng $CI$ cắt đường thẳng $AE$ tại $M$. Chứng minh rằng đường thẳng $DE$ vuông góc với đường thẳng $BM$.

*(Đề thi chọn học sinh giỏi TP Hồ Chí Minh, vòng 2 – 1993–1994)*

**Lời giải.** Trên tia đối của tia $AB$, lấy điểm $J$ sao cho $AJ = BE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/figures/fig-01-hoc-toan-b1.svg' | relative_url }}" alt="Hình vẽ Bài toán 1 — Hình vuông ABCD với điểm J trên tia đối của tia AB">
  <figcaption>Hình 1 — Minh họa lời giải Bài toán 1</figcaption>
</figure>

Ta có:

- $\triangle EBA = \triangle JAD$ (c.g.c) $\Rightarrow AE \perp DJ$.
- $\triangle JBC = \triangle ECD$ (c.g.c) $\Rightarrow JC \perp DE$.

Gọi $H$ là giao điểm của hai đường thẳng $AE$ và $JC$ thì $H$ là trực tâm của tam giác $DEJ$. Dễ thấy $I$ là trực tâm của tam giác $CEJ$, do đó đường thẳng $CM$ vuông góc với đường thẳng $JE$.

Từ $\begin{cases} CM \perp JE \\ DH \perp JE \end{cases} \Rightarrow CM \parallel DH$.

- Tam giác $EDH$ có $IM \parallel DH$, suy ra:
$$\frac{ME}{MH} = \frac{IE}{ID}. \tag{1}$$

- Tam giác $ECD$ có $IB \parallel DC$, suy ra:
$$\frac{BE}{BC} = \frac{IE}{ID}. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra $\dfrac{ME}{MH} = \dfrac{BE}{BC} \Rightarrow BM \parallel CH$.

Kết hợp với $\begin{cases} BM \parallel CH \\ CH \perp DE \end{cases} \Rightarrow BM \perp DE$ (đpcm).

---

Sau khi giải xong *Bài toán 1*, ta có nhận xét: vì $I$ là điểm bất kì lấy trên cạnh $AB$ ($I$ khác $A$ và $B$), ta luôn luôn nhận được kết quả là $BM$ vuông góc với $DE$ tại $F$. Nói cách khác, nếu hình vuông $ABCD$ cố định, điểm $I$ lưu động trên cạnh $AB$ ($I$ khác $A$ và $B$) thì $\widehat{BFD} = 90^\circ$, hay là điểm $F$ chạy trên đường tròn đường kính $BD$ (chưa giới hạn với cách nhìn nhận như vậy), chúng ta đi tới:

### Bài toán 2

Cho hình vuông $ABCD$ cố định. $I$ là một điểm thay đổi trên cạnh $AB$ ($I$ khác $A$ và $B$). Tia $DI$ cắt tia $CB$ tại $E$. Đường thẳng $CI$ cắt đường thẳng $AE$ tại $M$. Đường thẳng $BM$ cắt đường thẳng $DE$ tại $F$. Tìm quỹ tích điểm $F$.

*(Quỹ tích của điểm $F$ là một phần tư đường tròn đường kính $BD$, loại trừ các điểm $A$ và $B$.)*

Sau khi giải xong *Bài toán 2*, chắc các bạn sẽ tự hỏi: nếu điểm $I$ lấy trên cạnh $AB$ thì $\widehat{BFD} = 90^\circ$. Vậy thì nếu $I$ là một điểm bất kì trên tia $AB$ ($I$ khác $A$) thì kết quả còn đúng hay không? Câu trả lời là: kết quả vẫn còn đúng. Và chúng ta đi tới:

### Bài toán 3

Cho hình vuông $ABCD$ cố định. $I$ là một điểm thay đổi trên tia $AB$ ($I$ khác $A$). Tia $DI$ cắt tia $CB$ tại $E$. Đường thẳng $CI$ cắt đường thẳng $AE$ tại $M$. Đường thẳng $BM$ cắt đường thẳng $DE$ tại $F$. Tìm quỹ tích điểm $F$.

Trong trường hợp điểm $B$ nằm giữa hai điểm $A$ và $I$, các bạn chỉ việc chọn điểm $J$ trên cạnh $AB$ sao cho $AJ = BE$. Sau đó, chứng minh tương tự như Bài toán 1 sẽ nhận được kết quả $\widehat{BFD} = 90^\circ$. Quỹ tích là nửa đường tròn đường kính $BD$ (bỏ điểm $A$).

Việc chuyển từ *Bài toán 1* sang các *Bài toán 2* và *Bài toán 3* sẽ được định hình ngay, nếu như các bạn sử dụng *phương pháp tọa độ* để giải *Bài toán 1*.

Thật vậy, chọn hệ trục tọa độ như hình vẽ, và để cho gọn ta chọn đơn vị $1 = DC = DA$. Đặt $\widehat{CDE} = m^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/figures/fig-02-hoc-toan-toado.svg' | relative_url }}" alt="Hình vẽ giải Bài toán 1 bằng phương pháp tọa độ">
  <figcaption>Hình 2 — Giải Bài toán 1 bằng phương pháp tọa độ</figcaption>
</figure>

Ta có, trong hệ tọa độ đã chọn, các điểm:
$$A(0, 1); \quad B(1, 1); \quad C(1, 0); \quad D(0, 0); \quad E(1, \tan m^\circ); \quad I(\cot m^\circ, 1).$$

Khi đó phương trình đường thẳng $AE$ là:
$$\frac{y - 1}{\tan m^\circ - 1} = \frac{x - 0}{1 - 0} \quad \text{hay là:} \quad y = (\tan m^\circ - 1)x + 1.$$

Phương trình đường thẳng $CI$ là:
$$\frac{y - 1}{0 - 1} = \frac{x - \cot m^\circ}{1 - \cot m^\circ} \quad \text{hay là:} \quad y = \frac{x - 1}{\cot m^\circ - 1}.$$

Từ đó suy ra giao điểm $M$ của các đường thẳng $AE$ và $CI$ có tọa độ:
$$x = \frac{\cot m^\circ}{\cot m^\circ + \tan m^\circ - 1}; \qquad y = \frac{1 - \tan m^\circ}{(\cot m^\circ - 1)(\cot m^\circ + \tan m^\circ - 1)}.$$

Viết phương trình đường thẳng $BM$, ta suy ra được đường thẳng $BM$ có hệ số góc $K = -\cot m^\circ$. Đường thẳng $DE$ có hệ số góc là $\tan m^\circ$. Từ đó suy ra: đường thẳng $DE$ vuông góc với đường thẳng $BM$.

Sử dụng phương pháp tọa độ giải *Bài toán 1*, bạn có thể nhận xét ngay được góc $\widehat{CDE} = m^\circ$ có thể được xác định một cách tùy ý chỉ cần $m^\circ$ khác $90^\circ$ và $0^\circ$ (để $\tan m^\circ$ và $\cot m^\circ$ xác định) ta vẫn có hai đường thẳng $DE$ và $BM$ vuông góc với nhau. Chúng ta đi tới:

### Bài toán 4

Cho hình vuông $ABCD$ cố định. $I$ là một điểm chuyển động trên đường thẳng $AB$ ($I$ khác $A$). Đường thẳng $DI$ cắt đường thẳng $CB$ tại $E$. Đường thẳng $CI$ cắt đường thẳng $AE$ tại $M$. Đường thẳng $BM$ cắt đường thẳng $DE$ tại $F$. Tìm quỹ tích của điểm $F$.

Bây giờ chúng ta xét bài toán dưới một góc độ khác.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/figures/fig-03-hoc-toan-b4.svg' | relative_url }}" alt="Hình vẽ Bài toán 4 khi I nằm trên tia đối của tia AB">
  <figcaption>Hình 3 — Trường hợp điểm I nằm trên tia đối của tia AB</figcaption>
</figure>

Xét một vị trí của điểm $I$ trên tia đối của tia $AB$. Nếu thay đổi cách xem xét cấu trúc của hình vẽ, xem $BD$ là phân giác của góc vuông $IBE$ của tam giác $IBE$, còn $BF$ là đường cao thuộc cạnh huyền, chúng ta đi tới:

### Bài toán 5

Cho tam giác $ABC$ ($\widehat{C} = 90^\circ$). Vẽ đường phân giác $CD$ và đường cao $CH$. Từ $D$ dựng $DE$ và $DF$ lần lượt vuông góc với cạnh $CB$ và cạnh $CA$ ($E$ trên $CB$ và $F$ trên $CA$). Chứng minh rằng các đường thẳng $CH$, $AE$ và $BF$ cắt nhau tại một điểm.

---

Các bài toán 2, 3, 4, 5 tương tự với bài toán 1. Việc giải bài toán 1 có thể giúp chúng ta giải các bài toán khác tương tự với nó.

Nhà sư phạm và là nhà toán học nổi tiếng người Mĩ (gốc Hungari) Pôlya có nhận xét: *"Trong toán học sơ cấp cũng như trong toán học cao cấp, phép tương tự có lẽ là có mặt trong mọi phát minh. Trong một số phát minh, phép tương tự chiếm vai trò quan trọng hơn cả."*

Còn đối với nhà thiên văn tài ba Kepler (người Đức), người đã phát minh ra ba định luật nổi tiếng trong thiên văn học mang tên Kepler thì: *"Tôi vô cùng biết ơn các phép tương tự, những người thầy đáng tin cậy nhất của tôi. Các phép tương tự đã giúp tôi khám phá ra các bí mật của tự nhiên, đã giúp tôi vượt qua được mọi trở ngại."*

Quá trình khái quát hóa dựa trên sự vận dụng phép tương tự gắn liền với "phòng thí nghiệm" của tư duy sáng tạo. Có thể nói, đó là một trong những phương tiện quan trọng nhất của việc tự giáo dục, tức là việc mở rộng và đào sâu kiến thức đã có.

Phương pháp học tập khoa học này đòi hỏi sự nỗ lực của bản thân các bạn, trên cơ sở đã nắm vững các phương pháp, đường lối giải những bài toán đã có.
