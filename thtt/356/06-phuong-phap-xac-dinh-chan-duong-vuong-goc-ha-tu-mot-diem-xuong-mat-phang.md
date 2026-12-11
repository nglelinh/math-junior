---
layout: thtt_article
title: "Phương pháp xác định chân đường vuông góc hạ từ một điểm xuống một mặt phẳng"
slug: "06-phuong-phap-xac-dinh-chan-duong-vuong-goc-ha-tu-mot-diem-xuong-mat-phang"
section: "Chuẩn bị thi vào Đại học"
author: "Đỗ Thanh Sơn (GV ĐHKHTN – ĐHQG Hà Nội)"
issue: 356
month: "02"
year: 2007
magazine_pages: "7–8, tiếp tr. 31"
pages: "7–8, 31"
lang: vi
permalink: /thtt/356/06-phuong-phap-xac-dinh-chan-duong-vuong-goc-ha-tu-mot-diem-xuong-mat-phang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/356/photos/banner-dai-hoc.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị thi vào Đại học">
</figure>

*Có nhiều bài toán hình học không gian mà khi giải các bài toán đó ta cần tìm chân đường vuông góc hạ từ một điểm xuống một mặt phẳng. Chẳng hạn, khi tính khoảng cách từ một điểm đến một mặt phẳng, tính góc tạo bởi một đường thẳng với một mặt phẳng, xác định số đo góc phẳng của nhị diện, tìm thiết diện của một hình chóp bị cắt bởi một mặt phẳng đi qua một đường thẳng và vuông góc với một mặt phẳng nào đó... Bài viết này nhằm phân loại một số dạng toán thường gặp và đưa ra phương pháp giải chúng.*

**Bài toán.** *Cho mặt phẳng $(P)$ và điểm $M$ không thuộc mặt phẳng đó ($M$ hoặc $(P)$ thỏa mãn điều kiện cho trước). Xác định chân đường vuông góc $H$ hạ từ $M$ xuống $(P)$.*

Trước hết, cần hiểu rằng xác định $H$ không đơn thuần là thể hiện vị trí của $H$ trên hình vẽ mà ta phải chỉ ra được các tính chất của $H$. Điểm $H$ có nhiều tính chất thì càng có lợi cho ta khi giải toán. Dưới đây là một số trường hợp thường gặp và phương pháp xử lí trong mỗi trường hợp đó.

### 1. Trong mặt phẳng $(P)$ có một điểm $A$ và một đường $d$ không đi qua $A$ sao cho $MA \perp d$

Để xác định $H$ ta tiến hành các bước sau *(h. 1)*:

- Trong mặt phẳng $(P)$ kẻ đường thẳng $d'$ đi qua $A$ và $d' \perp d$.
- Trong mặt phẳng $(M, d')$, dựng $MH \perp d'$. $H$ là điểm cần tìm.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/356/figures/chan-vuong-goc-hinh-1.svg' | relative_url }}" alt="Hình 1 — Xác định chân đường vuông góc H khi MA vuông góc d">
  <figcaption>Hình 1</figcaption>
</figure>

**Thí dụ 1.** *Cho hình chóp tam giác đều $S.ABC$, xác định chân đường vuông góc hạ từ $A$ đến mặt phẳng $(SBC)$.*

**Lời giải.** Hình chóp $S.ABC$ có đáy là tam giác đều $ABC$ và chân đường cao hạ từ $S$ xuống mặt phẳng $(ABC)$ trùng với trực tâm tam giác $ABC$. Từ đó $SA \perp BC$. Trên $BC$ lấy điểm $I$ sao cho $SI \perp BC$ và trên $SI$ lấy điểm $H$ sao cho $AH \perp SI$. Khi đó $H$ là điểm phải tìm.

**Thí dụ 2.** *Cho hình chóp $S.ABCD$, đáy $ABCD$ là hình vuông. Cạnh $SA$ vuông góc với mặt phẳng $(ABCD)$. Xác định chân đường vuông góc hạ từ $C$ xuống mặt phẳng $(SBD)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/356/figures/chan-vuong-goc-hinh-2.svg' | relative_url }}" alt="Hình 2 — Hình chóp S.ABCD và chân đường vuông góc H hạ từ C xuống (SBD)">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải** *(h. 2).* Ta có $SA \perp BD$, $AC \perp BD$ nên $BD \perp \text{mp}(SAC)$, suy ra $BD \perp SC$. Gọi $O$ là giao điểm của $AC$ và $BD$, khi đó $SO \perp BD$. Chân đường vuông góc hạ từ $C$ xuống mặt phẳng $(SBD)$ nằm trên $SO$. Hạ $CH \perp SO$ thì $H$ là điểm cần tìm.

### 2. Trong mặt phẳng $(P)$ có hai điểm $A, B$ sao cho $MA = MB$

Để tìm $H$ ta tiến hành các bước sau *(h. 3)*:

- Trong mặt phẳng $(P)$ kẻ đường trung trực $d$ của đoạn thẳng $AB$ *(bản in gốc ghi nhầm $BC$)*.
- Trong mặt phẳng $(M; d)$ dựng $MH \perp d$. $H$ là điểm cần tìm.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/356/figures/chan-vuong-goc-hinh-3.svg' | relative_url }}" alt="Hình 3 — Xác định chân đường vuông góc H khi MA = MB">
  <figcaption>Hình 3</figcaption>
</figure>

**Thí dụ 3.** *Cho hình chóp $S.ABC$, đáy $ABC$ là tam giác cân tại $A$ và $\widehat{SAB} = \widehat{SAC}$. Xác định chân đường cao của hình chóp.*

**Lời giải.** Hai tam giác $SAB$ và $SAC$ bằng nhau (c.g.c), do đó $SB = SC$. Dựng đường cao $AM$ của tam giác $ABC$, khi đó $AM$ là đường trung trực của $BC$. Chân đường cao $H$ hạ từ $S$ của hình chóp nằm trên $AM$.

**Thí dụ 4.** *Cho hình hộp $ABCD.A'B'C'D'$ có các cạnh $AB = AD$ và $\widehat{A'AB} = \widehat{A'AD}$. Xác định chân đường vuông góc hạ từ đỉnh $A'$ xuống mặt phẳng $(ABCD)$.*

**Lời giải.** Từ giả thiết ta suy ra $A'B = A'D$. Vì $ABCD$ là một hình thoi, nên đường chéo $AC$ của hình thoi cũng là đường trung trực của đoạn $BD$. Chân đường vuông góc kẻ từ $A'$ xuống mặt phẳng $(ABCD)$ thuộc đường thẳng $AC$.

**Thí dụ 5.** *Cho hình chóp tứ giác đều $S.ABCD$. Một mặt phẳng $(\alpha)$ đi qua $AB$ cắt các cạnh $SC$ và $SD$ lần lượt tại các điểm $M$ và $N$. Xác định chân đường vuông góc hạ từ $S$ xuống mặt phẳng $(\alpha)$.*

**Lời giải.** Ta có $MN \parallel CD \parallel AB$. Tứ giác $ABMN$ là một hình thang cân. Vì vậy đường thẳng đi qua trung điểm hai đáy là đường trung trực của hai cạnh đáy đó. Vì $SA = SB$, nên theo trên chân đường vuông góc $H$ kẻ từ $S$ nằm trên đường thẳng đi qua trung điểm hai đáy hình thang $ABMN$.

**Thí dụ 6.** *Cho ba tia $Ox, Oy, Oz$ không cùng nằm trong một mặt phẳng thỏa mãn điều kiện $\widehat{xOy} = \widehat{xOz}$. Xác định chân đường vuông góc hạ từ một điểm $M$ thuộc $Ox$ xuống mặt phẳng $(yOz)$.*

**Lời giải.** Ta lấy trên các tia $Oy, Oz$ các điểm $A, B$ sao cho $OA = OB$. Các tam giác $OMA$ và $OMB$ bằng nhau, do đó $MA = MB$. Chân đường vuông góc $H$ hạ từ $M$ xuống mặt phẳng $(yOz)$ nằm trên đường thẳng đi qua $O$ và trung điểm của đoạn thẳng $AB$.

### 3. Tồn tại một đường thẳng $a$ vuông góc với mặt phẳng $(P)$

Để tìm $H$ ta cần tiến hành các bước sau đây:

- Xác định giao tuyến của mặt phẳng $(P)$ và mặt phẳng $(Q)$ đi qua $a$ và $M$.
- Kẻ qua $M$ đường thẳng song song với $a$ cắt giao tuyến tại $H$. Đó là điểm cần tìm.

**Thí dụ 7.** *Cho hình chóp tứ giác đều $S.ABCD$. Bên trong tam giác $SAB$ ta lấy điểm $M$. Xác định chân đường vuông góc kẻ từ $M$ xuống mặt phẳng $(ABCD)$.*

**Lời giải.** Gọi $O$ là giao điểm của $AC$ và $BD$, ta có $SO \perp \text{mp}(ABCD)$. Đường thẳng $SM$ cắt $AB$ tại $N$. Đường thẳng đi qua $M$ song song với $SO$ cắt $ON$ tại $H$. $H$ là điểm cần tìm.

**Thí dụ 8.** *Cho hình chóp $S.ABC$ có đáy là tam giác $ABC$ vuông tại $C$ và cạnh $SA$ vuông góc với $\text{mp}(ABC)$. Xác định chân đường vuông góc hạ từ điểm $M$ thuộc cạnh $AB$ xuống mặt phẳng $(SBC)$.*

**Lời giải.** Ta có $BC \perp \text{mp}(SAC)$. Vì vậy nếu chọn trên $SC$ điểm $K$ sao cho $AK \perp SC$, thì $AK \perp \text{mp}(SBC)$. Nối $B$ với $K$ và chọn trên đường $BK$ điểm $H$ sao cho $MH \parallel AK$. $H$ là điểm cần tìm.

### 4. Điểm $M$ thuộc mặt phẳng $(Q)$ vuông góc với mặt phẳng $(P)$

Để tìm $H$ ta cần:

- Xác định giao tuyến $d$ của mặt phẳng $(P)$ và mặt phẳng $(Q)$.
- Chọn trên $d$ điểm $H$ sao cho $MH \perp d$. $H$ là điểm cần tìm.

**Thí dụ 9.** *Cho hình chóp $S.ABCD$ có đáy là hình chữ nhật $ABCD$. Cạnh bên $SA \perp \text{mp}(ABCD)$.*

*1) Xác định chân đường vuông góc hạ từ điểm $M$ nằm trên đường $SA$ xuống mặt phẳng $(SBC)$.*

