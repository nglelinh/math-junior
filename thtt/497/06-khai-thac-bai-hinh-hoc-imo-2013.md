---
layout: thtt_article
title: "Khai thác bài hình học IMO 2013"
slug: 06-khai-thac-bai-hinh-hoc-imo-2013
section: "Bạn đọc tìm tòi"
author: "Nguyễn Văn Thanh (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long) – Trương Thị Thúy Vân (GV trường ĐHSPKT Vĩnh Long)"
issue: 497
month: "11"
year: 2018
magazine_pages: "16–19"
pages: [20, 21, 22, 23]
lang: vi
permalink: /thtt/497/06-khai-thac-bai-hinh-hoc-imo-2013/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Mục Bạn đọc tìm tòi">
</figure>

Kỳ thi IMO 2013 diễn ra tại thành phố Santa Marta, Colombia từ ngày 18 tháng 07 năm 2013 đến ngày 28 tháng 07 năm 2013, có bài hình học ngày thi thứ hai khá thú vị. Đặc biệt, trên Tạp chí Toán học và Tuổi trẻ số 492, Thầy *Trần Xuân Đáng*, giáo viên trường THPT chuyên Lê Hồng Phong, Nam Định có đưa ra 5 cách giải khá hay cho bài toán này. Tiếp tục khai thác bài toán này, chúng tôi xin gửi đến bạn đọc một hướng tiếp cận mới. Đó là xét bài toán trong một trường hợp đặc biệt, để từ đó chúng ta đi khai thác, tiếp cận tìm lời giải cho nhiều bài toán khác. Chúng ta bắt đầu từ bài toán IMO 2013.

**Bài toán 1.** *Cho tam giác $ABC$ nhọn có trực tâm $H$, và $W$ là điểm trên cạnh $BC$, $W$ nằm giữa $B$ và $C$. Các điểm $M$ và $N$ theo thứ tự là chân các đường cao hạ từ các đỉnh $B$ và $C$. Gọi $w_1$ là đường tròn ngoại tiếp tam giác $BWN$, và $X$ là một điểm trên đường tròn $w_1$ sao cho $WX$ là đường kính của đường tròn $w_1$. Tương tự, $w_2$ là đường tròn ngoại tiếp tam giác $CWM$, và $Y$ là một điểm nằm trên đường tròn $w_2$ sao cho $WY$ là đường kính của đường tròn $w_2$. Chứng minh rằng $X, Y$ và $H$ thẳng hàng.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-07-imo2013-bai1.svg' | relative_url }}" alt="Hình vẽ Bài toán 1 IMO 2013 với hai đường tròn w1, w2 và ba điểm X, H, Y thẳng hàng">
<figcaption>Hình vẽ Bài toán 1.</figcaption>
</figure>

**Lời giải.** Gọi $O_1, O_2$ lần lượt là tâm của hai đường tròn $w_1$ và $w_2$; $Z$ là giao điểm thứ hai của hai đường tròn $w_1$ và $w_2$. Ta có tứ giác $BNMC$ nội tiếp nên $\overline{AB}\cdot\overline{AN} = \overline{AC}\cdot\overline{AM}$, suy ra ba điểm $A, Z, W$ thẳng hàng và $AW \perp O_1O_2$, hay $AW \perp XY$. Mặt khác, theo định lý Miquel, $Z$ nằm trên đường tròn đường kính $AH$ nên $HZ \perp AW$. Dễ thấy, ba điểm $Z, X, Y$ thẳng hàng nên ba điểm $X, H, Y$ thẳng hàng. Bây giờ, đặc biệt hóa $W$ là trung điểm của $BC$, chúng ta sẽ thu được những kết quả rất đẹp và bất ngờ.

**Nhận xét 1.** Giả sử $MN$ cắt $BC$ tại $S$. Khi đó ba đường thẳng $MN, HZ, BC$ đồng quy, hay năm điểm $X, H, Z, Y, S$ thẳng hàng. Ta có bài toán sau:

**Bài toán 2.** *Cho tam giác $ABC$ nhọn có trực tâm $H$; $W$ là trung điểm cạnh $BC$; các điểm $M, N$ theo thứ tự là chân các đường cao hạ từ các đỉnh $B$ và $C$. Gọi $Z$ là giao điểm thứ hai của đường tròn đường kính $AH$ với $AW$. Giả sử $MN$ cắt $BC$ tại $S$. Chứng minh rằng ba đường thẳng $MN, HZ, BC$ đồng quy.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-08-imo2013-bai2.svg' | relative_url }}" alt="Hình vẽ Bài toán 2 với W là trung điểm BC và đường tròn Euler (J)">
<figcaption>Hình vẽ Bài toán 2.</figcaption>
</figure>

**Lời giải.** Gọi $D$ là hình chiếu vuông góc của $A$ trên $BC$. Ta có $M, N, D, W \in (J)$ với $(J)$ là đường tròn Euler của tam giác $ABC$. Suy ra

$$\mathscr{P}_{S/(J)} = \overline{SM}\cdot\overline{SN} = \overline{SD}\cdot\overline{SW} \Rightarrow \mathscr{P}_{S/(HW)} = \mathscr{P}_{S/(AH)}$$

mà trục đẳng phương của hai đường tròn $(AH)$ và $(HW)$ là $HZ$ nên ta có điều phải chứng minh.

**Nhận xét 2.** Gọi $P, Q$ là giao điểm của hai đường tròn đường kính $AW$ và đường tròn đường kính $BC$. Khi đó ba điểm $H, P, Q$ thẳng hàng, hay bảy điểm $X, H, Z, Y, S, Q, P$ thẳng hàng. Ta có bài toán sau:

**Bài toán 3** *(Đề thi HSG tỉnh Bà Rịa - Vũng Tàu 2011)*. *Cho $H$ là trực tâm tam giác $ABC$ không cân, $\widehat{BAC}$ là góc nhọn. Hình chiếu vuông góc của $H$ trên $AB, AC$ theo thứ tự là $N, M$. Gọi $W$ là trung điểm của $BC$; $P, Q$ là giao điểm của hai đường tròn đường kính $AW$ và $BC$. Chứng minh rằng ba điểm $H, P, Q$ thẳng hàng và các đường thẳng $BC, MN, PQ$ đồng quy.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-09-imo2013-bai3.svg' | relative_url }}" alt="Hình vẽ Bài toán 3 với hai đường tròn đường kính AW và BC cắt nhau tại P, Q">
<figcaption>Hình vẽ Bài toán 3.</figcaption>
</figure>

**Lời giải.** Gọi $S$ là giao điểm của $MN$ và $BC$, $D$ là hình chiếu vuông góc của $A$ trên $BC$. Ta có

$$\mathscr{P}_{H/(BC)} = \overline{HM}\cdot\overline{HB} = \overline{HD}\cdot\overline{HA} = \mathscr{P}_{H/(AW)}.$$

Suy ra $H$ nằm trên trục đẳng phương của hai đường tròn đường kính $BC$ và $AW$, hay $H, P, Q$ thẳng hàng. Lại có

$$\mathscr{P}_{S/(BC)} = \overline{SB}\cdot\overline{SC} = \overline{SM}\cdot\overline{SN} = \overline{SD}\cdot\overline{SW} = \mathscr{P}_{S/(AW)}$$

suy ra $S$ nằm trên trục đẳng phương của hai đường tròn đường kính $BC$ và $AW$. Suy ra $S, P, Q, H$ thẳng hàng, hay các đường thẳng $BC, MN, PQ$ đồng quy.

**Nhận xét 3.** Từ các bài toán khai thác trên, dễ thấy $SH \perp AW$. Ta có bài toán sau:

**Bài toán 4** *(MOSP 1995)*. *Cho tam giác $ABC$. Gọi $D, M, N$ lần lượt là chân các đường cao hạ từ các đỉnh $A, B, C$; $H$ là trực tâm tam giác $ABC$; $W$ là trung điểm của $BC$; $S$ là giao điểm của hai đường thẳng $MN$ và $BC$. Chứng minh rằng $SH \perp AW$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-10-imo2013-bai4.svg' | relative_url }}" alt="Hình vẽ Bài toán 4 MOSP 1995 chứng minh SH vuông góc AW">
<figcaption>Hình vẽ Bài toán 4.</figcaption>
</figure>

**Lời giải.** Theo bài 1, ta có $HZ \perp AW$. Theo bài 2, ta có ba điểm $H, S, Z$ thẳng hàng nên $SH \perp AW$.

**Nhận xét 4.** Theo bài toán 4, rõ ràng $H$ là trực tâm của tam giác $ASW$. Ta có bài toán khai thác sau:

**Bài toán 5** *(USA TST 2012)*. *Cho tam giác $ABC$ có chân các đường cao kẻ từ $A, B, C$ đến các cạnh đối diện lần lượt là $A_1, B_1, C_1$. Gọi $A_2$ là giao điểm của đường thẳng $BC$ và $B_1C_1$. Các điểm $B_2, C_2$ được xác định tương tự. Giả sử $D, K, F$ lần lượt là trung điểm của các cạnh $BC, CA, AB$. Chứng minh rằng các đường thẳng vuông góc kẻ từ $D$ đến $AA_2$, từ $K$ đến $BB_2$, từ $F$ đến $CC_2$ đồng quy.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-11-imo2013-bai5.svg' | relative_url }}" alt="Hình vẽ Bài toán 5 USA TST 2012">
<figcaption>Hình vẽ Bài toán 5.</figcaption>
</figure>

**Lời giải.** Từ nhận xét trên, ta thấy các đường thẳng vuông góc kẻ từ $D$ đến $AA_2$, từ $K$ đến $BB_2$, từ $F$ đến $CC_2$ đều đi qua điểm $H$ nên ta có điều phải chứng minh.

**Nhận xét 5.** Từ bài toán 5, kéo dài tia $HD$ cắt đường tròn $(O)$ ngoại tiếp tam giác $ABC$ tại điểm $A'$ (như hình vẽ), ta thấy xuất hiện một số tính chất thú vị như sau:
a) $AA'$ là đường kính của đường tròn $(O)$.
b) Điểm $M$ nằm trên đường tròn đường kính $AH$.
c) Ba điểm $A_2, M, A$ thẳng hàng ($M$ là điểm Miquel của tứ giác toàn phần $BCB_1C_1AA_2$).

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-12-imo2013-nx5.svg' | relative_url }}" alt="Hình vẽ Nhận xét 5 với đường kính AA' và điểm Miquel M">
<figcaption>Hình vẽ Nhận xét 5.</figcaption>
</figure>

Đây là các kết quả cơ bản, bạn đọc tự chứng minh. Khai thác các tính chất trên, chúng ta đến với một số bài toán sau:

**Bài toán 6** *(Viet Nam TST 2006)*. *Cho tam giác $ABC$ có trực tâm $H$. Đường phân giác ngoài của $\widehat{BHC}$ cắt các cạnh $AB, AC$ lần lượt tại $D$ và $E$. Đường phân giác trong của $\widehat{BAC}$ cắt đường tròn ngoại tiếp tam giác $ADE$ tại $K$. Chứng minh rằng đường thẳng $HK$ đi qua trung điểm của đoạn $BC$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-13-imo2013-bai6.svg' | relative_url }}" alt="Hình vẽ Bài toán 6 Viet Nam TST 2006">
<figcaption>Hình vẽ Bài toán 6.</figcaption>
</figure>

