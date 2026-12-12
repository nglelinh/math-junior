---
layout: thtt_article
title: "Định lý Ấu trùng bướm"
slug: "08-dinh-ly-au-trung-buom"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Ngọc Giang (TP. Hồ Chí Minh)"
issue: 454
month: "04"
year: 2015
magazine_pages: "12–15"
pages: "12–15"
lang: vi
permalink: /thtt/454/08-dinh-ly-au-trung-buom/
---

Trong kho tàng các bài toán toán học có một định lí vô cùng nổi tiếng và rất quan trọng đó là *định lí con bướm*. Sở dĩ quan trọng là bởi, định lí con bướm là đối tượng nghiên cứu cả trong chương trình toán sơ cấp cũng như cao cấp. Cho đến nay, người ta đã tìm ra 21 chứng minh định lí con bướm. Các bài toán mở rộng thì rất nhiều, điển hình có thể kể đến mở rộng định lí đối với đường tròn thành định lí đối với cônic, định lí con bướm đơn thành định lí con bướm kép,... Định lí con bướm được phát biểu như sau:

**Định lí 1 (Định lí con bướm).** *Cho $PQ, AB$ và $CD$ là ba dây cung đường tròn đồng quy tại điểm $M$, với $A, D$ nằm về cùng một phía đối với đường thẳng $PQ$ và $B, C$ nằm về phía còn lại. Nếu $PM = QM$ thì $XM = YM$, ở đây $X$ và $Y$ là các giao điểm lần lượt của $PQ$ với $AC$ và $BD$.*

Như vậy, định lí con bướm cho thấy, thứ nhất, ba dây cung $PQ, AB$ và $CD$ đồng quy tại $M$ và ba dây cung này nằm trong đường tròn; thứ hai, $PM = QM$ và thứ ba, kết luận $XM = YM$.

Chúng ta thay dữ kiện đường tròn bằng tam giác, ba dây cung đồng quy nằm trong đường tròn bởi ba cevian đồng quy nằm trong tam giác (Cevian là đoạn thẳng có một đầu là đỉnh và đầu kia nằm trên cạnh đối diện đỉnh này của tam giác cho trước. Cevian là tên xuất phát từ nhà toán học Italia nổi tiếng mà ai trong chúng ta đều biết – Ceva), tính chất $PM = QM$ được thay bởi hai góc bằng nhau thì ta được bài toán rất hay gọi là *định lí ấu trùng con bướm*. Định lí ấu trùng con bướm cũng có rất nhiều tính chất tương tự như định lí con bướm.

**Định lí 2 (Định lí ấu trùng con bướm).** *Cho $AD, BE$ và $CF$ là ba cevian đồng quy trong tam giác $ABC$.*  
a) *Ấu trùng con bướm thứ nhất:* Nếu $\widehat{ADB} = \widehat{ADC}$ thì $\widehat{ADF} = \widehat{ADE}$.  
b) *Ấu trùng con bướm thứ hai:* Nếu $\widehat{DAB} = \widehat{DAC}$ thì $\widehat{DAX} = \widehat{DAY}$, ở đây $X = FD \cap BE$; $Y = ED \cap CF$.

Định lí Ấu trùng con bướm thứ nhất (phần a) chính là bài toán thứ 5 trong kì thi Olympic Canada năm 1994. $\widehat{ADB} = \widehat{ADC}$ ở phần a cho thấy $AD$ là đường cao của tam giác $ABC$. Trong khi đó, $\widehat{DAB} = \widehat{DAC}$ ở phần b) cho thấy $AD$ là phân giác của $\widehat{BAC}$. Bây giờ, chúng ta sẽ không chứng minh định lí ấu trùng con bướm mà đi chứng minh định lí tổng quát của định lí này.