*2) Gọi $O$ là giao điểm của $AC$ và $BD$ và $(\alpha)$ là mặt phẳng đi qua $O$ song song với $BC$ (và $BD$, hoặc vuông góc với $(SAB)$). Xác định chân đường vuông góc hạ từ $S$ xuống mặt phẳng $(\alpha)$.*

**Lời giải.** 1) Từ giả thiết bài toán suy ra $\text{mp}(SAB) \perp \text{mp}(SBC)$. $M$ thuộc mặt phẳng $(SAB)$, nên chân đường vuông góc hạ từ $M$ xuống mặt phẳng $(SBC)$ nằm trên đường thẳng $SB$.

2) Vì $BC \perp \text{mp}(SAB)$ và $BC \parallel (\alpha)$ *(bản in gốc ghi $BD \parallel (\alpha)$)* nên $\text{mp}(\alpha) \perp (SAB)$. $S$ thuộc $\text{mp}(SAB)$, do đó chân đường vuông góc hạ từ $S$ xuống $\text{mp}(\alpha)$ nằm trên giao tuyến của $(\alpha)$ và $(SAB)$.

### Bài tập tự luyện

**Bài 1.** Cho một lăng trụ đứng $ABC.A'B'C'$ có đáy $ABC$ là tam giác cân tại $A$. Gọi $(\alpha)$ là mặt phẳng đi qua $A$ và trung điểm hai cạnh bên $BB', CC'$. Xác định chân đường vuông góc hạ từ một trong các điểm sau đây xuống mặt phẳng $(\alpha)$:

1) Từ các đỉnh $A', B, C'$ của hình lăng trụ;
2) Từ trung điểm $I$ của $BC$;
3) Từ trọng tâm $G$ của tam giác $A'B'C'$.

**Bài 2.** Cho hình vuông $ABCD$. Trên đường thẳng $d$ đi qua $A$ vuông góc với mặt phẳng hình vuông, ta lấy điểm $S$ (khác $A$). Xác định chân đường vuông góc hạ từ điểm $C$ và trung điểm của cạnh $BC$ xuống mặt phẳng $(SBD)$.

**Bài 3.** Cho hình chóp $S.ABCD$ có $SA = SC$, $SB = SD$ và đáy $ABCD$ là hình thoi.

1) Xác định chân đường vuông góc hạ từ giao điểm các đường chéo đáy xuống một mặt bên.
2) Xác định chân đường vuông góc hạ từ $A$ xuống mặt bên $(SBC)$.
