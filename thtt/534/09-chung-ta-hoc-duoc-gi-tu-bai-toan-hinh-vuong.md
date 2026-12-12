---
layout: thtt_article
title: "Chúng ta học được gì từ bài toán hình vuông"
slug: chung-ta-hoc-duoc-gi-tu-bai-toan-hinh-vuong
section: "Diễn đàn dạy học toán"
author: "Nguyễn Huy Hoàng (Trường THPT chuyên Lê Quý Đôn, Bình Định)"
issue: 534
month: 12
year: 2021
magazine_pages: "33–37"
pages: "33–37"
lang: vi
permalink: /thtt/534/chung-ta-hoc-duoc-gi-tu-bai-toan-hinh-vuong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/photos/sec-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy học toán theo chương trình và SGK mới">
</figure>

Bài viết sẽ tập trung khai thác hai bài toán quen thuộc trong chương trình bậc THCS, qua đó thấy được tầm quan trọng của việc tìm hiểu sâu một bài toán đối với học sinh khi học bộ môn này.

## 1. Hình vuông và tam giác đều

**Bài toán 1.** *Bên trong hình vuông $ABCD$ ta dựng tam giác đều $CDE$. Tính số đo góc $\widehat{AEB}$.*

**Lời giải.** Vì tam giác $EDC$ là tam giác đều nên $\widehat{EDC} = 60^\circ$ suy ra $\widehat{ADE} = 30^\circ$. Mà $DA = DC = DE$ nên tam giác $DAE$ cân tại $D$, kéo theo $\widehat{DAE} = 75^\circ$. Từ đó $\widehat{EAB} = 15^\circ$. Hoàn toàn tương tự, ta cũng chứng minh được $\widehat{EBA} = 15^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-09-1.svg' | relative_url }}" alt="Hình vuông ABCD và tam giác đều CDE">
</figure>

Từ đây ta có $\widehat{AEB} = 180^\circ - \widehat{EAB} - \widehat{EBA} = 150^\circ$.

Ta đặt câu hỏi rằng liệu dựng tam giác đều phía bên ngoài hình vuông thì sẽ ra sao?

**Bài toán 2.** *Cho hình vuông $ABCD$. Dựng bên ngoài hình vuông tam giác đều $CDE$. Tính góc $\widehat{AEB}$.*

Lời giải hoàn toàn giống như trên, xin nhường cho bạn đọc rèn luyện. Đáp án là $30^\circ$.

*Nhận xét.* Bài toán trên là một bài biến đổi góc cơ bản trong chương trình toán lớp 7. Nhưng, nếu phát biểu bài toán trên ở dạng đảo thì nó sẽ khó hơn đôi chút, vì khi đó chúng ta sẽ không thể sử dụng các tam giác cân để tính góc:

**Bài toán 3 (Bài toán đảo).** *Cho hình vuông $ABCD$. Dựng bên trong hình vuông một tam giác $EAB$ cân tại $E$ sao cho $\widehat{AEB} = 150^\circ$. Chứng minh rằng tam giác $EDC$ là tam giác đều.*

**Lời giải.** Trong nửa mặt phẳng bờ $AE$ lấy điểm $F$ sao cho tam giác $FAE$ đều. Từ giả thiết và cách dựng hình, ta có: $\widehat{EAB} = 15^\circ, \; \widehat{FAE} = 60^\circ$ nên $\widehat{DAF} = 15^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-09-3.svg' | relative_url }}" alt="Hình vẽ Bài toán 3">
</figure>

Xét $\triangle EAB$ và $\triangle FAD$ có $\widehat{EAB} = \widehat{FAD} = 15^\circ$, $AE = AF$ và $AB = AD$ nên $\triangle EAB = \triangle FAD$ (c.g.c). Từ đó tam giác $FAD$ cân tại $F$ nên $FA = FD = FE$.

Sử dụng tính chất góc ngoài của tam giác, ta có

$$60^\circ = \widehat{AFE} = \widehat{FAD} + \widehat{FDA} + \widehat{FED} + \widehat{FDE} = 2\widehat{ADF} + 2\widehat{FDE} = 2\widehat{ADE}.$$

Do đó $\widehat{ADE} = 30^\circ$, suy ra $\widehat{EDC} = 60^\circ$. Hoàn toàn tương tự, ta cũng có $\widehat{ECD} = 60^\circ$. Từ đó tam giác $EDC$ là tam giác đều.

