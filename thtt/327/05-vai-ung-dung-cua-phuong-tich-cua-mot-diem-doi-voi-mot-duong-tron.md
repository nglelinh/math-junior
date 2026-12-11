---
layout: thtt_article
title: "Vài ứng dụng của phương tích của một điểm đối với một đường tròn"
slug: "05-vai-ung-dung-cua-phuong-tich-cua-mot-diem-doi-voi-mot-duong-tron"
section: "Phương pháp giải toán"
author: "Trần Văn Xuân (GV Trường CĐSP Bạc Liêu)"
issue: 327
month: "09"
year: 2004
magazine_pages: "6–8"
pages: "6–8"
lang: vi
permalink: /thtt/327/05-vai-ung-dung-cua-phuong-tich-cua-mot-diem-doi-voi-mot-duong-tron/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/327/photos/banner-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Khái niệm phương tích của một điểm đối với một đường tròn cũng như khái niệm trục đẳng phương của hai đường tròn đã được nêu trong sách giáo khoa Hình học lớp 10. Ở bài báo này chúng tôi nêu thêm một số ứng dụng có liên quan tới các khái niệm đó.

### I) Chứng minh 3 điểm thẳng hàng

*Để chứng minh 3 điểm thẳng hàng ta có thể chứng minh chúng có cùng phương tích đối với hai đường tròn hoặc chúng là tâm của các đường tròn đôi một nhận một đường thẳng duy nhất làm trục đẳng phương.*

**Ví dụ 1.** Cho tứ giác $ABCD$ có các cạnh $AB$ và $CD$ cắt nhau tại $I$, $AD$ và $BC$ cắt nhau tại $K$.

a) Chứng minh trực tâm của các tam giác $AID, ABK, BCI, CDK$ thẳng hàng.

b) Chứng minh trung điểm của các đoạn thẳng $AC, BD, IK$ thẳng hàng.

*Lời giải.* a) Kí hiệu $(X, YZ)$ là đường tròn tâm $X$ bán kính $YZ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/327/figures/ppgt-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tứ giác ABCD, đường thẳng Gauss O1O2O3 vuông góc đường thẳng trực tâm HJ">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $O_1, O_2$ lần lượt là trung điểm của $AC, BD$. Các đường cao của $\triangle CDK$ lần lượt là $CC', DD', KK'$ và $H$ là trực tâm (hình 1). Ta có:

$$\mathscr{P}_{H/(O_1, O_1A)} = \overline{HC} \cdot \overline{HC'}; \quad \mathscr{P}_{H/(O_2, O_2B)} = \overline{HD} \cdot \overline{HD'}.$$

Xét đường tròn đường kính $CD$ có $\overline{HC} \cdot \overline{HC'} = \overline{HD} \cdot \overline{HD'}$, do đó $H$ thuộc trục đẳng phương của hai đường tròn $(O_1, O_1A)$; $(O_2, O_2B)$.

Chứng minh tương tự trực tâm các tam giác $AID, ABK, BCI$ cũng có cùng phương tích đối với hai đường tròn $(O_1, O_1A)$ và $(O_2, O_2B)$. Ta có điều cần chứng minh.

b) Gọi $O_3$ là trung điểm $IK$, ta cũng chứng minh được $\mathscr{P}_{H/(O_2, O_2B)} = \mathscr{P}_{H/(O_3, O_3K)}$.

Xét trực tâm $J$ của $\triangle BCI$, khi đó $\mathscr{P}_{J/(O_1, O_1A)} = \mathscr{P}_{J/(O_2, O_2B)} = \mathscr{P}_{J/(O_3, O_3K)}$, suy ra ba đường tròn này đôi một nhận đường thẳng $HJ$ làm trục đẳng phương, vì vậy $O_1, O_2, O_3$ thẳng hàng. Ta còn thấy rằng $HJ \perp O_1O_3$ (Các bạn có thể xem thêm một số cách giải khác của câu b) ở bài T7/308, THTT số 312, tháng 6 năm 2003).

