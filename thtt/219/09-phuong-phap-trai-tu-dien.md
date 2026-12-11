---
layout: thtt_article
title: "Phương pháp trải tứ diện"
slug: "09-phuong-phap-trai-tu-dien"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Trịnh Vinh Ngọc"
issue: 219
month: "9"
year: 1995
magazine_pages: "15–16"
pages: "15–16"
lang: vi
permalink: /thtt/219/09-phuong-phap-trai-tu-dien/
---

Khi giải các bài toán về tứ diện, ngoài những loại tứ diện với tính chất của nó mà học sinh đã được làm quen trong bộ đề thi tuyển sinh đại học môn Toán như tứ diện vuông, đều, gần đều, trực giao..., còn có những tứ diện với dữ kiện mà cách giải nó tương đối đặc biệt. Nó đòi hỏi học sinh tư duy sắc sảo, biết tìm mối quan hệ trong dữ kiện mới tìm ra lời giải hoặc lời giải đơn giản hơn. Trong bài viết này trình bày suy nghĩ về cách giải đó mà tôi đặt tên là: **phương pháp trải tứ diện**.

Nội dung chủ yếu của phương pháp này là: dựa vào dữ kiện của bài toán đã cho, nhất là dữ kiện tổng các góc phẳng bằng $90^\circ$ hoặc $180^\circ$, từ đó khai triển tứ diện, trải tứ diện đó lên một mặt phẳng sao cho phù hợp, tức là được một đa giác có tính chất đặc biệt và giải bài toán đó trên đa giác mới tạo thành.

---

### Bài toán 1

*Tứ diện $SABC$ có các mặt $SAB, SBC, SCA$ tương đương (cùng diện tích) và tổng các góc phẳng ở đỉnh $S$ bằng $180^\circ$. Chứng minh tứ diện $SABC$ là tứ diện gần đều.* *(Đề 138 bộ đề thi ĐH)*

Bài toán này đã có cách giải trong hướng dẫn giải đề thi tuyển sinh, nhưng tương đối dài và khó hiểu đối với học sinh.

Sau nhiều đêm suy nghĩ khai thác giả thiết tổng các góc phẳng ở đỉnh $S$ bằng $180^\circ$, tôi đã có cách giải sau:

**Giải:** Cắt tứ diện theo các cạnh $SB, AB, BC$ rồi trải lên mặt phẳng $(SAC)$. Gọi $SA = a, SB = b, SC = c$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/219/figures/fig-14-trai-tu-dien-b1.svg' | relative_url }}" alt="Tứ diện SABC và hình trải trên mặt phẳng (SAC) tạo hình chữ nhật AHKC">
  <figcaption>Hình vẽ Bài toán 1</figcaption>
</figure>

Do $\operatorname{dt}(SB_1 C) = \operatorname{dt}(SAB')$ (và $SB_1 = SB' = b$) nên đường cao $AH$ của $\triangle SAB'$ bằng đường cao $CK$ của $\triangle SB_1 C$.

Mặt khác vì $\widehat{ASB'} + \widehat{B_1 SC} + \widehat{CSA} = 180^\circ$ nên $B', S, B_1$ thẳng hàng $\Rightarrow$ tứ giác $AHKC$ là hình chữ nhật $\Rightarrow SL = CK = AH$ ($SL$ là đường cao của $\triangle SAC$) $\Rightarrow AC = SB = b$ (do $\operatorname{dt}(SAC) = \operatorname{dt}(SCB_1)$) $\Rightarrow$ tứ giác $SB'AC$ là hình bình hành $\Rightarrow AB' = SC = c$.

Tương tự $SA = B_1 C = a$. Vậy tứ diện $SABC$ là tứ diện gần đều.

---

### Bài toán 2

*Tứ diện $ABCD$ có các góc phẳng ở đỉnh $A$ bằng 1 vuông và $AB = AC + AD$. Chứng minh rằng tổng các góc phẳng ở đỉnh $B$ bằng 1 vuông.* *(Hình học không gian Sarưgin)*

Ta có thể giải bài toán này bằng phương pháp lượng giác bằng cách gọi $\alpha, \beta, \gamma$ là 3 góc phẳng ở đỉnh $B$ thì $0 < \alpha, \beta, \gamma < \dfrac{\pi}{2}$ và ta chỉ việc chứng minh $\cos(\alpha + \beta) = \sin\gamma$ nhờ việc xét các tam giác vuông là xong. Điều này không khó khăn lắm, xin nhường bạn đọc.

Ở đây tôi muốn trình bày cách giải thứ 2. Bài toán yêu cầu chứng minh $\alpha + \beta + \gamma = \dfrac{\pi}{2}$ nghĩa là tổng $\alpha + \beta + \gamma$ bằng 1 góc vuông của 1 hình vuông, 1 hình chữ nhật... Và với giả thiết $AB = AC + AD$ gợi cho ta «lắp ghép» các mặt bên của tứ diện đã cho, và ta có một kết quả thú vị.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/219/figures/fig-15-trai-tu-dien-b2.svg' | relative_url }}" alt="Trải các mặt bên tứ diện ABCD ghép thành hình vuông APQR">
  <figcaption>Hình vẽ Bài toán 2</figcaption>
</figure>

**Giải:** Cắt các mặt bên của tứ diện $ABCD$ rồi ghép lại như hình vẽ. Rõ ràng $APQR$ là hình vuông (cạnh bằng $AB = AC + AD$) $\Rightarrow$:
$$\widehat{ABC} + \widehat{CBD} + \widehat{DBA} = \widehat{RQD} + \widehat{DQC} + \widehat{CQP} = \frac{\pi}{2} \quad \text{(đpcm)}.$$

Cách chứng minh chi tiết đơn giản — xin nhường các bạn.

---

### Bài toán 3

*Hình chóp đều $SABC$ đỉnh $S$ có $\widehat{ASB} = 30^\circ$, $AB = a$. Lấy $B', C'$ lần lượt thuộc cạnh $SB, SC$. Xác định vị trí của $B', C'$ sao cho chu vi tam giác $AB'C'$ nhỏ nhất.* *(Đề 27 bộ đề thi ĐH)*

**Giải:** Cắt tứ diện theo các cạnh $SA, AC, AB$ rồi trải mặt xung quanh *(hình vẽ)* ta có:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/219/figures/fig-16-trai-tu-dien-b3.svg' | relative_url }}" alt="Hình chóp đều SABC và hình trải mặt xung quanh thành tam giác vuông cân SAA'">
  <figcaption>Hình vẽ Bài toán 3</figcaption>
</figure>

$\triangle SAA'$ là tam giác vuông cân (vì $\widehat{ASA'} = 3 \times 30^\circ = 90^\circ$ và $SA = SA'$). Độ dài chu vi của $\triangle AB'C'$ bằng độ dài đường gấp khúc $AB'C'A'$.