*Nhận xét.* Tuy lời giải bài toán 1 không thể áp dụng cho bài toán này, nhưng ta thấy rằng, việc dựng tam giác đều trong bài toán 1 đã mở ra con đường rất sáng sủa để giải bài toán 3. Giải xong bài toán 1 và 3, ta có một kết quả để phát hiện nhanh các tính chất hình học trong quá trình giải các bài toán khác, chẳng hạn:

**Bài toán 4 (All Siberian MO 2016).** *Trong hình vuông $ABCD$ dựng bên trong các tam giác đều $ADK$ và $ABL$. Chứng minh tam giác $CKL$ đều.*

**Lời giải.** Sử dụng kết quả bài toán 1, ta thấy ngay tam giác $KBC$ và $LDC$ là tam giác cân tại $K, L$ có góc ở đỉnh bằng $150^\circ$ nên $\triangle KCB = \triangle LCD$ (c.g.c). Từ đó $CL = CK$. Lại có $\widehat{LCD} = \widehat{KCB} = 15^\circ$ nên $\widehat{KCL} = 60^\circ$. Vậy tam giác $KCL$ đều.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-09-4.svg' | relative_url }}" alt="Hình vẽ Bài toán 4">
</figure>

**Bài toán 5 (All Siberian 2015).** *Dựng bên trong hình vuông $ABCD$ tam giác $ABL$ đều. Gọi $K$ là giao điểm $AC$ và $BL$. Chứng minh $CK = CL$.*

*Gợi ý.* Chứng minh hai góc đáy cùng bằng $75^\circ$.

**Bài toán 6 (Tổng quát).** *Cho hình vuông $ABCD$. Lấy điểm $E$ sao cho tam giác $EAB$ và $ECD$ cân tại $E$. Hãy tìm mối liên hệ giữa góc $\widehat{AEB}$ và góc $\widehat{CED}$.*

**Lời giải.** Gọi $M, N$ là trung điểm $CD$ và $AB$. Từ giả thiết ta có $E$ nằm trên đường thẳng $MN$. Không mất tổng quát, giả sử độ dài cạnh hình vuông là $2$. Đặt $\widehat{DEC} = 2\alpha$ và $\widehat{AEB} = 2\beta$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-09-6.svg' | relative_url }}" alt="Hình vẽ Bài toán 6">
</figure>

Sử dụng hệ thức lượng giác trong các tam giác vuông $MED$ và $NEA$:

$$EM = DM \cdot \cot\alpha = \cot\alpha, \qquad EN = AN \cdot \cot\beta = \cot\beta.$$

- *Trường hợp 1.* $E$ nằm trên đoạn thẳng $MN$: Vì $E$ nằm giữa $M$ và $N$ nên $EM + EN = MN$ hay $\cot\alpha + \cot\beta = 2$.
- *Trường hợp 2.* $E$ nằm trên tia đối tia $MN$: Vì $M$ nằm giữa $E$ và $N$ nên $EN - EM = MN$ hay $\cot\beta - \cot\alpha = 2$.
- *Trường hợp 3.* $E$ nằm trên tia đối tia $NM$: Vì $N$ nằm giữa $E$ và $M$ nên $EM - EN = MN$ hay $\cot\alpha - \cot\beta = 2$.

**Bài toán 7 (Tổng quát bài toán 6).** *Cho hình chữ nhật $ANMD$ có $AD = x AN$. Trên cạnh $MN$ lấy điểm $E$ tùy ý. Chứng minh rằng*

$$\cot\widehat{AEN} + \cot\widehat{DEM} = x.$$

**Bài toán 8.** *Cho hình chữ nhật $ABCD$ có $AB = \sqrt{3}, \; AD = 4$. Đường tròn đường kính $AD$ cắt $BC$ tại $K$ và $L$. Tính độ dài $KL$.*

**Bài toán 9.** *Cho hình vuông $ABCD$ có cạnh là $x$. Lấy điểm $E$ bên trong hình vuông sao cho $EA = \sqrt{3}, \; EC = \sqrt{5}$ và $ED = \sqrt{6}$.*
a) Tính độ dài $EB$. &emsp; b) Tìm $x$.