**Ví dụ 2.** Cho tam giác $ABC$ có các phân giác (trong và ngoài) tại các đỉnh $A, B, C$ lần lượt cắt các cạnh đối tại $D$ và $D'$, $E$ và $E'$, $K$ và $K'$. Chứng minh trung điểm của các đoạn $DD', EE', KK'$ thẳng hàng.

*Lời giải (Bạn đọc tự vẽ hình).* Gọi $O_1, O_2, O_3$ theo thứ tự là trung điểm $DD', EE', KK'$. Giả sử $(O, R)$ là đường tròn ngoại tiếp $\triangle ABC$, bán kính $R$. Vì $\triangle O_1BA \sim \triangle O_1AC$ nên $O_1B \cdot O_1C = O_1A^2 = O_1D^2$, từ đó

$$\mathscr{P}_{O_1/(O, R)} = \overline{O_1B} \cdot \overline{O_1C} = O_1D^2 = O_1O^2 - R^2$$

nhưng $\mathscr{P}_{O/(O_1, O_1D)} = OO_1^2 - O_1D^2$. Suy ra:

$$\mathscr{P}_{O/(O_1, O_1D)} = R^2.$$

Chứng minh tương tự $\mathscr{P}_{O/(O_2, O_2E)} = \mathscr{P}_{O/(O_3, O_3K)} = R^2$.

Mặt khác nếu gọi $H$ là trực tâm $\triangle DEK$, tương tự như ví dụ 1 ta chứng minh được:

$$\mathscr{P}_{H/(O_1, O_1D)} = \mathscr{P}_{H/(O_2, O_2E)} = \mathscr{P}_{H/(O_3, O_3K)}.$$

Vậy ba đường tròn $(O_1), (O_2), (O_3)$ đôi một nhận đường thẳng $OH$ làm trục đẳng phương nên $O_1, O_2, O_3$ thẳng hàng.

**Ví dụ 3.** Cho tứ giác lồi $ABCD$. Qua đỉnh $D$ của tứ giác kẻ các đường thẳng $a \perp DA, b \perp DB, c \perp DC$. Các đường thẳng $a, b, c$ này theo thứ tự cắt các đường thẳng $BC, CA, AB$ tại $A', B', C'$. Chứng minh $A', B', C'$ thẳng hàng.

*Lời giải (Bạn đọc tự vẽ hình).* Gọi trung điểm của $AA', BB', CC'$ lần lượt là $O_1, O_2, O_3$ thế thì $\mathscr{P}_{D/(O_1, O_1A)} = \mathscr{P}_{D/(O_2, O_2B)} = \mathscr{P}_{D/(O_3, O_3C)} = 0$.

Mặt khác nếu gọi $H$ là trực tâm $\triangle ABC$ thì tương tự ví dụ 1 có $\mathscr{P}_{H/(O_1, O_1A)} = \mathscr{P}_{H/(O_2, O_2B)} = \mathscr{P}_{H/(O_3, O_3C)}$. Từ đó $O_1, O_2, O_3$ thẳng hàng.

Gọi $P, Q, R$ lần lượt là trung điểm của $BC, CA, AB$. Sử dụng định lí Mê-nê-la-uýt cho $\triangle PQR$ và ba điểm thẳng hàng $O_1, O_2, O_3$ ta có:

$$\frac{\overline{O_1Q}}{\overline{O_1R}} \cdot \frac{\overline{O_2R}}{\overline{O_2P}} \cdot \frac{\overline{O_3P}}{\overline{O_3Q}} = 1.$$

Nhưng $\dfrac{\overline{O_1Q}}{\overline{O_1R}} = \dfrac{\overline{A'C}}{\overline{A'B}}$; $\dfrac{\overline{O_2R}}{\overline{O_2P}} = \dfrac{\overline{B'A}}{\overline{B'C}}$; $\dfrac{\overline{O_3P}}{\overline{O_3Q}} = \dfrac{\overline{C'B}}{\overline{C'A}}$.

Áp dụng định lí Mê-nê-la-uýt đảo cho $\triangle ABC$ ta có $A', B', C'$ thẳng hàng.

### II. Chứng minh ba đường thẳng đồng quy

*Ta chứng minh ba đường thẳng đó là các trục đẳng phương của từng cặp hai đường tròn có tâm không thẳng hàng.*

