---
layout: thtt_article
title: "Khai thác một bài toán trong Sách giáo khoa"
slug: "06-khai-thac-mot-bai-toan-trong-sach-giao-khoa"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Tất Thu (GV trường THPT Lê Quý Đôn, Biên Hòa, Đồng Nai)"
issue: 386
month: "08"
year: 2009
magazine_pages: "9–11"
pages: "9–11"
lang: vi
permalink: /thtt/386/06-khai-thac-mot-bai-toan-trong-sach-giao-khoa/
---

Có những bài toán việc giải nó rất đơn giản nên chúng ta thường cho rằng nó không hay, nhưng nếu chúng ta chịu khó nghiên cứu kĩ hơn ta sẽ tìm được nhiều kết quả thú vị.

Giả sử tam giác $ABC$ nội tiếp đường tròn $(O)$. Gọi $H$ là trực tâm của tam giác. Kẻ đường kính $BB'$ của đường tròn $(O)$. Xét mối liên hệ giữa hai vectơ $\overrightarrow{AH}$ và $\overrightarrow{B'C}$ ta có bài toán sau.

**✪ BÀI TOÁN GỐC.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Chứng minh rằng $H$ là trực tâm tam giác $ABC$ khi và chỉ khi*

$$\overrightarrow{OH} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}.$$
*(Bài toán 3, SGK Hình học 10 nâng cao, trang 21)*

**Chứng minh.** Tứ giác $AHCB'$ là hình bình hành (Hình 1) nên $\overrightarrow{AH} = \overrightarrow{B'C}$. Nếu ta gọi $M$ là trung điểm của $BC$, thì $\overrightarrow{B'C} = 2\overrightarrow{OM}$, suy ra

$$\overrightarrow{AH} = 2\overrightarrow{OM} = \overrightarrow{OB} + \overrightarrow{OC} \Leftrightarrow \overrightarrow{OH} - \overrightarrow{OA} = \overrightarrow{OB} + \overrightarrow{OC} \Leftrightarrow \overrightarrow{OH} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}. \qquad (1)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/386/figures/06-hinh-1.svg' | relative_url }}" alt="Hình 1 — Đường thẳng Euler và đường tròn Euler của tam giác ABC">
  <figcaption>Hình 1</figcaption>
</figure>

Vậy nếu $H$ là trực tâm thì ta có đẳng thức $(1)$. Ngược lại, giả sử $H'$ là điểm thỏa mãn điều kiện $\overrightarrow{OH'} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}$. Khi đó theo $(1)$ ta có $\overrightarrow{OH} = \overrightarrow{OH'}$, suy ra $H \equiv H'$.

Mặt khác, nếu gọi $G$ là trọng tâm tam giác $ABC$ thì có $3\overrightarrow{OG} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}$. Từ đó $3\overrightarrow{OG} = \overrightarrow{OH} \Leftrightarrow \overrightarrow{GH} = -2\overrightarrow{GO}$, suy ra $O, G, H$ thẳng hàng và điểm $G$ chia đoạn $OH$ theo tỉ số $k = -2$. Vậy ta có bài toán sau.

**✪ Bài toán 1.** *Chứng minh rằng trong một tam giác, trực tâm $H$, tâm đường tròn ngoại tiếp $O$, trọng tâm $G$ nằm trên một đường thẳng và $G$ chia đoạn $OH$ theo tỉ số $k = -2$ (Đường thẳng Euler).*

Sử dụng các kết quả trên ta dễ dàng giải được các bài toán sau.

**✪ Bài toán 2.** *Cho tam giác $ABC$ nội tiếp đường tròn tâm $O$. Gọi $G$ là trọng tâm tam giác. Trên các đoạn $OA, OB, OC$ lấy các điểm $A_1, B_1, C_1$ theo thứ tự thỏa mãn $\dfrac{OA}{OA_1} = \dfrac{OB}{OB_1} = \dfrac{OC}{OC_1} = 3$. Chứng minh rằng $G$ là trực tâm tam giác $A_1B_1C_1$.*