Độ dài này ngắn nhất khi và chỉ khi $A, B', C', A'$ thẳng hàng, tức là khi $B' \equiv B_0$, $C' \equiv C_0$, tức là ta đã xác định được vị trí của $B', C'$ trên $SB, SC$.

Để chặt chẽ hơn ta cần tính $BB_0, CC_0$: Do $\widehat{ASA'} = 90^\circ \Rightarrow \widehat{SAB_0} = 45^\circ \Rightarrow \widehat{BAB_0} = 30^\circ$ (vì $\triangle SAB$ cân tại $S$ có góc ở đỉnh $30^\circ$ nên $\widehat{SAB} = 75^\circ$). Từ đó $\widehat{ABB_0} = 75^\circ$ và $\widehat{AB_0 B} = 75^\circ \Rightarrow \triangle ABB_0$ cân tại $A$? *(Áp dụng định lí hàm số sin cho $\triangle ABB_0$, ta tính được $BB_0 = \dfrac{2a}{\sqrt{2} + \sqrt{3}}$.)*

---

### Bài toán 4

*(Đề thi học sinh giỏi quốc gia môn Toán 12 năm học 1991–1992)*

*Giả sử tứ diện $ABCD$ thỏa mãn các điều kiện:*
1. $\widehat{ACD} + \widehat{BCD} = 180^\circ$.
2. *Tổng các góc phẳng ở đỉnh $A$ bằng tổng các góc phẳng ở đỉnh $B$ và bằng $180^\circ$.*

*Hãy tính diện tích toàn phần của tứ diện theo $AC + CB = k$ và $\widehat{ACB} = \alpha$.*

Bài toán này đã được giải bằng cách quay các $\triangle CAB, CAD, CBD$ theo thứ tự quanh các trục $AB, AD, BD$ đến nằm trên mặt phẳng $(ABD)$ để thành các $\triangle C_1 AB, C_2 AD, C_3 BD$ sao cho $C_1, D$ nằm khác phía đối với $AB$; $C_2, B$ nằm khác phía đối với đường thẳng $AD$, v.v... *(Các bạn có thể xem lời giải trong số 1/1993.)*

Ở đây do điều kiện tổng các góc phẳng ở đỉnh $A$ và $B$ đều bằng $180^\circ$ gợi cho ta tính thẳng hàng của các đỉnh sau khai triển và điều kiện $\widehat{ACD} + \widehat{BCD} = 180^\circ$ gợi cho ta điều kiện cho 1 tứ giác phẳng nội tiếp. Bởi vậy ta có thể giải nó bằng cách trải như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/219/figures/fig-17-trai-tu-dien-b4.svg' | relative_url }}" alt="Tứ diện ABCD và hình trải tạo tứ giác nội tiếp C1C2DC3">
  <figcaption>Hình vẽ Bài toán 4</figcaption>
</figure>

**Giải:** Cắt tứ diện theo các cạnh $CA, CB, CD$ rồi ghép các $\triangle CAD, CBD, CAB$ xuống mặt phẳng $(ABD)$ ta có:
- $A, C_1, C_2$ thẳng hàng;
- $B, C_1, C_3$ thẳng hàng;
- Tứ giác $C_1 C_2 D C_3$ nội tiếp *(hình vẽ)*.

Đến đây cách tính $S_{\text{tp}}$ giống như lời giải ở số 1/1993.

*Tôi xin chân thành cảm ơn các đồng nghiệp trong Tổ toán trường PTTH năng khiếu Hà Tĩnh đã góp ý cho bài báo nhỏ này của tôi.*