**Ví dụ 1.** Cho đường tròn tâm $O$ và hai đường kính $AB, CD$. Tiếp tuyến với $(O)$ tại $B$ cắt $AC$ tại $P$, $PD$ cắt đường tròn $(O)$ lần nữa tại $G$. Chứng minh $AG, BC, PO$ đồng quy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/327/figures/ppgt-hinh-2.svg' | relative_url }}" alt="Hình 2 — Chứng minh AG, BC, PO đồng quy bằng trục đẳng phương">
  <figcaption>Hình 2</figcaption>
</figure>

*Lời giải (Hình 2).* Gọi $I$ là trung điểm $PA$, $I'$ là trung điểm $PC$. Ta thấy bốn điểm $O, B, C, I$ nằm trên đường tròn $(\omega)$ đường kính $BI$. Mặt khác $\widehat{GAI'} = \widehat{CDG} = \widehat{COI'} = \widehat{GOI'}$ (do $OC = OG, I'C = I'G$) suy ra bốn điểm $O, A, G, I'$ nằm trên đường tròn $(\omega')$. Thế thì:

$$\mathscr{P}_{O/(\omega)} = \mathscr{P}_{O/(\omega')} = 0.$$

Hơn nữa $\mathscr{P}_{P/(\omega)} = \overline{PI} \cdot \overline{PC} = \overline{PA} \cdot \overline{PI'} = \mathscr{P}_{P/(\omega')}$. Suy ra $OP$ là trục đẳng phương của $(\omega)$ và $(\omega')$.

Nhưng $AG$ là trục đẳng phương của $(O)$ và $(\omega')$, $BC$ là trục đẳng phương của $(O)$ và $(\omega)$. Vậy $AG, BC, PO$ đồng quy.

**Ví dụ 2.** Cho $\triangle ABC$ và đường thẳng $d$, gọi $A', B', C'$ lần lượt là hình chiếu của $A, B, C$ trên $d$. Gọi $d_1, d_2, d_3$ lần lượt là các đường thẳng đi qua $A', B', C'$ và vuông góc với $BC, CA, AB$. Chứng minh $d_1, d_2, d_3$ đồng quy.

*Lời giải (Bạn đọc tự vẽ hình).* Gọi $O_1, O_2, O_3$ lần lượt là trung điểm của $BC, CA, AB$. Ta có $O_1B' = O_1C'$; $O_2C' = O_2A'$; $O_3A' = O_3B' \Rightarrow (O_1, O_1C')$ cắt $(O_2, O_2C')$ tại $C'$. Ta có $d_3$ là trục đẳng phương của $(O_1, O_1C')$ và $(O_2, O_2C')$. Tương tự $d_2$ là trục đẳng phương của $(O_3, O_3B')$ và $(O_1, O_1B')$; $d_1$ là trục đẳng phương của $(O_2, O_2A')$ và $(O_3, O_3A')$. Vậy chúng đồng quy.

### III. Ứng dụng của hiệu phương tích của một điểm đối với 2 đường tròn

**Tính chất.** Cho hai đường tròn $(O, R)$ và $(O', R')$ có trục đẳng phương là $\Delta$. Khi đó với điểm $M$ tùy ý ta có:

$$\mathscr{P}_{M/(O)} - \mathscr{P}_{M/(O')} = 2\overrightarrow{OO'} \cdot \overrightarrow{NM},$$

trong đó $N$ là hình chiếu của $M$ lên $\Delta$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/327/figures/ppgt-hinh-3.svg' | relative_url }}" alt="Hình 3 — Hiệu phương tích của điểm M đối với hai đường tròn">
  <figcaption>Hình 3</figcaption>
</figure>

*Chứng minh (hình 3).* Gọi $I$ là trung điểm $OO'$; $K$ là hình chiếu của $M$ trên $OO'$; $H$ là giao điểm của $\Delta$ và $OO'$ ta có:

$$\mathscr{P}_{M/(O, R)} - \mathscr{P}_{M/(O', R')} = (MO^2 - MO'^2) - (R^2 - R'^2)$$
$$= OK^2 - O'K^2 - (OH^2 - O'H^2) = 2\overrightarrow{OO'} \cdot \overrightarrow{IK} - 2\overrightarrow{OO'} \cdot \overrightarrow{IH}$$
$$= 2\overrightarrow{OO'} \cdot \overrightarrow{HK} = 2\overrightarrow{OO'} \cdot \overrightarrow{NM} \quad (\text{đpcm}).$$

Tính chất này sử dụng có hiệu quả đối với một số bài toán chứng minh độ dài của một đoạn thẳng không đổi nếu biết khéo léo chọn trục đẳng phương $\Delta$ và điểm $M$.

**Ví dụ 1.** Một điểm cố định $A$ không nằm trên đường tròn cố định $(O, R)$ và điểm $M$ nằm trên đường tròn đó. Chứng minh rằng trục đẳng phương của hai đường tròn $(O, R)$ và $(M, MA)$ luôn tiếp xúc với một đường tròn cố định khi điểm $M$ chạy trên $(O, R)$.

*Lời giải (Bạn đọc tự vẽ hình).* Gọi $\Delta$ là trục đẳng phương của $(O, R)$ và $(M, MA)$; $A'$ là hình chiếu của $A$ trên $\Delta$ thì:

$$\mathscr{P}_{A/(O, R)} - \mathscr{P}_{A/(M, MA)} = 2\overrightarrow{OM} \cdot \overrightarrow{A'A} \Rightarrow AO^2 - R^2 = 2\overrightarrow{OM} \cdot \overrightarrow{A'A}$$
$$\Rightarrow |AO^2 - R^2| = 2 \cdot R \cdot A'A \Rightarrow A'A = \frac{|AO^2 - R^2|}{2R} \quad (\text{không đổi}),$$

$A$ cố định, vậy $\Delta$ tiếp xúc với đường tròn $(A, A'A)$.

**Ví dụ 2.** Cho hai đường tròn cố định $(O), (O')$. Tiếp tuyến của $(O)$ tại điểm $M$ nào đó trên $(O)$ cắt $(O')$ tại $A, B$. Gọi $\omega$ là tâm đường tròn ngoại tiếp $\triangle OAB$. Chứng minh $\omega O'$ không đổi khi điểm $M$ chạy trên đường tròn $(O)$.

*Lời giải (Bạn đọc tự vẽ hình).* Gọi $R$ là bán kính đường tròn $(O)$. Rõ ràng $AB$ là trục đẳng phương của $(\omega)$ và $(O')$ do đó:

$$\mathscr{P}_{O/(O')} - \mathscr{P}_{O/(\omega)} = 2\overrightarrow{O'\omega} \cdot \overrightarrow{MO} \Rightarrow |\mathscr{P}_{O/(O')}| = 2 \cdot O'\omega \cdot R \Rightarrow O'\omega = \frac{|\mathscr{P}_{O/(O')}|}{2R} \quad \text{không đổi.}$$

### Bài tập đề nghị

- **Bài 1.** Cho hai điểm cố định $A, B$. Hai đường tròn thay đổi $(O), (O')$ theo thứ tự tiếp xúc với $AB$ tại $A$ và $B$. Gọi $M, N$ là các giao điểm của $(O, OB)$ và $(O', O'A)$. Chứng minh $M, N$ nằm trên trục đẳng phương của $(O)$ và $(O')$.
- **Bài 2.** Cho $\triangle ABC$, dựng đường tròn đi qua $A, B$ có tâm trên $AC$ và đường tròn đi qua $A, C$ có tâm nằm trên $AB$. Chứng minh rằng trục đẳng phương của hai đường tròn ấy đi qua tâm đường tròn ngoại tiếp $\triangle ABC$.
- **Bài 3.** Cho hai đường tròn cố định $(A, R)$, $(B, R')$ với $R' > R$ tiếp xúc trong với nhau tại $I$. Gọi $d$ là tiếp tuyến chung của hai đường tròn đó tại $I$. Xét điểm $M$ thuộc nửa mặt phẳng chứa $A, B$ có bờ là $d$, $H$ là hình chiếu của $M$ trên $d$ sao cho $MA^2 = AB \cdot MH$. Tìm quỹ tích điểm $M$.