**Lời giải.** Từ giả thiết ta có $\overrightarrow{OA} = 3\overrightarrow{OA_1}$, $\overrightarrow{OB} = 3\overrightarrow{OB_1}$, $\overrightarrow{OC} = 3\overrightarrow{OC_1}$; mà $G$ là trọng tâm tam giác $ABC$ nên

$$3\overrightarrow{OG} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} \Rightarrow 3\overrightarrow{OG} = 3\overrightarrow{OA_1} + 3\overrightarrow{OB_1} + 3\overrightarrow{OC_1} \Rightarrow \overrightarrow{OG} = \overrightarrow{OA_1} + \overrightarrow{OB_1} + \overrightarrow{OC_1}.$$

Từ kết quả bài toán gốc suy ra $G$ là trực tâm tam giác $A_1B_1C_1$.

**✪ Bài toán 3.** *Cho tam giác $ABC$ nội tiếp đường tròn tâm $O$ và $H$ là trực tâm tam giác. Trên các tia đối của tia $OA, OB, OC$ lấy các điểm $A_1, B_1, C_1$ theo thứ tự thỏa mãn $\dfrac{OA_1}{OA} = \dfrac{OB_1}{OB} = \dfrac{OC_1}{OC} = 3$. Chứng minh rằng $H$ là trọng tâm tam giác $A_1B_1C_1$.* *(Hướng dẫn: Chứng minh tương tự bài toán 2).*

Từ nhận xét ta có $\overrightarrow{AH} = 2\overrightarrow{OM}$ (Hình 1), nên nếu gọi $E$ là trung điểm của $AH$ thì $\overrightarrow{EH} = \overrightarrow{OM}$. Suy ra tứ giác $EOMH$ là hình bình hành, từ đó $ME$ và $HO$ cắt nhau tại điểm $K$ là trung điểm của mỗi đường. Mặt khác, tam giác $EA_1M$ vuông tại $A_1$ suy ra $K$ là tâm đường tròn đi qua $E, A_1, M$. Hơn nữa $KE = \dfrac{1}{2}OA$. Vậy ta có bài toán sau đây.

**✪ Bài toán 4.** *Chứng minh rằng trong một tam giác bất kì, trung điểm các cạnh, chân các đường cao, trung điểm các đoạn thẳng nối trực tâm với các đỉnh nằm trên một đường tròn $(K)$ và $K$ là trung điểm của đoạn nối trực tâm và tâm đường tròn ngoại tiếp tam giác $ABC$, bán kính của đường tròn $(K)$ bằng một nửa bán kính đường tròn ngoại tiếp tam giác $ABC$.*

Trở lại bài toán gốc thì tứ giác $AHCB'$ là hình bình hành nên $B'H$ đi qua trung điểm $M$ của $BC$. Hay ba điểm $B', H, M$ thẳng hàng. Từ đó ta có bài toán sau đây.

**✪ Bài toán 5.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Gọi $M, N, P$ lần lượt là trung điểm của các cạnh $BC, CA, AB$. Kẻ các đường kính $AA', BB', CC'$. Chứng minh rằng các đường thẳng $A'M, B'N, C'P$ đồng quy tại một điểm.*

Ta dễ dàng giải quyết được bài toán và mở rộng bài toán này cho hình tứ giác và khối tứ diện.

**✪ Bài toán 6.** *Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$. Gọi $A_1, B_1, C_1, D_1$ lần lượt là trọng tâm của các tam giác $BCD, ACD, ABD, ABC$. Kẻ các đường kính $AA', BB', CC', DD'$ của đường tròn $(O)$. Chứng minh rằng các đường thẳng $A_1A', B_1B', C_1C', D_1D'$ đồng quy tại một điểm.*

**Hướng dẫn & Lời giải.** Ta dự đoán điểm đồng quy $H$ được xác định bởi hệ thức $\overrightarrow{GH} = -\overrightarrow{GO}$, tức lấy $H$ đối xứng với $O$ qua $G$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/386/figures/06-hinh-2.svg' | relative_url }}" alt="Hình 2 — Điểm đồng quy H trong tứ giác nội tiếp ABCD">
  <figcaption>Hình 2</figcaption>
</figure>

Khi đó ta có

$$\overrightarrow{A'A_1} = \overrightarrow{A'O} + \overrightarrow{OA_1} = \overrightarrow{OA} + \frac{1}{3}(\overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD}) = \frac{2}{3}(\overrightarrow{OA} + 2\overrightarrow{OG}).$$