**Định lí 3 (Định lí ấu trùng con bướm tổng quát 1).** *Cho $AD', BE, CF$ là ba cevian đồng quy trong tam giác $ABC$. Trên đường thẳng $AD'$ lấy điểm $D$ bất kì.*  
a) *Ấu trùng con bướm thứ nhất:* Nếu $\widehat{ADB} = \widehat{ADC}$, thì $\widehat{ADF} = \widehat{ADE}$.  
b) *Ấu trùng con bướm thứ hai:* Nếu $\widehat{DAB} = \widehat{DAC}$, thì $\widehat{DAX} = \widehat{DAY}$, ở đây $X = FD \cap BE$; $Y = ED \cap CF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/454/figures/fig-08-h1.svg' | relative_url }}" alt="Hình 1 — Chứng minh Định lí 3a">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/454/figures/fig-08-h2.svg' | relative_url }}" alt="Hình 2 — Chứng minh Định lí 3b">
  <figcaption>Hình 2</figcaption>
</figure>

**Chứng minh.**  
a) *(h.1)* Lấy $C', E'$ lần lượt đối xứng với $C, E$ qua $AD$. Ta có $\widehat{C'DA} = \widehat{BDA}$ ($= \widehat{ADC}$). Vậy $C', B, D$ thẳng hàng. Chứng minh $\widehat{ADF} = \widehat{ADE}$ tương đương với chứng minh ba điểm $D, F, E'$ thẳng hàng.

Áp dụng định lí Ceva, ta có

$$\frac{\overline{D'B}}{\overline{D'C}} \cdot \frac{\overline{EC}}{\overline{EA}} \cdot \frac{\overline{FA}}{\overline{FB}} = -1 \tag{1}$$

Vì $DD'$ là phân giác của $\widehat{BDC}$ nên

$$\frac{D'B}{D'C} = \frac{DB}{DC} = \frac{DB}{DC'} \tag{2}$$

Theo tính chất đối xứng, ta có $\dfrac{EC}{EA} = \dfrac{E'C'}{E'A}$ (3). Từ (1), (2), (3), ta có

$$\frac{\overline{DB}}{\overline{DC'}} \cdot \frac{\overline{E'C'}}{\overline{E'A}} \cdot \frac{\overline{FA}}{\overline{FB}} = 1.$$

Theo định lí Menelaus đảo, ta có ba điểm $D, F, E'$ thẳng hàng.

b) *(h.2)* Gọi $K$ là giao điểm của ba cevian đồng quy $AD', BE, CF$. Lấy $C', E', Y'$ lần lượt đối xứng với $C, E, Y$ qua $AD$. Điều cần chứng minh tương đương với $A, X, Y'$ thẳng hàng.

Áp dụng định lí Menelaus cho tam giác $AFD$ và cát tuyến $BXK$, ta có

$$\frac{\overline{XF}}{\overline{XD}} \cdot \frac{\overline{KD}}{\overline{KA}} \cdot \frac{\overline{BA}}{\overline{BF}} = 1 \tag{4}$$

Áp dụng định lí Menelaus cho tam giác $ADE$ và cát tuyến $CYK$, ta có

$$\frac{\overline{YD}}{\overline{YE}} \cdot \frac{\overline{CE}}{\overline{CA}} \cdot \frac{\overline{KA}}{\overline{KD}} = 1 \tag{5}$$

Từ (4) và (5), ta có

$$\frac{\overline{XF}}{\overline{XD}} \cdot \frac{\overline{YD}}{\overline{YE}} \cdot \frac{\overline{KD}}{\overline{KA}} \cdot \frac{\overline{BA}}{\overline{BF}} \cdot \frac{\overline{CE}}{\overline{CA}} \cdot \frac{\overline{KA}}{\overline{KD}} = 1 \Rightarrow \frac{\overline{XF}}{\overline{XD}} \cdot \frac{\overline{YD}}{\overline{YE}} = \frac{\overline{CA}}{\overline{CE}} \cdot \frac{\overline{BF}}{\overline{BA}},$$

hay

$$\frac{\overline{XF}}{\overline{XD}} \cdot \frac{\overline{YD}}{\overline{YE}} \cdot \frac{\overline{AE}}{\overline{AF}} = \frac{\overline{CA}}{\overline{CE}} \cdot \frac{\overline{BF}}{\overline{BA}} \cdot \frac{\overline{AE}}{\overline{AF}} \tag{6}$$

Do $\dfrac{CA}{BA} = \dfrac{D'C}{D'B}$ (7), theo định lí Ceva $\dfrac{\overline{D'C}}{\overline{D'B}} \cdot \dfrac{\overline{FB}}{\overline{FA}} \cdot \dfrac{\overline{EA}}{\overline{EC}} = -1$ (8), và theo tính chất đối xứng $\dfrac{\overline{YD}}{\overline{YE}} = \dfrac{\overline{Y'D}}{\overline{Y'E'}}$; $EA = E'A$ (9). Từ (6), (7), (8), (9), ta có

$$\frac{\overline{XF}}{\overline{XD}} \cdot \frac{\overline{Y'D}}{\overline{Y'E'}} \cdot \frac{\overline{AE'}}{\overline{AF}} = 1.$$

Theo định lí Menelaus đảo, ta có ba điểm $A, X, Y'$ thẳng hàng.

Phần b) của định lí 3 được phát biểu tổng quát hơn như sau:

**Định lí 4 (Định lí ấu trùng con bướm tổng quát 2).** *Cho $AD', BE, CF$ là ba cevian đồng quy trong tam giác $ABC$. Trên đường thẳng $AD'$ lấy điểm $D$ bất kì. Gọi $M$ là điểm thuộc $AD$ ($M$ khác $A, D, D'$). Gọi $H = DF \cap BM$; $I = DE \cap CM$. Khi đó nếu $\widehat{DAB} = \widehat{DAC}$, thì $\widehat{DAH} = \widehat{DAI}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/454/figures/fig-08-h3.svg' | relative_url }}" alt="Hình 3 — Chứng minh Định lí 4">
  <figcaption>Hình 3</figcaption>
</figure>

**Chứng minh.** *(h.3)* Gọi $C', I', E'$ lần lượt là các điểm đối xứng với $C, I, E$ qua $AD$. Khi đó ta có ba điểm $D, I', E'$ thẳng hàng; ba điểm $M, I', C'$ thẳng hàng.

Áp dụng định lí Menelaus cho tam giác $AFD$ và cát tuyến $BHM$, ta có

$$\frac{\overline{HF}}{\overline{HD}} \cdot \frac{\overline{MD}}{\overline{MA}} \cdot \frac{\overline{BA}}{\overline{BF}} = 1 \tag{10}$$

Áp dụng định lí Menelaus cho tam giác $AED$ và cát tuyến $CIM$, ta có

$$\frac{\overline{ID}}{\overline{IE}} \cdot \frac{\overline{CE}}{\overline{CA}} \cdot \frac{\overline{MA}}{\overline{MD}} = 1 \tag{11}$$

Từ (10) và (11), ta có

$$\frac{\overline{HF}}{\overline{HD}} \cdot \frac{\overline{ID}}{\overline{IE}} \cdot \frac{\overline{MD}}{\overline{MA}} \cdot \frac{\overline{BA}}{\overline{BF}} \cdot \frac{\overline{CE}}{\overline{CA}} \cdot \frac{\overline{MA}}{\overline{MD}} = 1 \tag{12}$$

Mà $DI = DI'; IE = I'E'$, nên từ (12) ta có

$$\frac{\overline{HF}}{\overline{HD}} \cdot \frac{\overline{I'D}}{\overline{I'E'}} = \frac{\overline{CA}}{\overline{CE}} \cdot \frac{\overline{BF}}{\overline{BA}} \Rightarrow \frac{\overline{HF}}{\overline{HD}} \cdot \frac{\overline{I'D}}{\overline{I'E'}} \cdot \frac{\overline{AE'}}{\overline{AF}} = \frac{\overline{AE'}}{\overline{AF}} \cdot \frac{\overline{CA}}{\overline{CE}} \cdot \frac{\overline{BF}}{\overline{BA}} \tag{13}$$

Ta lại có $AE' = AE$; $\dfrac{CA}{BA} = \dfrac{CD'}{D'B}$ (14). Áp dụng định lí Ceva, ta có $\dfrac{\overline{EA}}{\overline{EC}} \cdot \dfrac{\overline{D'C}}{\overline{D'B}} \cdot \dfrac{\overline{FB}}{\overline{FA}} = -1$ (15). Từ (13), (14), (15), suy ra

$$\frac{\overline{HF}}{\overline{HD}} \cdot \frac{\overline{I'D}}{\overline{I'E'}} \cdot \frac{\overline{AE'}}{\overline{AF}} = 1.$$

Theo định lí Menelaus đảo, ta có ba điểm $A, H, I'$ thẳng hàng, hay $\widehat{I'AM} = \widehat{HAM}$. Do tính chất đối xứng $\widehat{I'AM} = \widehat{IAM}$ nên $\widehat{HAM} = \widehat{IAM}$ (đpcm).

*Nhận xét.* Khi $M \equiv K$ thì định lí 4 trở thành định lí 3 (phần b). Gọi $(O)$ là đường tròn ngoại tiếp tam giác $ABC$. Gọi $A'$ là trung điểm của $BC$. Đường thẳng $OA'$ cắt đường tròn $(O)$ tại điểm $D'$ sao cho $A, D'$ nằm khác phía đối với $BC$. Thế thì $AD'$ chính là phân giác của góc $A$. Gọi $N$ là trung điểm của $AD'$. Qua $I$, dựng đường thẳng $d \parallel ON$ cắt $AD'$ tại $S$. Gọi $I'$ là điểm trên $d$ sao cho $S$ là trung điểm của $II'$. Thế thì $\widehat{DAH} = \widehat{DAI} \Leftrightarrow A, H, I'$ thẳng hàng.

Từ đây, định lí 4 còn được phát biểu như sau: *Cho tam giác $ABC$ nội tiếp đường tròn tâm $O$. Gọi $A'$ là trung điểm của $BC$. Đường thẳng $OA'$ cắt đường tròn $(O)$ tại điểm $D'$ sao cho $A, D'$ nằm khác phía đối với $BC$. Trên đường thẳng $AD'$ lấy điểm $D$ bất kì. Biết rằng $AD, BE, CF$ đồng quy tại $K$ với $BE, CF$ là các cevian của tam giác $ABC$. Gọi $M$ là điểm thuộc $AD$ ($M$ khác $A, D$ và giao điểm của $AD$ với $BC$). Gọi $H = DF \cap BM; I = DE \cap CM$. Gọi $N$ là trung điểm của $AD'$. Qua $I$ dựng đường thẳng $d \parallel ON$ cắt $AD'$ tại $S$. Gọi $I'$ là điểm trên $d$ sao cho $S$ là trung điểm của $II'$. Khi đó $A, H, I'$ thẳng hàng (h.4).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/454/figures/fig-08-h4.svg' | relative_url }}" alt="Hình 4 — Phát biểu tương đương Định lí 4">
  <figcaption>Hình 4</figcaption>
</figure>

Đem chiếu song song mặt phẳng chứa hình vẽ xuống mặt phẳng không song song với nó sao cho qua phép chiếu song song, đường tròn biến thành elip. Từ phát biểu tương đương của định lí 4 ta đã chứng minh được lí tổng quát của định lí 4 sau:

**Định lí 5 (Định lí ấu trùng con bướm tổng quát 3).** *Cho tam giác $ABC$ nội tiếp elip tâm $O$. Gọi $A'$ là trung điểm của $BC$. Đường thẳng $OA'$ cắt elip tại điểm $D'$ sao cho $A, D'$ nằm khác phía đối với $BC$. Trên đường thẳng $AD'$ lấy điểm $D$ bất kì. Biết $AD, BE, CF$ đồng quy tại $K$ với $BE, CF$ là các cevian của tam giác $ABC$. Gọi $M$ là điểm thuộc $AD$ ($M$ khác $A, D$ và giao của $AD$ với $BC$). Gọi $H = DF \cap BM; I = DE \cap CM$. Gọi $N$ là trung điểm của $AD'$. Qua $I$ dựng đường thẳng $d \parallel ON$ cắt $AD'$ tại $S$. Gọi $I'$ là điểm trên $d$ sao cho $S$ là trung điểm của $II'$. Khi đó ba điểm $A, H, I'$ thẳng hàng (h.5).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/454/figures/fig-08-h5.svg' | relative_url }}" alt="Hình 5 — Định lí 5 (Elip ngoại tiếp)">
  <figcaption>Hình 5</figcaption>
</figure>

Một câu hỏi được đặt ra là có thể mở rộng định lí 4 đối với đường tròn nội tiếp tam giác thành định lí tổng quát đối với elip nội tiếp tam giác được không? Trước tiên, chúng ta phát biểu định lí tương đương với định lí 4 dưới dạng:

*Cho tam giác $ABC$ ngoại tiếp đường tròn tâm $O$. Gọi các tiếp điểm của $AC, AB$ với đường tròn $(O)$ là $B', C'$. Trên đường thẳng $AO$ lấy điểm $D$ bất kì. Biết $AD, BE, CF$ đồng quy tại $K$ với $BE, CF$ là các cevian của tam giác $ABC$. Gọi $M$ là điểm thuộc $AD$ ($M$ khác $A, D$ và giao của $AD$ với $BC$). Gọi $H = DF \cap BM; I = DE \cap CM$. Qua $I$ dựng đường thẳng $d$ song song với $B'C'$ cắt $AO$ tại $S$. Gọi $I'$ là điểm trên $d$ sao cho $S$ là trung điểm của $II'$. Khi đó ba điểm $A, H, I'$ thẳng hàng.*

Cũng làm tương tự như định lí 5 trên, ta được định lí tổng quát sau:

**Định lí 6 (Định lí ấu trùng con bướm tổng quát 4).** *Cho tam giác $ABC$ ngoại tiếp elip tâm $O$. Gọi các tiếp điểm của $AC, AB$ với elip $(O)$ là $B', C'$. Trên đường thẳng $AO$ lấy điểm $D$ bất kì. Biết $AD, BE, CF$ đồng quy tại $K$ với $BE, CF$ là các cevian của tam giác $ABC$. Gọi $M$ là điểm thuộc $AD$ ($M$ khác $A, D$ và giao của $AD$ với $BC$). Gọi $H = DF \cap BM; I = DE \cap CM$. Qua $I$ dựng đường thẳng $d \parallel B'C'$ cắt $AO$ tại $S$. Gọi $I'$ là điểm trên $d$ sao cho $S$ là trung điểm của $II'$. Khi đó ba điểm $A, H, I'$ thẳng hàng (h.6).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/454/figures/fig-08-h6.svg' | relative_url }}" alt="Hình 6 — Định lí 6 (Elip nội tiếp)">
  <figcaption>Hình 6</figcaption>