*Gợi ý.* a) Hạ các đường vuông góc từ $E$ xuống các cạnh của hình vuông và dùng bốn lần định lý Pythagoras. b) Sử dụng định lý côsin cho hai tam giác $ABE$ và $EBC$, với chú ý hai góc $ABE$ và $EBC$ phụ nhau, đưa về giải phương trình trùng phương ẩn $x$.

Người ta còn đặt ra bài toán: *Không tồn tại điểm $E$ nằm trong mặt phẳng chứa hình vuông $ABCD$ có cạnh là $1$ sao cho các khoảng cách $EA, EB, EC, ED$ đều là số hữu tỷ.* Bài toán trên còn gọi là *Bài toán hình vuông đơn vị* và đến nay vẫn chưa có lời giải được hoàn thiện.

## 2. Về hai trung điểm của cạnh hình vuông

**Bài toán 1.** *Cho hình vuông $ABCD$ có $M, N$ là trung điểm của $BC$ và $BA$. Chứng minh $CN \perp DM$.*

**Bài toán 2 (Tổng quát Bài toán 1).** *Cho hình vuông $ABCD$. Trên tia $BA$ và tia $CB$ lấy điểm $M, N$ sao cho $BN = CM$. Khi đó $DM \perp CN$.*

**Lời giải.** Ta có $\widehat{NBC} = \widehat{MCD} = 90^\circ$, $BN = CM$ và $BC = CD$, nên $\triangle BNC = \triangle CMD$ (c.g.c), suy ra $\widehat{C_1} = \widehat{D_1}$. Từ đó $\widehat{D_1} + \widehat{C_2} = \widehat{C_1} + \widehat{C_2} = 90^\circ$. Suy ra $DM \perp CN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-09-2-2.svg' | relative_url }}" alt="Hình vẽ Phần 2 Bài toán 2">
</figure>

**Bài toán 3 (Đảo Bài toán 1).** *Cho hình vuông $ABCD$ có $M$ là trung điểm $BC$. Khi đó đường thẳng qua $C$ vuông góc $DM$ đi qua trung điểm $AB$.*

**Bài toán 4 (Moldova NMO 2015).** *Trên cạnh $CB, CD$ của hình vuông $ABCD$ lần lượt lấy $E, F$ sao cho $BE = CF$. Gọi $G$ là giao điểm của $BF$ và $DE$. Chứng minh rằng $AG$ vuông góc với $EF$.*

**Lời giải.** Theo bài toán 2: Vì $BE = CF$ nên $AE \perp BF$; vì $DF = CE$ nên $DE \perp AF$. Từ hai điều trên suy ra $G$ là trực tâm tam giác $AEF$ nên $AG \perp EF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-09-2-4.svg' | relative_url }}" alt="Hình vẽ Phần 2 Bài toán 4">
</figure>

**Bài toán 5 (Moldova NMO 2020).** *Cho hình vuông $ABCD$ có $E$ là trung điểm $AD$ và $F$ là giao điểm $BD$ và $CE$. Chứng minh rằng $BE$ vuông góc $AF$.*

**Lời giải.** Gọi $K$ là trung điểm $CD$. Theo Bài toán 1 ta có $AK \perp BE$. Vậy sẽ hoàn tất nếu ta chứng minh được $A, F, K$ thẳng hàng. Có hai cách để chứng minh điều này:

- *Cách 1.* Gọi $O$ là tâm của hình vuông. Ta có $DO, CE$ là đường trung tuyến trong tam giác $ADC$ nên $F$ là trọng tâm của tam giác $ADC$. Vậy nên $AF$ đi qua trung điểm $K$ của $CD$.
- *Cách 2.* Áp dụng định lý Thales cho $DE \parallel BC$, ta có $\dfrac{FE}{FC} = \dfrac{DE}{BC} = \dfrac{1}{2}$. Từ đó $\dfrac{FE}{FC} \cdot \dfrac{KC}{KD} \cdot \dfrac{AD}{AE} = \dfrac{1}{2} \cdot 1 \cdot 2 = 1$. Theo định lý đảo của định lý Menelaus thì $A, F, K$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-09-2-5.svg' | relative_url }}" alt="Hình vẽ Phần 2 Bài toán 5">
</figure>

**Bài toán 6.** *Cho hình vuông $ABCD$. Trên cạnh $AD, BC$ lần lượt lấy hai điểm $E, G$ sao cho $EA = 2ED$ và $GB = 3GC$, gọi $F$ là giao điểm $EC$ và $DG$. Chứng minh rằng $BE \perp AF$.*

