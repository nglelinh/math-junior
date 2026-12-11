---
layout: thtt_article
title: "Nhìn bài toán dưới con mắt phép nghịch đảo"
slug: "02-nhin-bai-toan-duoi-con-mat-phep-nghich-dao"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Hữu Dự"
issue: 195
month: "9"
year: 1993
magazine_pages: "3–5"
pages: "3–5"
lang: vi
permalink: /thtt/195/02-nhin-bai-toan-duoi-con-mat-phep-nghich-dao/
---

Ở trường PTTH ta chưa được học nhiều về phép nghịch đảo. Để tăng thêm kĩ năng làm bài, chúng ta tham khảo mấy ví dụ sau:

### 1. Định nghĩa phép nghịch đảo

Trong mặt phẳng cho một điểm $O$ cố định. Với mỗi điểm $M$ của mặt phẳng khác $O$, ta cho tương ứng một điểm $M'$, xác định như sau:

- $M'$ nằm trên đường thẳng $OM$,
- $\overline{OM} \cdot \overline{OM'} = k$ ($k$ là hằng số $\ne 0$ cho trước).

Phép biến hình của mặt phẳng biến mỗi điểm $M$ ($\ne O$) thành điểm $M'$ xác định như trên gọi là *phép nghịch đảo cực (tâm) $O$, phương tích $k$*. $M'$ gọi là *ảnh nghịch đảo* của điểm $M$ và ngược lại cũng dễ thấy rằng, $M$ là ảnh nghịch đảo của điểm $M'$ trong phép nghịch đảo. Nói một cách khác, phép nghịch đảo có phép biến hình đảo ngược trùng với chính nó.

### 2. Tính chất

- Phép nghịch đảo biến đường tròn đi qua tâm (khoét bỏ tâm) thành đường thẳng không đi qua tâm, vuông góc với đường kính đi qua tâm của đường tròn và cách tâm một khoảng là $k/d$ ($d$ là đường kính của đường tròn).
- Phép nghịch đảo biến đường thẳng không đi qua tâm thành đường tròn đi qua tâm (loại bỏ điểm tâm), có đường kính nằm trên đường vuông góc với đường thẳng và qua tâm, đường kính là $k/p$ ($p$ là khoảng cách từ tâm đến đường thẳng).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/195/figures/fig-01-nghich-dao-dinh-nghia.svg' | relative_url }}" alt="Hình 1 — Tính chất phép nghịch đảo biến đường tròn qua tâm thành đường thẳng">
  <figcaption>Hình 1</figcaption>
</figure>

*Chứng minh:* Nhìn trên hình vẽ ta thấy rằng $\triangle OHM' \sim \triangle OMI \Rightarrow \overline{OI} \cdot \overline{OH} = \overline{OM} \cdot \overline{OM'} = k$ (nếu $k$ là tỉ số, $O$ là tâm) thì $M'$ là ảnh của $M$ và ngược lại, $M$ là ảnh của $M'$.

Do đó mọi điểm $M$ trên đường tròn khác $O$ đều có ảnh trên đường thẳng và ngược lại mọi điểm trên đường thẳng đều có ảnh trên đường tròn khác $O$. $M$ nằm trên đường tròn đường kính $\overline{OI} = \dfrac{\overline{OM} \cdot \overline{OM'}}{\overline{OH}} = \dfrac{k}{p}$. $M'$ nằm trên đường thẳng $M'H \perp OI$: $\overline{OH} = \dfrac{\overline{OM} \cdot \overline{OM'}}{\overline{OI}} = \dfrac{k}{d}$.

Tính chất được chứng minh.

### 3. Một số ví dụ

**Ví dụ 1:** Cho 3 điểm $A, B, C$ trên một đường thẳng theo thứ tự ấy. Xét đường tròn tâm $O$ biến thiên đi qua $A, B$ và dựng hai tiếp tuyến $CM, CM'$. Tìm quỹ tích điểm giữa $H$ của $MM'$. *(Bài trong SGK lớp 10 cũ)*

*Sơ lược lời giải:*

Các ví dụ trình bày ở đây, phần đảo không chứng minh mà để bạn đọc tự nghiên cứu.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/195/figures/fig-02-nghich-dao-vd1.svg' | relative_url }}" alt="Hình 2 — Minh họa Ví dụ 1">
  <figcaption>Hình 2</figcaption>
</figure>

Nhìn hình vẽ (h. 2) ta thấy $\triangle OMC$ vuông ở $M$ và $MH \perp OC$ nên $CM^2 = \overline{CH} \cdot \overline{CO}$ ($CM^2$ không đổi vì $CM^2 = CA \cdot CB$ không đổi).

Vậy nên $H$ là ảnh của $O$ qua phép nghịch đảo tâm $C$ tỉ số $k = CM^2$.

Tâm $O$ của đường tròn qua $A, B$ nên ở trên đường thẳng trung trực đoạn $AB$. Như vậy thì $H$ sẽ ở trên đường tròn qua $C$, đường kính $CI = \dfrac{CA \cdot CB}{CN}$ ($N$ là điểm giữa $AB$ cố định).

Sau khi chứng minh đảo xong ta kết luận quỹ tích $H$ là đường tròn đường kính $CI$ — ta loại bỏ điểm $C$.

---

**Ví dụ 2:** Cho đường tròn bán kính $R$. Từ một điểm $C$ ngoài đường tròn ta vẽ hai tiếp tuyến $CM, CM'$ và một cát tuyến quay quanh $C$ cắt đường tròn ở $A$ và $B$. Gọi giao của $MM'$ với $AB$ là $K$. Tìm quỹ tích $I$ trên $AB$ sao cho $\overline{CI} \cdot \overline{CK} = -CM^2$. *(Đề thi học sinh giỏi Nghệ An, 1973)*

