---
layout: thtt_article
title: "Các bài toán liên quan đến hai điểm liên hợp đẳng giác đặc biệt trong tam giác"
slug: "08-cac-bai-toan-lien-quan-den-hai-diem-lien-hop-dang-giac-dac-biet-trong-tam-giac"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Văn Thanh (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: 557
month: 11
year: 2023
magazine_pages: "33–38"
lang: vi
permalink: /thtt/557/08-cac-bai-toan-lien-quan-den-hai-diem-lien-hop-dang-giac-dac-biet-trong-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/557/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Trong chương trình toán phổ thông, chúng ta đã biết đến bài toán quen thuộc sau: *"Cho tam giác $ABC$ có trực tâm $H$ và tâm đường tròn ngoại tiếp là $O$. Khi đó hai điểm $O$ và $H$ là hai điểm liên hợp đẳng giác và đường thẳng $OH$ là đường thẳng Euler của tam giác $ABC$"*. Bài toán này là một tính chất đẹp và là nguồn cảm hứng được khai thác rất nhiều trong các đề toán hình học phẳng thi học sinh giỏi các cấp. Trong bài viết nhỏ này, tác giả xin tổng hợp và gửi đến bạn đọc một hướng khai thác như thế. Trước tiên chúng ta đến với bài toán sau.

---

**Bài 1 (Peru TST 2006).** *Gọi $AA_1$ và $BB_1$ là hai đường cao của tam giác $ABC$ nhọn không cân. Hai điểm $A_0, B_0$ lần lượt là trung điểm của $CB$ và $CA$. Gọi $C'$ là giao điểm của $A_1B_1$ và $A_0B_0$. Chứng minh rằng $CC'$ vuông góc với đường thẳng Euler của tam giác $ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/557/figures/08-bai1.svg' | relative_url }}" alt="Hình vẽ Bài 1 (Peru TST 2006)">
</figure>

**Lời giải.** Gọi $H, O$ lần lượt là trực tâm và tâm đường tròn ngoại tiếp tam giác $ABC$; $U, V$ lần lượt là tâm đường tròn đường kính $CH$ và đường tròn đường kính $CO$. Ta có $4$ điểm $A_1, B_1, A_0, B_0$ nằm trên đường tròn Euler của tam giác $ABC$ nên $\overline{C'A_1}\cdot\overline{C'B_1} = \overline{C'A_0}\cdot\overline{C'B_0}$. Từ đó $\mathscr{P}_{C'/(U)} = \mathscr{P}_{C'/(V)}$, suy ra $CC'$ là trục đẳng phương của đường tròn đường kính $CH$ và đường tròn đường kính $CO$. Dẫn đến $CC' \perp UV$, mà $UV$ là đường trung bình của tam giác $COH$ nên $CC' \perp OH$.

Tiếp tục khai thác bài toán 1, chúng ta đến với bài toán sau.

---

**Bài 2.** *Cho tam giác $ABC$ có $I, J_A$ lần lượt là tâm đường tròn nội tiếp, bàng tiếp góc $\widehat{BAC}$. Hai điểm $M, N$ lần lượt là điểm chính giữa hai cung $\widehat{ABC}$ và $\widehat{ACB}$ của đường tròn $(O)$ ngoại tiếp tam giác $ABC$. $K$ là giao điểm của hai đường thẳng $MN$ và $BC$. Chứng minh rằng $J_AK$ vuông góc với $OI$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/557/figures/08-bai2.svg' | relative_url }}" alt="Hình vẽ Bài 2 — Tâm nội tiếp I và bàng tiếp JA">
</figure>

**Lời giải.** Gọi $J_B, J_C$ lần lượt là tâm đường tròn bàng tiếp góc $\widehat{ABC}$ và $\widehat{ACB}$ của tam giác $ABC$; $T$ là tâm đường tròn ngoại tiếp tam giác $J_AJ_BJ_C$. Suy ra $I$ là trực tâm và $O$ là tâm đường tròn Euler của tam giác $J_AJ_BJ_C$, hay ba điểm $T, I, O$ thẳng hàng (đường thẳng Euler của tam giác $J_AJ_BJ_C$). Rõ ràng $M, N$ lần lượt là trung điểm của $J_AJ_C$ và $J_AJ_B$ nên theo bài 1, ta có $J_AK \perp OI$.

*Nhận xét.* Ta thấy bài toán 2 là thủ thuật đổi mô hình của bài toán 1. Tiếp tục khai thác mô hình bài toán 1, chúng ta đến với bài toán sau.

---

**Bài 3.** *Cho tam giác $ABC$ có trực tâm $H$ và tâm đường tròn ngoại tiếp là $O$. Gọi $A'$ là điểm đối xứng của $A$ qua $BC$. Đường thẳng $A'B$ cắt lại đường tròn $(O)$ tại $P$, đường thẳng $A'C$ cắt lại đường tròn $(O)$ tại $Q$. Gọi $T$ là giao điểm của hai đường thẳng $BC$ và $PQ$. Chứng minh rằng $AT$ vuông góc với $OH$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/557/figures/08-bai3.svg' | relative_url }}" alt="Hình vẽ Bài 3 — Đối xứng A' qua BC">
</figure>