**Lời giải.** Gọi $(O), (w)$ lần lượt là đường tròn ngoại tiếp tam giác $ABC$ và tam giác $ADE$; $N$ là giao điểm thứ hai của hai đường tròn $(O)$ và $(w)$; $B_1, C_1$ lần lượt là giao điểm của $BH, CH$ với $AC, AB$; $M$ là trung điểm $BC$. Ta có $DE$ là phân giác ngoài của $\widehat{BHC}$ nên $\widehat{C_1HD} = \widehat{EHC} = \widehat{B_1HE}$. Suy ra, $\triangle C_1HD \backsim \triangle B_1HE$ (g.g), từ đó $\widehat{ADE} = \widehat{AED}$, hay $\triangle ADE$ cân tại $A$. Lại có $\triangle BND \backsim \triangle CNE$ (g.g) nên $\dfrac{ND}{NE} = \dfrac{DB}{EC}$. Mà $\triangle HDB \backsim \triangle HEC$ (g.g) nên $\dfrac{ND}{NE} = \dfrac{DB}{EC} = \dfrac{HD}{HE}$.

Suy ra $NH$ là phân giác của $\widehat{DNE}$, hay $NH$ đi qua $K$ là điểm chính giữa của cung nhỏ $DE$. Mặt khác, tam giác $ADE$ cân tại $A$ nên $AK$ là đường kính của đường tròn $(w)$, hay $HN \perp NA$ và $N, H, K$ thẳng hàng $(1)$.

Gọi $A'$ là điểm đối xứng với $A$ qua $O$. Khi đó $A'N \perp NA$, hay $N, H, K, A'$ thẳng hàng. Theo nhận xét 5, các điểm $A', M, H, N$ thẳng hàng $(2)$. Từ $(1)$ và $(2)$ suy ra $KH$ đi qua trung điểm $M$ của đoạn $BC$.

**Bài toán 7** *(Chọn Đội tuyển Quảng Ninh 2016)*. *Cho tam giác $ABC$ nhọn không cân. Gọi $AA_1, BB_1$ là các đường cao của tam giác $ABC$. Đường tròn ngoại tiếp tam giác $ABC$ cắt đường tròn ngoại tiếp tam giác $CA_1B_1$ tại $N$ (khác $C$). Gọi $M$ là trung điểm của $AB$, $CM$ cắt đường tròn ngoại tiếp tam giác $CA_1B_1$ tại điểm thứ hai là $P$, cắt đường tròn ngoại tiếp tam giác $ABC$ tại điểm thứ hai là $Q$. Chứng minh rằng $MP = MQ$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-14-imo2013-bai7.svg' | relative_url }}" alt="Hình vẽ Bài toán 7 Chọn Đội tuyển Quảng Ninh 2016">
<figcaption>Hình vẽ Bài toán 7.</figcaption>
</figure>

**Lời giải.** Gọi $N$ là giao điểm thứ hai của đường tròn đường kính $CH$ và $(O)$. Kẻ đường kính $CC'$ của $(O)$. Theo nhận xét 5, ta có bốn điểm $C', H, N, M$ thẳng hàng. Mặt khác

