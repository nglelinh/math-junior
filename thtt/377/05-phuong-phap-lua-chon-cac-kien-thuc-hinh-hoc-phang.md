---
layout: thtt_article
title: "Phương pháp lựa chọn các kiến thức hình học phẳng để giải các bài toán mở rộng không gian"
slug: "05-phuong-phap-lua-chon-cac-kien-thuc-hinh-hoc-phang"
section: "Phương pháp giải toán"
author: "Đào Tam (GV khoa Toán ĐH Vinh, Nghệ An)"
issue: 377
month: "11"
year: 2008
magazine_pages: "9–11"
pages: "9–11"
lang: vi
permalink: /thtt/377/05-phuong-phap-lua-chon-cac-kien-thuc-hinh-hoc-phang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/photos/banner-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Các bạn học sinh khá giỏi toán ở trường phổ thông thường quan tâm phát triển, mở rộng các bài toán từ hình học phẳng thành các bài toán trong không gian. Việc luyện tập thói quen như vậy chẳng những giúp học sinh nâng cao hứng thú học tập mà còn góp phần rèn luyện năng lực tự học, tự khám phá, kiến tạo kiến thức mới.

Nhiều khi thông qua việc xem xét các đối tượng, quan hệ tương tự, xem xét mối quan hệ nhân quả, quan hệ giữa cái chung và cái riêng chúng ta có thể hình dung bài toán hình học không gian được mở rộng từ bài toán phẳng là đúng. Tuy nhiên từ trực giác hình học đến việc kiểm chứng tính đúng đắn của bài toán mới được đề xuất chứa đựng nhiều khó khăn về mặt kĩ thuật: khó khăn nổi bật là cách chuyển tải những tính chất, quan hệ của các đối tượng hình học phẳng sang các đối tượng mới của hình học không gian, liên quan tới các dạng mở rộng số chiều và liên quan tới các dạng tính chất bất biến của các phép biến đổi điểm, không phải bao giờ cũng tương thích.

Để khắc phục khó khăn nêu trên và góp phần nâng cao hiệu quả việc huy động kiến thức của hình học phẳng thích hợp cho việc giải các bài toán mở rộng không gian, chúng tôi chú trọng các biện pháp được đúc kết từ thực tiễn dạy học cách khai thác, mở rộng các bài toán.

## Biện pháp 1

*Từ các bài toán phẳng, nhờ sử dụng quan hệ tương tự giữa các đối tượng, quan hệ nhân quả, mở rộng thành các bài toán không gian và việc giải các bài toán không gian được tiến hành nhờ tách các bộ phận phẳng thích hợp cho việc sử dụng bài toán phẳng ban đầu hoặc sử dụng cách giải tương tự trong mặt phẳng.*

Tác dụng của biện pháp trên là tạo quy trình chuyển việc giải một bài toán trong không gian về giải một nhóm bài toán trong mặt phẳng đã biết phương pháp.

Có thể khảo sát biện pháp trên thông qua các thí dụ sau đây.

### Thí dụ 1

*Cho góc $xOy$ và điểm $A$ nằm trong góc đó.*
*1) Dựng qua $A$ đường thẳng $a$ sao cho $a$ cắt tia $Ox, Oy$ lần lượt tại các điểm $M, N$ sao cho $AM = AN$.*
*2) Dựng qua $A$ đường thẳng $a$ sao cho $a$ cắt $Ox, Oy$ tại các điểm $M$ và $N$ sao cho $\dfrac{AM}{AN} = k$ ($k > 0$ cho trước).*

Có thể giải câu 1 của bài toán bằng hai cách.