**Lời giải.** Gọi $(O')$ là ảnh của đường tròn $(O)$ qua phép đối xứng trục với trục đối xứng $BC$. Rõ ràng điểm $A'$ nằm trên đường tròn $(O')$. Đường thẳng $AB$ cắt lại đường tròn $(O')$ tại $P'$, đường thẳng $AC$ cắt lại đường tròn $(O')$ tại $Q'$. Từ đó dẫn đến hai đường thẳng $PQ$ và $P'Q'$ là ảnh của nhau qua phép đối xứng trục với trục đối xứng $BC$. Suy ra điểm $T$ nằm trên $Q'P'$.

Gọi $E, F$ lần lượt là chân đường cao hạ từ $B, C$ tương ứng của tam giác $ABC$; $M, N$ lần lượt là trung điểm của các cạnh $AB, AC$; $K$ là giao điểm của hai đường thẳng $MN$ và $EF$. Ta có $\widehat{BAC} = \widehat{BA'C} = \widehat{AP'C} = \widehat{AQ'B} = \widehat{AP'C}$. Suy ra tam giác $ACP'$ cân tại $C$ và tam giác $ABQ'$ cân tại $B$. Suy ra $F$ là trung điểm $AP'$ và $E$ là trung điểm của $AQ'$. Dẫn đến tồn tại một phép vị tự tâm $A$ tỉ số $k = 2$ biến hai đường thẳng $MN, EF$ lần lượt thành hai đường thẳng $BC, P'Q'$ tương ứng. Vì thế $3$ điểm $A, K, T$ thẳng hàng. Mà theo bài 1, $AK$ vuông góc với $OH$ nên $AT$ vuông góc với $OH$.

*Nhận xét.* Bài toán 3 là hướng phát triển trực tiếp bài toán 1 thông qua các phép biến hình. Tiếp tục khai thác mô hình trên chúng ta đến với bài toán sau.

---

**Bài 4.** *Cho tam giác $ABC$ có đường cao $AD$ (điểm $D$ nằm trên $BC$) và $O$ là tâm đường tròn ngoại tiếp tam giác. Từ $A$ kẻ đường thẳng vuông góc với đường thẳng Euler của tam giác $ABC$ cắt $BC$ tại $S$. Tiếp tuyến của đường tròn $(O)$ tại $B, C$ cắt nhau tại $T$. Đường thẳng $OS$ cắt lại đường tròn ngoại tiếp tam giác $TBC$ tại $X$. Đường thẳng $XT$ cắt $AD$ tại $K$. Chứng minh rằng $D$ là trung điểm của $AK$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/557/figures/08-bai4.svg' | relative_url }}" alt="Hình vẽ Bài 4 — Tiếp tuyến tại B, C và định lý Brocard">
</figure>