*Gợi ý.* Gọi $K = AF \cap CD$. Dùng định lý Menelaus để chứng minh $KD = 2KC$. Từ đó $AE = DK$.

**Bài toán 7.** *Cho tam giác $OAD$ vuông cân. Trên cạnh $OA, OD, AD$ lần lượt lấy các điểm $E, F, G$ sao cho $EA = ED$; $DF = 2FO$ và $GA = 2GO$. Chứng minh rằng $EG$ vuông góc với $AF$.*

**Bài toán 8.** *Cho hình vuông $ABCD$. Trên cạnh $BC$ lấy điểm $E$ sao cho $EC = 2EB$. Trên cạnh $DE$ lấy điểm $F$ sao cho $FD = 6FE$. Đường thẳng qua $B$ song song $AF$ cắt đường thẳng $CD$ tại $G$. Chứng minh $AG$ vuông góc với $BF$.*

**Lời giải.** Gọi $I$ là giao điểm $BF$ và $CD$. Áp dụng định lý Menelaus cho tam giác $DEC$, ta có:

$$\frac{ID}{IC} \cdot \frac{BC}{BE} \cdot \frac{FE}{FD} = 1 \Rightarrow \frac{ID}{IC} = \frac{1}{3} \cdot 6 = 2, \quad \text{từ đó } IC = BE.$$

Áp dụng bài toán 2, ta có $AE \perp BI \;(1)$. Theo bài toán 4, ta có $AF \perp EI$. Lại có $BG \parallel AF$ nên $EI \perp BG$. Kết hợp $BC \perp IG$, ta suy ra $E$ là trực tâm tam giác $BIG$, từ đó $GE \perp BI \;(2)$. Từ $(1)$ và $(2)$ ta suy ra $A, E, G$ cùng nằm trên đường thẳng vuông góc với $BI$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-09-2-8.svg' | relative_url }}" alt="Hình vẽ Phần 2 Bài toán 8">
</figure>

**Bài toán 9.** *Cho tam giác $ABC$ vuông cân tại $A$ có $M, N$ là trung điểm $AB, AC$. Gọi $H$ là hình chiếu của $N$ lên $MC$. Chứng minh rằng:*
a) $BA = BH$; &emsp; b) $BH$ đi qua trung điểm của $NC$.

**Lời giải.** Dựng hình vuông $ABDC$. Sử dụng Bài toán 1, không khó để thấy $N, D, H$ thẳng hàng.

a) Vì $\widehat{MBD} = \widehat{MHD} = 90^\circ$ nên tứ giác $BDHM$ là tứ giác nội tiếp. Do đó $\widehat{BHD} = \widehat{BMD}$. Mặt khác, dễ thấy $\triangle MBD = \triangle MAC$ (c.g.c) nên $\widehat{BMD} = \widehat{AMC}$. Vì $\widehat{MAN} = \widehat{MHN} = 90^\circ$ nên $\widehat{AMC} = \widehat{HNC}$. Vì $NC \parallel BD$ nên $\widehat{HNC} = \widehat{HDB}$. Vậy $\widehat{BHD} = \widehat{HDB}$ nên tam giác $BHD$ cân tại $B$ (suy ra $BH = BD = BA$).

b) Gọi $I$ là giao điểm của $BH$ và $AC$. Sử dụng kết quả câu trên và các cặp góc so le trong, ta có $\widehat{NHI} = \widehat{BHD} = \widehat{BDH} = \widehat{HNI}$ nên tam giác $INH$ cân tại $I$. Mặt khác, $\widehat{ICH} = 90^\circ - \widehat{INH} = 90^\circ - \widehat{IHN} = \widehat{IHC}$ hay tam giác $IHC$ cân tại $I$. Từ hai tam giác cân này, ta có $IN = IH = IC$ hay $I$ là trung điểm của $NC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-09-2-9.svg' | relative_url }}" alt="Hình vẽ Phần 2 Bài toán 9">
</figure>

**Bài toán 10 (Bài P486, Tạp chí Pi).** *Cho hình vuông $ABCD$ có đường tròn nội tiếp $(O, r)$. Lấy $E, F$ sao cho $B, D$ lần lượt là trung điểm của $CE$ và $CF$. Gọi $H$ là hình chiếu của $D$ lên $BF$. Chứng minh rằng $EH$ tiếp xúc $(O, r)$.*