*Sơ lược lời giải:*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/195/figures/fig-03-nghich-dao-vd2.svg' | relative_url }}" alt="Hình 3 — Minh họa Ví dụ 2">
  <figcaption>Hình 3</figcaption>
</figure>

Trên hình vẽ (h. 3), nếu gọi trung điểm của $AB$ là $I'$, trung điểm của $MM'$ là $N$ thì $MM' \perp OC$ tại $N$. Tứ giác $ONKI'$ nội tiếp được nên: $\overline{CK} \cdot \overline{CI'} = \overline{CN} \cdot \overline{CO}$. Xét $\triangle OMC$ ta cũng có $CM^2 = \overline{CN} \cdot \overline{CO}$ nên suy ra $\overline{CK} \cdot \overline{CI'} = CM^2$ không đổi. Do $C$ cố định, $K$ chạy trên $MM'$ nên ta coi như $K$ là tạo ảnh, $I'$ là ảnh của phép nghịch đảo tâm $C$, tỉ số $k = CM^2$, lúc đó $I'$ chạy trên đường tròn qua $C$, đường kính $= \dfrac{CM^2}{CN}$ (bỏ điểm $C$).

Sau khi chứng minh đảo và hạn chế quỹ tích, ta thấy quỹ tích $I'$ là cung $MOM'$. Do cần tìm quỹ tích $I$ thỏa mãn $\overline{CK} \cdot \overline{CI} = -CM^2$ nên ta lấy đối xứng của $I'$ qua $C$ sẽ có $I$. Quỹ tích $I$ là cung tròn $M_1 O' M_2$.

Qua hai ví dụ trên ta thấy phép nghịch đảo biến đường thẳng thành đường tròn. Hai ví dụ cuối là phép nghịch đảo biến đường tròn thành đường thẳng.

---

**Ví dụ 3:** Trong đường tròn cho trước, lấy một điểm $A$ cố định không trùng với tâm. Qua $A$ dựng một dây cung tùy ý. Tìm quỹ tích giao điểm $M$ của các tiếp tuyến với đường tròn, dựng tại hai đầu của dây cung. *(Đề bài 110 Tuyển tập toán sơ cấp của Phan Đức Chính)*

*Bài giải sơ lược:* Gọi hai đầu mút của dây cung qua $A$ là $K, L$, $KL \perp OM$ tại $C$ (h. 4). Xét $\triangle OKM$ ta có $\overline{OC} \cdot \overline{OM} = \overline{OK}^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/195/figures/fig-04-nghich-dao-vd3.svg' | relative_url }}" alt="Hình 4 — Minh họa Ví dụ 3">
  <figcaption>Hình 4</figcaption>
</figure>

Do $OK$ không đổi, $A, O$ cố định, $C$ nhìn $OA$ dưới $1$ góc vuông nên $C$ chạy trên đường tròn đường kính $OA$. $C$ là tạo ảnh, $M$ là ảnh của phép nghịch đảo tâm $O$, tỉ số $k = OK^2$. Ta kết luận được $M$ ở trên đường thẳng $\perp OA$ ở $B$ cách $O$ một khoảng $= \dfrac{OK^2}{OA}$. Sau khi chứng minh phần đảo xong ta kết luận quỹ tích là đường thẳng $\perp OA$ ở $B$ cách $O$ một khoảng $= \dfrac{OK^2}{OA}$.

---

**Ví dụ 4:** Cho đường tròn tâm $O$, bán kính $R$ và một điểm $P$ ngoài đường tròn. Vẽ một cát tuyến từ $P$ cắt đường tròn ở $A$ và $B$. Vẽ hai tiếp tuyến từ $A$ và $B$ cắt nhau ở $C$. Tìm quỹ tích tâm đường tròn ngoại tiếp $\triangle ABC$. *(Đề thi HS giỏi Nghệ Tĩnh, 1983)*

*Sơ lược lời giải:* Gọi tâm đường tròn ngoại tiếp $\triangle ABC$ là $H$, giao của $AB$ và $OC$ là $I$. Xét $\triangle OAC$ có $\widehat{A}$ vuông và $AI \perp OC$ nên có:

$$\overline{OI} \cdot \overline{OC} = \overline{OA}^2 = R^2 \quad (\text{không đổi}).$$

Đường tròn qua $A, B, C$ cũng qua $O$ nên $H$ là điểm giữa $OC$, suy ra:

$$\overline{OI} \cdot \overline{OH} = \frac{R^2}{2}.$$

Qua đây ta thấy $O$ là tâm phép nghịch đảo, tỉ số $k = R^2/2$, $H$ là ảnh của $I$.

$I$ nhìn $OP$ dưới một góc vuông nên $I$ nằm trên đường tròn đường kính $OP$.

Ta kết luận được $H$ ở trên đường thẳng $\perp OP$ cách $O$ một khoảng là $\dfrac{R^2}{2OP}$. Sau khi chứng minh phần đảo và giới hạn quỹ tích ta kết luận:

Quỹ tích $H$ là hai nửa đường thẳng $Rx$ và $R'x'$ vuông góc với $OP$ cách $O$ một khoảng là $\dfrac{R^2}{2PO}$ (không tính $R$ và $R'$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/195/figures/fig-05-nghich-dao-vd4.svg' | relative_url }}" alt="Hình 5 — Minh họa Ví dụ 4">
  <figcaption>Hình 5</figcaption>
</figure>

Qua bốn ví dụ trên, ta thấy các bài có những nét tương tự nhau. Nếu không rèn luyện kĩ năng nhận biết quỹ tích bằng phép nghịch đảo, các bạn sẽ gặp nhiều khó khăn trong khi giải, nhất là giải theo phương pháp khác.