**Lời giải.** Gọi $K'$ là điểm đối xứng với $A$ qua $BC$; $K'B, K'C$ cắt lại $(O)$ lần lượt tại $P, Q$ tương ứng. Theo bài toán 3, $S$ chính là giao điểm $PQ$ với $BC$. Gọi $G$ là giao điểm của hai đường thẳng $BQ$ và $PC$. Áp dụng định lý Pascal vào $6$ điểm $\begin{pmatrix} B & C & Q \\ C & B & P \end{pmatrix}$ ta có $3$ điểm $G, K', T$ thẳng hàng. Áp dụng định lý Brocard cho tứ giác toàn phần $PBQC.K'G$ ta có $S$ là trực tâm của tam giác $GK'O$, hay $OX \perp TK'$. Theo giả thiết ta có $OX \perp TX$. Dẫn đến ba điểm $X, K', T$ thẳng hàng, hay $K \equiv K'$. Vậy $D$ là trung điểm của $AK$.

*Nhận xét.* Mấu chốt lời giải bài toán 4 là dựa vào việc xây dựng lại mô hình bài toán 3, từ đó phát hiện ra điểm $S$ là trực tâm của tam giác $GK'O$. Tiếp tục khai thác mô hình trên chúng ta đến với bài toán sau.

---

**Bài 5 (Hong Kong MO 2014).** *Cho tam giác $ABC$ không cân. Gọi $D, E$ là các điểm nằm trên cạnh $AB$ và $AC$ tương ứng sao cho hai đường tròn ngoại tiếp tam giác $ACD$ và tam giác $ABE$ đều nhận $BC$ làm tiếp tuyến. Gọi $F$ là giao điểm của $BC$ và $DE$. Chứng minh rằng $AF$ vuông góc với đường thẳng Euler của tam giác $ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/557/figures/08-bai5.svg' | relative_url }}" alt="Hình vẽ Bài 5 (Hong Kong MO 2014)">
</figure>

**Lời giải.** Gọi $O, H$ lần lượt là tâm đường tròn ngoại tiếp và trực tâm tam giác $ABC$. Giả sử đường tròn tâm $H$ bán kính $AH$ cắt các tia $AB, AC$ lần lượt tại $Y, Z$. Ta có:
$$\widehat{AYZ} = \frac{1}{2}\widehat{AHZ} = 90^\circ - \widehat{HAC} = \widehat{ACB}$$
và $\widehat{HCB} = \widehat{BAH} = \widehat{BYH}$.

Suy ra $5$ điểm $Y, B, C, Z, H$ nằm trên đường tròn $(w)$. Mặt khác:
$$\widehat{DCB} = \widehat{BAC} \left(= \frac{1}{2}\text{sđ}\;\widehat{CD}\right) = 180^\circ - \widehat{BHC} = \widehat{BZC},$$
suy ra $CD$ là tiếp tuyến của $(w)$. Chứng minh tương tự $BE$ cũng là tiếp tuyến của $(w)$. Gọi $F'$ là giao điểm của $YZ$ và $BC$. Áp dụng định lý Pascal cho sáu điểm $\begin{pmatrix} B & C & Y \\ Z & B & C \end{pmatrix}$ ta có ba điểm $D, E, F'$ thẳng hàng. Mà theo giả thiết, $F$ là giao điểm của $BC$ và $DE$ nên $F \equiv F'$, hay điểm $F$ nằm trên đường thẳng $YZ$. Suy ra $\overline{FB}\cdot\overline{FC} = \overline{FY}\cdot\overline{FZ}$, hay $\mathscr{P}_{F/(O)} = \mathscr{P}_{F/(H)}$. Dẫn đến $AF$ là trục đẳng phương của $2$ đường tròn $(O)$ và đường tròn tâm $H$ bán kính $AH$. Vậy $AF$ vuông góc với $OH$.

Tiếp tục khai thác mô hình trên, chúng ta đến với bài toán sau.

---