- **Cách 1.** Xem $A$ là tâm của hình bình hành dựng được nhờ xác định $O'$ là ảnh của $O$ qua phép đối xứng tâm $A$ và $M, N$ lần lượt là giao của các cặp đường thẳng $(Ox ; O'y')$ và $(Oy ; O'x')$; trong đó $O'x' \parallel Ox$; $O'y' \parallel Oy$ (h. 1).
- **Cách 2.** Xem $M$ là giao của $Ox$ với $O'y'$; trong đó $O'y'$ là ảnh của $Oy$ qua phép đối xứng tâm $A$ (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/figures/fig-05-h1.svg' | relative_url }}" alt="Hình 1 — Thí dụ 1 câu 1">
  <figcaption>Hình 1</figcaption>
</figure>

*Chú ý.* Có thể xem $O'$ là ảnh của $A$ qua phép vị tự $V_{(O, 2)}$.

Câu 2 của bài toán được giải nhờ sử dụng phép vị tự $V_{(A, -k)}$. Việc dựng $a$ quy về dựng điểm $M$ là giao của $Ox$ với $O'y'$ là ảnh của $Oy$ qua phép vị tự nêu trên (h. 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/figures/fig-05-h2.svg' | relative_url }}" alt="Hình 2 — Thí dụ 1 câu 2">
  <figcaption>Hình 2</figcaption>
</figure>

Khi xem trung điểm của đoạn thẳng là trọng tâm của hai đầu mút, tương tự với khái niệm trọng tâm của tam giác chúng ta có thể mở rộng sang bài toán trong không gian như sau:

*Với $G$ là điểm cho trước trong miền góc tam diện $Oxyz$. Hãy dựng mặt phẳng $(\alpha)$ qua $G$ sao cho $(\alpha)$ cắt các cạnh $Ox, Oy, Oz$ của góc tam diện tại các điểm tương ứng $A, B, C$ sao cho tam giác $ABC$ nhận $G$ là trọng tâm.*

Có thể giải bài toán này bằng cách tách các bộ phận phẳng để sử dụng bài toán ban đầu như sau:

- **Cách 1.** Mặt phẳng xác định bởi đường thẳng $Ox$ và điểm $G$ cắt mặt phẳng $yOz$ theo giao tuyến $Ot$. Khi đó $G$ thuộc miền góc $xOt$. Theo thí dụ 1 có thể dựng được đoạn thẳng $AM$ sao cho
$$\frac{GM}{GA} = \frac{1}{2} \qquad (1)$$
với $A \in Ox$, $M \in Ot$ nhờ sử dụng phép vị tự $V_{\left(G, -\frac{1}{2}\right)}$ (h. 3).

Do $M$ thuộc miền góc $yOz$ nên theo câu 1 của thí dụ 1, có thể dựng được đoạn thẳng $BC$ sao cho $B \in Oy$, $C \in Oz$ và $MB = MC$ $(2)$ nhờ phép đối xứng tâm $M$. Từ $(1)$, $(2)$ suy ra $G$ là trọng tâm của tam giác $ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/figures/fig-05-h3.svg' | relative_url }}" alt="Hình 3 — Cách 1 trong không gian">
  <figcaption>Hình 3</figcaption>
</figure>

- **Cách 2.** Xác định $A$ thuộc $Ox$ nhờ sử dụng phép vị tự $V_{(G, -2)}$. Khi đó $A$ là giao điểm của $Ox$ với mặt phẳng là ảnh của mặt phẳng $yOz$. Từ thí dụ 1 dựng được $BC$ nhận $M$ là trung điểm với $B \in Oy$, $C \in Oz$.
- **Cách 3.** Dựng hình hộp $OADC.BA_1G_1C_1$ nhận $OG_1$ làm đường chéo và các cạnh xuất phát từ $O$: $OA, OB, OC$ lần lượt thuộc các tia $Ox, Oy, Oz$, trong đó $G_1$ là ảnh của $G$ qua phép vị tự $V_{(O, 3)}$. Khi đó mặt phẳng $(ABC)$ cắt $OG_1$ tại $G$ và $G$ là trọng tâm tam giác $ABC$ (h. 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/figures/fig-05-h4.svg' | relative_url }}" alt="Hình 4 — Cách 3 dùng hình hộp">
  <figcaption>Hình 4</figcaption>
</figure>

### Thí dụ 2

*Xét bài toán sau: "Cho tam giác $ABC$ vuông tại $A$. Gọi $I$ là trung điểm của đường cao $AH$. Chứng minh rằng*
$$a^2 \overrightarrow{IA} + b^2 \overrightarrow{IB} + c^2 \overrightarrow{IC} = \vec{0}." \qquad (1)$$

Bài toán này được giải nhờ biến đổi tương đương hệ thức $(1)$ về dạng
$$\overrightarrow{AI} = \frac{b^2}{2a^2}\overrightarrow{AB} + \frac{c^2}{2a^2}\overrightarrow{AC}. \qquad (2)$$

Hệ thức $(2)$ được chứng minh nhờ nhân vectơ vế trái của $(1)$ với số $\dfrac{1}{a^2 + b^2 + c^2} = \dfrac{1}{2a^2}$; đồng thời sử dụng hệ thức $\overrightarrow{AI} = \overrightarrow{AM} + \overrightarrow{AN}$ trong hình chữ nhật $AMIN$ ($M \in AB, N \in AC$) và ba tam giác đôi một đồng dạng $AMI, AHB, CAB$ (h. 5).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/figures/fig-05-h5.svg' | relative_url }}" alt="Hình 5 — Tam giác vuông ABC và hình chữ nhật AMIN">
  <figcaption>Hình 5</figcaption>
</figure>

*Chú ý:* $(2) \Leftrightarrow \overrightarrow{AH} = \dfrac{b^2}{a^2}\overrightarrow{AB} + \dfrac{c^2}{a^2}\overrightarrow{AC}. \qquad (3)$

Có thể mở rộng bài toán trên thành bài toán trong không gian như sau:

*Cho tứ diện $OABC$ có các cạnh $OA, OB, OC$ đôi một vuông góc. Gọi $S_O, S_A, S_B, S_C$ lần lượt là diện tích các mặt của tứ diện đối diện với các đỉnh tương ứng $O, A, B, C$. Gọi $I$ là trung điểm đường cao $OH$ của tứ diện. Chứng minh rằng*
$$S_O^2 \overrightarrow{IO} + S_A^2 \overrightarrow{IA} + S_B^2 \overrightarrow{IB} + S_C^2 \overrightarrow{IC} = \vec{0}.$$

Sử dụng hệ thức $S_O^2 = S_A^2 + S_B^2 + S_C^2$ thì hệ thức cần chứng minh tương đương với
$$\overrightarrow{OH} = \frac{S_A^2}{S_O^2}\overrightarrow{OA} + \frac{S_B^2}{S_O^2}\overrightarrow{OB} + \frac{S_C^2}{S_O^2}\overrightarrow{OC}.$$

Từ đó có thể giải bài toán này nhờ sử dụng kiến thức hình phẳng sau (h. 6):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/figures/fig-05-h6.svg' | relative_url }}" alt="Hình 6 — Tứ diện vuông OABC">
  <figcaption>Hình 6</figcaption>
</figure>

Tam giác $AOM$ vuông tại $O$; $M$ là giao của $AH$ với $BC$; $OH$ là đường cao của tam giác vuông $AOM$. Tam giác $BOC$ vuông tại $O$ có đường cao $OM$.

Đặt $OA = a, OB = b, OC = c, AM = x, OM = m$.

Áp dụng hệ thức $(3)$ vào tam giác vuông $OAM$ và $BOC$ ta có
$$\overrightarrow{OH} = \frac{m^2}{x^2}\overrightarrow{OA} + \frac{a^2}{x^2}\overrightarrow{OM}, \qquad (4)$$
$$\overrightarrow{OM} = \frac{c^2}{BC^2}\overrightarrow{OB} + \frac{b^2}{BC^2}\overrightarrow{OC} \Leftrightarrow \overrightarrow{OM} = \frac{c^2}{b^2 + c^2}\overrightarrow{OB} + \frac{b^2}{b^2 + c^2}\overrightarrow{OC}. \qquad (5)$$

Thay $(5)$ vào $(4)$ ta được
$$\overrightarrow{OH} = \frac{S_A^2}{S_O^2}\overrightarrow{OA} + \frac{S_B^2}{S_O^2}\overrightarrow{OB} + \frac{S_C^2}{S_O^2}\overrightarrow{OC}.$$

## Biện pháp 2

*Lựa chọn các phép chiếu song song (đặc biệt là chiếu vuông góc) thích hợp để chuyển việc giải các bài toán trong không gian với giả thiết, kết luận chứa các tính chất bất biến qua các phép chiếu trên về việc giải các bài toán trong mặt phẳng.*

Ngoài hai biện pháp chủ yếu trên chúng ta cũng cần quan tâm biện pháp trải hình không gian lên mặt phẳng, sử dụng định lí Thales trong không gian để chuyển cách giải một số dạng toán trong không gian về giải các bài toán trong mặt phẳng.

Chúng ta sẽ khắc sâu biện pháp 1 và khảo sát biện pháp 2 qua việc tìm tòi lời giải các bài toán sau đây.

### Bài tập

1. Cho tứ diện $ABCD$. Qua các đỉnh $A, B, C, D$ dựng các mặt phẳng $(R), (\alpha), (\beta), (\gamma)$ lần lượt song song với các mặt phẳng chứa các mặt đối diện với các đỉnh $A, B, C, D$ của tứ diện $ABCD$. Các mặt phẳng $(R), (\alpha), (\beta), (\gamma)$ đôi một cắt nhau tạo thành tứ diện $MNPQ$. Chứng minh rằng $A, B, C, D$ tương ứng là trọng tâm các mặt của tứ diện $MNPQ$.
2. Chứng minh rằng nếu một tứ diện có các mặt đôi một có diện tích bằng nhau thì đường vuông góc chung của cặp đường thẳng chứa các cạnh đối diện tương ứng đi qua các trung điểm của cặp cạnh đối diện đó.
3. Cho ba đường thẳng đôi một chéo nhau $a, b, c$. Hãy dựng đường thẳng $d$ cắt các đường thẳng $a, b, c$ tương ứng tại các điểm $A, B, C$ sao cho $\dfrac{BA}{BC} = k$ ($k > 0$).
4. Cho hình chóp $S.ABC$. Gọi $G$ là trọng tâm tam giác $ABC$. Một mặt phẳng $(\alpha)$ cắt các cạnh $SA, SB, SC$ tương ứng tại các điểm $A', B', C'$ và $(\alpha)$ cắt $SG$ tại $G'$. Chứng minh rằng
$$\frac{SA}{SA'} + \frac{SB}{SB'} + \frac{SC}{SC'} = \frac{3SG}{SG'}.$$