$$\overrightarrow{A_1H} = \overrightarrow{A_1A'} + \overrightarrow{A'O} + \overrightarrow{OH} = \overrightarrow{A_1A'} + \overrightarrow{OA} + 2\overrightarrow{OG} = \overrightarrow{A_1A'} + \frac{3}{2}\overrightarrow{A'A_1} = -\frac{1}{2}\overrightarrow{A_1A'}.$$

Suy ra $A'A_1$ đi qua $H$. Chứng minh tương tự thì $B_1B', C_1C', D_1D'$ cũng đi qua $H$. Vậy bốn đường thẳng nói trên đồng quy tại $H$.

Giải xong bài toán trên ta thấy tứ giác $MHPO$ là hình bình hành nên $OP \parallel MH$, mà $OP \perp CD$ suy ra $MH \perp CD$. Vậy ta có bài toán sau:

**✪ Bài toán 7.** *Chứng minh rằng đối với một tứ giác nội tiếp thì bốn đường thẳng trong đó mỗi đường thẳng đi qua trung điểm của cạnh và vuông góc với cạnh đối diện đồng quy tại một điểm.*

Bây giờ ta sẽ mở rộng bài toán 6 ra không gian.

**✪ Bài toán 8.** *(Đề thi HSG Quốc gia năm học 1998 – 1999)* *Cho tứ diện $ABCD$ nội tiếp mặt cầu $(O)$. Gọi $A_0, B_0, C_0, D_0$ lần lượt là trọng tâm của các mặt $BCD, ACD, ABD, ABC$. Kẻ các đường kính $AA_1, BB_1, CC_1, DD_1$ của mặt cầu $(O)$. Chứng minh rằng:*
a) *Các đường thẳng $A_1A_0, B_1B_0, C_1C_0, D_1D_0$ đồng quy tại điểm $H$.*
b) *Các đường thẳng đi qua $H$ và trung điểm của cạnh thì vuông góc với cạnh đối diện.*

**Lời giải.** a) Gọi $H$ là điểm thỏa mãn $\overrightarrow{OH} = 2\overrightarrow{OG}$, khi đó

$$\overrightarrow{A_1A_0} = \overrightarrow{A_1O} + \overrightarrow{OA_0} = \overrightarrow{OA} + \frac{1}{3}(\overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD}) = \frac{2}{3}(\overrightarrow{OA} + 2\overrightarrow{OG}),$$

$$\overrightarrow{A_0H} = \overrightarrow{A_0A_1} + \overrightarrow{A_1O} + \overrightarrow{OH} = \overrightarrow{A_0A_1} + (\overrightarrow{OA} + 2\overrightarrow{OG}) = \frac{1}{2}\overrightarrow{A_1A_0}.$$

Suy ra $A_0, A_1, H$ thẳng hàng hay $A_0A_1$ đi qua $H$. Tương tự $B_0B_1, C_0C_1, D_0D_1$ cũng đi qua $H$.

b) Gọi $M, N$ thứ tự là trung điểm của $AB$ và $CD$, ta có

$$\overrightarrow{MH} = \overrightarrow{MO} + \overrightarrow{OH} = -\frac{1}{2}(\overrightarrow{OA} + \overrightarrow{OB}) + \frac{1}{2}(\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD}) = \overrightarrow{ON},$$

mà $ON \perp CD$ nên $MH \perp CD$. Chứng minh hoàn toàn tương tự ta có các đường thẳng đi qua $H$ và trung điểm của một cạnh thì vuông góc với cạnh đối diện.

---

Để kết thúc bài viết, chúng tôi xin nêu ra bài toán sau đây là sự mở rộng của bài toán 4 *(bạn đọc xem như một bài tập)*:

*Cho tứ giác $ABCD$. Gọi $A_1, B_1, C_1, D_1$ lần lượt là trọng tâm của các tam giác $BCD, ACD, ABD, ABC$. Chứng minh rằng tứ giác $ABCD$ nội tiếp khi và chỉ khi tứ giác $A_1B_1C_1D_1$ nội tiếp.*