**Bài 6.** *Cho tam giác $ABC$ nhọn, không cân nội tiếp đường tròn $(O)$. Gọi $H$ là trực tâm của tam giác $ABC$ và $E, F$ lần lượt là chân đường cao hạ từ các đỉnh $B, C$. $AH$ cắt $(O)$ tại $D$ khác $A$. Đường tròn ngoại tiếp tam giác $AEF$ cắt lại đường tròn $(O)$ tại điểm $Q$ khác điểm $A$. Gọi $K, I, L$ lần lượt là trung điểm của các cạnh $AB, AH$ và $AC$ tương ứng. $EI$ cắt $BD$ tại $M$, $FI$ cắt $CD$ tại $N$, $AQ$ cắt $EF$ tại $R$ và $LK$ cắt tiếp tuyến tại $A$ của đường tròn $(O)$ tại $P$. Chứng minh rằng bốn điểm $M, N, R, P$ cùng nằm trên đường thẳng vuông góc với $OH$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/557/figures/08-bai6.svg' | relative_url }}" alt="Hình vẽ Bài 6 — Trục đẳng phương đường tròn Euler và (O)">
</figure>

**Lời giải.** Gọi $U, S, V$ lần lượt là trung điểm các cạnh $HB, HD, HC$ và $T$ là tâm đường tròn Euler của tam giác $ABC$. Ta có:
$$\overline{HU}\cdot\overline{HE} = \overline{HS}\cdot\overline{HI} = \overline{HV}\cdot\overline{HF} \Leftrightarrow 2\overline{HU}\cdot\overline{HE} = 2\overline{HS}\cdot\overline{HI} = 2\overline{HV}\cdot\overline{HF} \Leftrightarrow \overline{HB}\cdot\overline{HE} = \overline{HD}\cdot\overline{HI} = \overline{HC}\cdot\overline{HF}.$$

Suy ra các tứ giác $BDEI$ và $CDFI$ nội tiếp, dẫn đến:
$$\overline{ME}\cdot\overline{MI} = \overline{MB}\cdot\overline{MD} \quad \text{và} \quad \overline{NF}\cdot\overline{NI} = \overline{ND}\cdot\overline{NC}.$$

Từ đó ta có điểm $M$ và điểm $N$ nằm trên trục đẳng phương của hai đường tròn $(T)$ và $(O)$.

Tương tự ta có $\overline{RQ}\cdot\overline{RA} = \overline{RF}\cdot\overline{RE}$ nên điểm $R$ cũng nằm trên trục đẳng phương của hai đường tròn $(T)$ và $(O)$.

Mặt khác, $\widehat{PAB} = \widehat{BCA} = \widehat{ALP}$ nên $AP$ cũng là tiếp tuyến của đường tròn ngoại tiếp tam giác $ALK$. Suy ra $PA^2 = \overline{PK}\cdot\overline{PL}$, hay điểm $P$ nằm trên trục đẳng phương của hai đường tròn $(T)$ và $(O)$.

Vậy $4$ điểm $M, N, R, P$ cùng nằm trên trục đẳng phương của hai đường tròn $(T)$ và $(O)$ và rõ ràng đường thẳng này vuông góc với $OH$.

Tiếp tục khai thác mô hình trên, chúng ta đến với bài toán sau.

---

**Bài 7.** *Cho tam giác $ABC$ nhọn, không cân có trực tâm $H$ nội tiếp đường tròn $(O)$. Gọi $G$ là trọng tâm của tam giác $ABC$ và $D$ là chân đường cao hạ từ đỉnh $A$ trên $BC$. Tia $GD$ cắt đường tròn $(O)$ tại $X$ và tia $GA$ cắt đường tròn Euler của tam giác $ABC$ tại $Y$. Gọi $M, N$ lần lượt là trung điểm của $AB, AC$. Đường thẳng $MN$ cắt tiếp tuyến tại $A$ của đường tròn $(O)$ tại $Z$. $d$ là đường thẳng qua $Z$ và vuông góc với đường thẳng $OH$. Qua $A$ kẻ đường thẳng song song với $BC$ cắt lại đường tròn $(O)$ tại $P$. Chứng minh rằng:*

*a) Các điểm $D, G, P$ thẳng hàng.*

*b) Các đường thẳng $d, AX$ và $DY$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/557/figures/08-bai7.svg' | relative_url }}" alt="Hình vẽ Bài 7 — Ba đường thẳng d, AX, DY đồng quy">
</figure>

**Lời giải.**