</figure>

*Nhận xét.*  
a) Khi elip biến thành đường tròn thì các định lí 5 và định lí 6 chính là định lí 4.  
b) Chúng ta biết rằng, mỗi tam giác đều nội tiếp đường tròn và đều ngoại tiếp đường tròn cho nên yếu tố đường tròn luôn song hành với bài toán đối với tam giác. Trong nhiều trường hợp nó là yếu tố "ẩn tàng". Vì vậy, chúng ta luôn phải nghĩ rằng bất cứ tam giác nào đều có đường tròn gắn liền với nó, hoặc là đường tròn ngoại tiếp, hoặc là đường tròn nội tiếp để từ đó có thể mở rộng bài toán đối với đường tròn thành bài toán đối với elip. Khi ta muốn mở rộng bài toán theo hướng này thì ta sẽ phải chuyển đổi những yếu tố Euclid như các góc bằng nhau, phân giác, vuông góc, ... thành các yếu tố là bất biến qua phép chiếu song song. Chẳng hạn như các yếu tố là đường thẳng song song, trung điểm của đoạn thẳng, tiếp điểm, thẳng hàng, đồng quy, cắt nhau, ...

Hy vọng bài viết đã mang đến cho các bạn những kết quả mới mẻ và bổ ích. Bài viết này cần trao đổi gì thêm? Mong được sự chia sẻ của các bạn.