*Gợi ý.* Từ bài toán trên ta có ngay $\triangle OEH = \triangle OEC$ (c.c.c) nên khoảng cách từ $O$ đến đáy của hai tam giác sẽ bằng nhau và bằng $r$, nên $EH$ tiếp xúc với $(O)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-09-2-10.svg' | relative_url }}" alt="Hình vẽ Phần 2 Bài toán 10">
</figure>

**Bài toán 11.** *Cho tam giác $ABC$ có $AB = 4, AC = 3, BC = 5$. Gọi $I$ là tâm đường tròn nội tiếp của tam giác $ABC$. Đường tròn tâm $I$, bán kính $IA$ cắt $BC$ tại $H$ và $K$, với $K$ nằm giữa $B$ và $H$. Chứng minh rằng $K$ là trung điểm $BH$ và tứ giác $AIKB$ nội tiếp.*

**Bài toán 12 (Đề thi vào lớp 10, THPT chuyên Lâm Đồng 2021).** *Cho hình vuông $ABCD$. Đường tròn $(A, AB)$ cắt đường tròn đường kính $BC$ tại $E$ khác $B$. Chứng minh rằng $CE$ đi qua trung điểm $F$ của $AD$.*

**Bài toán 13 (Kyiv City MO 2017).** *Cho hình vuông $ABCD$ có $M$ là trung điểm $BC$. Gọi $H$ là hình chiếu của $C$ lên $DM$. Chứng minh rằng $AH = AB$.*

**Bài toán 14 (Poland JMO 2016).** *Trong hình vuông $ABCD$ lấy $P$ sao cho $AD = AP$ và $\widehat{DPC} = 90^\circ$. Chứng minh rằng $DP = 2CP$.*

**Bài toán 15.** *Cho tam giác $MAN$ vuông cân tại $M$ có $B$ là trung điểm $MN$. Lấy điểm $C$ trên nửa mặt phẳng bờ $MN$ không chứa $A$ sao cho tam giác $ABC$ vuông cân tại $B$. Chứng minh $\widehat{CBM} + \widehat{CNM} = 45^\circ$.*

**Bài toán 16.** *Cho hình vuông $ABCD$. Đường tròn $(A, AB)$ cắt đường tròn đường kính $BC$ tại $E$ khác $B$. Gọi $F$ là điểm bất kỳ trên cung $BD$ chứa điểm $E$. Chứng minh rằng $S_{AEF} = S_{BEF} + S_{CEF} + S_{DEF}$.*

## 3. Kết luận

Bài viết trên nêu ra một phương pháp để học toán: Tìm hiểu thật sâu, thật rộng, thật sâu sắc và ứng dụng linh hoạt vào các tình huống khi làm bài. Dẫn lời của nhà bác học A. Einstein để thay cho lời kết: *"The important thing is not stop questioning"* (Tạm dịch: Điều quan trọng nhất là không ngừng đặt câu hỏi).

### Bài tập rèn luyện

**Bài tập 1 (Bài P383, Tạp chí Pi).** Cho hình vuông $ABCD$. Gọi $M, N$ lần lượt là trung điểm $CD$ và $AD$. Gọi $P$ là giao điểm $AM$ với $BN$ và $H$ là trực tâm của tam giác $PDM$. Lấy $L$ sao cho $P$ là trung điểm $LN$. Gọi $K$ là trung điểm $MN$. Chứng minh rằng $H, K, L$ thẳng hàng và tính $\dfrac{KH}{KL}$.

**Bài tập 2.** Cho hình vuông $ABCD$ có cạnh là $3$. Lấy $M, N$ lần lượt thuộc $CD, DA$ sao cho $CM = DN = 1$. Gọi $P$ là giao điểm $AM$ với $BN$. Lấy điểm $I$ trên đoạn thẳng $MN$ sao cho $IM = 2IN$. Gọi $L$ là đối xứng với $N$ qua $P$ và $K$ là đối xứng $D$ qua $I$. Chứng minh $KL$ đi qua trực tâm $H$ của tam giác $PDM$.

**Bài tập 3 (UNSW Australia 2020).** Cho hình vuông $UNSW$. Trên cạnh $UN, UW$ lần lượt lấy các điểm $A, B$ sao cho $UA = UB$. Gọi $E$ là hình chiếu của $U$ lên $BN$. Chứng minh rằng $ES \perp EA$.