a) Theo giả thiết ta thấy tứ giác $ABCP$ là hình thang cân nên $\widehat{BCP} = \widehat{ABC}$. Lại có $MN$ là đường trung trực của $AD$ nên $BM = MA = MD$. Dẫn đến tam giác $MBD$ cân tại $M$. Suy ra $\widehat{BCP} = \widehat{ABC} = \widehat{MDB}$. Từ đó $DM \parallel CP$ và rõ ràng là $MD = \dfrac{1}{2}AB = \dfrac{1}{2}CP$. Gọi $G'$ là giao điểm của $DP$ với $CM$, ta có:
$$\frac{G'C}{G'M} = \frac{G'P}{G'D} = \frac{PC}{MD} = 2.$$
Mà $\dfrac{GC}{GM} = 2$ nên $\dfrac{GC}{GM} = \dfrac{G'C}{G'M}$. Suy ra $G \equiv G'$, hay ba điểm $D, G, P$ thẳng hàng.

b) Gọi $I$ là trung điểm của $BC$. Ta có $\widehat{DYI} = \widehat{IMD} = \widehat{ACP} = \widehat{AXP}$. Suy ra tứ giác $AYDX$ nội tiếp. Dẫn đến $AX$ là trục đẳng phương của đường tròn ngoại tiếp tứ giác $AYDX$ với đường tròn $(O)$ và $DY$ là trục đẳng phương của đường tròn Euler của tam giác $ABC$ với đường tròn ngoại tiếp tứ giác $AYDX$.

Mặt khác, theo bài toán 6 ta có đường thẳng $d$ là trục đẳng phương của đường tròn Euler của tam giác $ABC$ với đường tròn $(O)$. Vậy các đường thẳng $d, AX$ và $DY$ đồng quy tại tâm đẳng phương của $3$ đường tròn nêu trên.

*Nhận xét.* Câu a của bài toán 7 là một bổ đề quan trọng đã từng xuất hiện trong nhiều đề thi học sinh giỏi các cấp. Sau đây chúng ta đến với mô hình tổng quát hơn, đó là thay đổi giả thiết điểm $H$ là trực tâm và điểm $O$ là tâm đường tròn ngoại tiếp tam giác $ABC$ bởi hai điểm liên hợp đẳng giác $P$ và $Q$ bất kì trong tam giác. Chúng ta có bài toán sau.

---

**Bài 8 (Chọn Đội tuyển Vĩnh Long năm 2022).** *Cho tam giác $ABC$ có $P$ nằm trong tam giác. Lấy điểm $Q$ sao cho các đường thẳng $AQ, BQ$ và $CQ$ lần lượt đối xứng với các đường thẳng $AP, BP$ và $CP$ qua phân giác trong các góc $\widehat{BAC}, \widehat{ABC}$ và $\widehat{ACB}$ tương ứng. Gọi $M, N$ lần lượt là hình chiếu vuông góc của $P$ trên $AB$ và $AC$; $K, L$ lần lượt là hình chiếu vuông góc của $Q$ trên $AB$ và $AC$.*

*a) Chứng minh rằng các điểm $M, N, L, K$ nằm trên một đường tròn. Tìm tâm của đường tròn đó.*

*b) Gọi $T$ là giao điểm của $MN$ và $KL$. Chứng minh rằng $AT$ vuông góc với $PQ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/557/figures/08-bai8.svg' | relative_url }}" alt="Hình vẽ Bài 8 (Chọn Đội tuyển Vĩnh Long 2022)">
</figure>

**Lời giải.**

a) Ta có: $AM = AP\cdot\cos\widehat{MAP}$, $AN = AP\cdot\cos\widehat{NAP}$, $AK = AQ\cdot\cos\widehat{KAQ}$, $AL = AQ\cdot\cos\widehat{LAQ}$.

Do $AP, AQ$ là hai đường đẳng giác trong góc $\widehat{BAC}$ nên $\widehat{MAP} = \widehat{LAQ}$ và $\widehat{NAP} = \widehat{KAQ}$. Từ đó:
$$AM \cdot AK = AP\cos\widehat{MAP}\cdot AQ\cos\widehat{KAQ} = AP\cos\widehat{LAQ}\cdot AQ\cos\widehat{NAP} = AN \cdot AL.$$

Suy ra các điểm $M, N, L, K$ nằm trên một đường tròn.