$$|\overline{MP}\cdot\overline{MC}| = |\overline{MH}\cdot\overline{MN}| = |\overline{MC'}\cdot\overline{MN}| = MQ \cdot MC = |\mathscr{P}_{M/(O)}|.$$

Suy ra $MP \cdot MC = MQ \cdot MC$, hay $MP = MQ$.

**Bài toán 8** *(Viet Nam TST 2015)*. *Cho đường tròn $(O)$ có dây $BC$ cố định và không phải đường kính. Xét điểm $A$ di chuyển trên cung lớn $BC$ sao cho tam giác $ABC$ nhọn và $AB < AC$. Gọi $I, H$ lần lượt là trung điểm của cạnh $BC$, trực tâm tam giác $ABC$. Tia $IH$ cắt đường tròn $(O)$ tại $K$, đường thẳng $AH$ cắt đường thẳng $BC$ tại $D$ và đường thẳng $KD$ cắt lại đường tròn $(O)$ tại $M$. Từ điểm $M$, kẻ đường thẳng vuông góc với đường thẳng $BC$ cắt $AI$ tại điểm $N$. Chứng minh rằng điểm $N$ luôn thuộc đường tròn cố định khi $A$ thay đổi.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-15-imo2013-bai8.svg' | relative_url }}" alt="Hình vẽ Bài toán 8 Viet Nam TST 2015">
<figcaption>Hình vẽ Bài toán 8.</figcaption>
</figure>

**Lời giải.** Gọi $AD, BE, CF$ là ba đường cao trong tam giác $ABC$; $T$ là giao điểm của hai đường thẳng $EF$ và $BC$. Theo nhận xét 5, ta có ba điểm $T, K, A$ thẳng hàng và tam giác $ATI$ có hai đường cao $IK, AD$ đồng quy tại trực tâm $H$. Suy ra tứ giác $KAID$ nội tiếp nên $\widehat{AID} = \widehat{TKD}$. Mặt khác, $(TD, BC) = -1$ nên theo hệ thức Maclaurin ta có $\overline{DI}\cdot\overline{DT} = \overline{DB}\cdot\overline{DC} = \overline{DK}\cdot\overline{DM}$. Suy ra, tứ giác $TKIM$ nội tiếp nên $\widehat{NID} = \widehat{TKD} = \widehat{DIM}$. Suy ra $M$ đối xứng với $N$ qua $BC$. Mặt khác, ta có đường tròn ngoại tiếp tam giác $HBC$ là ảnh của đường tròn $(O)$ qua phép đối xứng trục, với trục đối xứng là $BC$ nên cố định. Vậy, điểm $N$ luôn nằm trên một đường tròn cố định.

Rõ ràng trong bài hình học IMO 2013, khi đặc biệt hóa $W$ là trung điểm của cạnh $BC$ thì chúng ta thu được khá nhiều các bài toán liên quan đến mô hình này. Cuối cùng, xin mời bạn đọc đến với một số bài tập rèn luyện.

## Bài tập rèn luyện

**Bài 1.** Cho đường tròn $(O)$ có dây $BC$ cố định và không phải đường kính. Xét điểm $A$ di chuyển trên cung lớn $BC$ sao cho tam giác $ABC$ nhọn và $AB < AC$. Gọi $I, H$ lần lượt là trung điểm của cạnh $BC$, trực tâm tam giác $ABC$. Tia $IH$ cắt đường tròn $(O)$ tại $K$, đường thẳng $AH$ cắt đường thẳng $BC$ tại $D$ và đường thẳng $KD$ cắt lại đường tròn $(O)$ tại $M$. Gọi $J$ là giao điểm của hai tiếp tuyến của đường tròn $(O)$ tại hai điểm $B$ và $C$. Chứng minh rằng ba điểm $A, M, J$ thẳng hàng.

**Bài 2** *(IMO Shortlist 2005)*. Cho $\triangle ABC$ nhọn không cân có $H$ là trực tâm; $M$ là trung điểm $BC$. Gọi $D, E$ nằm trên $AB, AC$ sao cho $AE = AD$ và $D, H, E$ thẳng hàng. Chứng minh rằng $HM$ vuông góc với dây cung chung của $(O), (ADE)$.

**Bài 3.** Cho tam giác $ABC$ nhọn ($AB \neq AC$) có trực tâm $H$. Đường thẳng qua $H$ và vuông góc với đường phân giác trong của $\widehat{BAC}$ cắt các cạnh $AB$ và $AC$ tương ứng tại $D$ và $E$. Chứng minh rằng đường thẳng nối tâm các đường tròn ngoại tiếp hai tam giác $ABC$ và $ADE$ đi qua trung điểm của đoạn thẳng $AH$.

**Bài 4** *(HSG tỉnh Nghệ An 2013)*. Cho tam giác nhọn $ABC$ có trực tâm $H$. Phân giác ngoài của góc $\widehat{BHC}$ cắt các cạnh $AB, AC$ lần lượt tại $D, E$. Gọi $K$ là giao điểm của phân giác góc $A$ của tam giác $ABC$ và đường tròn ngoại tiếp tam giác $ADE$ ($K$ khác $A$). Chứng minh rằng hai tam giác $BHK$ và $CHK$ có diện tích bằng nhau.