Lại có tứ giác $MKQP$ và tứ giác $NLQP$ là hình thang vuông nên theo tính chất đường trung bình của hình thang dễ thấy hai đường trung trực của cạnh $MK$ và cạnh $NL$ cắt nhau tại $O$ là trung điểm của cạnh $PQ$. Vậy $O$ là tâm đường tròn đi qua các điểm $M, N, L, K$.

b) Gọi $(O_1), (O_2)$ lần lượt là tâm đường tròn ngoại tiếp tứ giác $AMPN$ và $AKQL$.

Ta có $\overline{TK}\cdot\overline{TL} = \overline{TM}\cdot\overline{TN}$ hay $\mathscr{P}_{T/(O_1)} = \mathscr{P}_{T/(O_2)}$.

Suy ra $AT$ là trục đẳng phương của $2$ đường tròn $(O_1)$ và $(O_2)$, dẫn đến $AT \perp O_1O_2$. Mà $O_1O_2$ là đường trung bình của tam giác $APQ$ nên $AT \perp PQ$.

*Nhận xét.* Ta thấy trong bài toán 8, giả thiết $P, Q$ là hai điểm liên hợp đẳng giác là không cần thiết, chỉ cần lấy $P, Q$ là hai điểm bất kì trên hai đường đẳng giác góc $\widehat{BAC}$ là đủ.

Cuối cùng, xin mời bạn đọc đến với các bài toán tự luyện sau.

### BÀI TẬP TỰ LUYỆN

**Bài 1 (China Second Round Olympiad 2001).** Gọi $O, H$ lần lượt là tâm đường tròn ngoại tiếp và trực tâm tam giác $ABC$. Đường thẳng $AH$ cắt $BC$ tại $D$, đường thẳng $BH$ cắt $AC$ tại $E$, đường thẳng $CH$ cắt $AB$ tại $F$, đường thẳng $AB$ và $ED$ cắt nhau tại $M$, $AC$ và $FD$ cắt nhau tại $N$. Chứng minh rằng $OH$ vuông góc với $MN$.

**Bài 2 (Oral Moscow Geometry Olympiad 2014).** Cho tam giác nhọn $ABC$ có các đường trung tuyến $AA_0, BB_0, CC_0$ đồng quy tại $M$ và các đường cao $AA_1, BB_1, CC_1$ đồng quy tại $H$. Tiếp tuyến tại $C_1$ của đường tròn ngoại tiếp tam giác $A_1B_1C_1$ cắt đường thẳng $A_0B_0$ tại $C'$. Các điểm $A'$ và $B'$ được định nghĩa tương tự. Chứng minh rằng các điểm $A', B'$ và $C'$ nằm trên đường thẳng vuông góc với $MH$.

**Bài 3 (German TST 2022).** Cho tam giác $ABC$ có trực tâm $H$ và tâm đường tròn ngoại tiếp là $O$. Gọi $P$ là điểm nằm trong mặt phẳng sao cho $AP$ vuông góc với $BC$. Các điểm $Q$ và $R$ lần lượt là điểm đối xứng của $P$ qua $AC, AB$ tương ứng. $Y$ là hình chiếu vuông góc của $R$ trên $AC$ và $Z$ là hình chiếu vuông góc của $Q$ trên $AB$. Giả sử rằng $H \ne O$ và $Y \ne Z$. Chứng minh rằng $YZ$ vuông góc với $OH$.

**Bài 4 (Chọn Đội tuyển PTNK năm 2020 ngày 1).** Cho tam giác $ABC$ nhọn nội tiếp đường tròn $(O)$. Gọi $H$ là trực tâm của tam giác $ABC$ và $AH, BH, CH$ cắt các cạnh đối diện lần lượt tại $D, E, F$. Gọi $I, M, N$ lần lượt là trung điểm của các cạnh $BC, HB, HC$ và $HB, HC$ cắt lại $(O)$ theo thứ tự tại $L, K$. Giả sử $KL$ cắt $MN$ tại $G$. Trên $EF$ lấy điểm $T$ sao cho $AT$ vuông góc với $HI$. Chứng minh rằng $GT$ vuông góc với $OH$.
