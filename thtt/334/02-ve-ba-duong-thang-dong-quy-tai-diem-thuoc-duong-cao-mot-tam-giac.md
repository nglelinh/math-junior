---
layout: thtt_article
title: "Về ba đường thẳng đồng quy tại điểm thuộc đường cao một tam giác"
slug: "02-ve-ba-duong-thang-dong-quy-tai-diem-thuoc-duong-cao-mot-tam-giac"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Thu Dung"
issue: 334
month: "04"
year: 2005
magazine_pages: "1–2, tiếp tr. 25"
pages: "1–2, 25"
lang: vi
permalink: /thtt/334/02-ve-ba-duong-thang-dong-quy-tai-diem-thuoc-duong-cao-mot-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/334/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

*Nguyễn Thu Dung (SV Kinh tế 28E, ĐH Luật Hà Nội)*

Trong sách giáo khoa Toán lớp 7 đã nêu tính chất ba đường cao của một tam giác đồng quy tại một điểm. Ta thử xét vấn đề rộng hơn: *Ba đường thẳng đi qua ba đỉnh của một tam giác, trong đó có một đường cao, mà đồng quy thì có tính chất gì?* Từ đó vận dụng vào các bài toán liên quan đến đường cao của tam giác.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/334/figures/thcs-hinh-1-2.svg' | relative_url }}" alt="Hình 1 và Hình 2 — Bài toán 1 và 2">
  <figcaption>Hình 1 (điểm $M$ nằm trong $\triangle ABC$) và Hình 2 (điểm $M$ nằm ngoài $\triangle ABC$)</figcaption>
</figure>

### Bài toán 1

*Cho tam giác $ABC$. Lấy điểm $M$ không thuộc các đường thẳng $AB, BC, CA$ sao cho các cặp đường thẳng $AM$ và $BC$, $BM$ và $CA$, $CM$ và $AB$ cắt nhau tại $D, E, F$ theo thứ tự. Đường thẳng qua $M$ song song với $BC$ cắt các đường thẳng $DE$ và $DF$ lần lượt tại $K$ và $H$. Chứng minh rằng $DM$ là trung tuyến của tam giác $DKH$.*

**Chứng minh.** Đường thẳng qua $M$ song song với $BC$ cắt $AB, AC$ lần lượt tại $P, Q$ (h. 1, h. 2). Sử dụng định lí Ta-lét ta có:

$$\frac{MP}{MQ} = \frac{BD}{DC}, \qquad \frac{MQ}{MK} = \frac{BC}{BD}, \qquad \frac{MH}{MP} = \frac{DC}{BC}.$$

Nhân theo từng vế ba đẳng thức trên được:

$$\frac{MP}{MQ}\cdot\frac{MQ}{MK}\cdot\frac{MH}{MP} = \frac{BD}{DC}\cdot\frac{BC}{BD}\cdot\frac{DC}{BC} = 1 \implies MH = MK.$$

Chú ý rằng hai điểm $H, K$ luôn nằm về hai phía đối với đường thẳng $AD$ nên $DM$ là trung tuyến của $\triangle DKH$. *(Bài toán T4/222 trên THTT số 226 tháng 4/1996 là trường hợp riêng khi $M$ nằm bên trong $\triangle ABC$.)*

### Bài toán 2

*Cho tam giác $ABC$ và điểm $M$ không thuộc các đường thẳng $AB, BC, CA$ sao cho $AM \cap BC = D$, $BM \cap CA = E$, $CM \cap AB = F$. Chứng minh rằng:*
- *a) Nếu $AD \perp BC$ thì $AD$ là phân giác trong hoặc phân giác ngoài của tam giác $DEF$.*
- *b) Đảo lại, nếu $AD$ là phân giác trong hoặc phân giác ngoài của tam giác $DEF$ thì $AD \perp BC$.*

**Chứng minh.** Theo Bài toán 1 đã có $MH = MK$.

a) Giả sử $AD \perp BC$ thì $AD \perp HK$, do đó $\triangle DKH$ là tam giác cân tại $D$. Nếu đường thẳng $AD$ cắt đoạn thẳng $EF$ (h. 1, h. 3) thì $AD$ là phân giác trong của $\triangle DEF$. Nếu đường thẳng $AD$ không cắt đoạn thẳng $EF$ (h. 2, h. 5) thì $AD$ là phân giác ngoài của $\triangle DEF$.

b) Nếu $AD$ là phân giác trong hoặc phân giác ngoài của $\triangle DEF$, đồng thời $MH = MK$, thì $\triangle DKH$ cân tại $D$, suy ra $AD \perp MH$. Mà $MH \parallel BC$ nên $AD \perp BC$.

### Bài toán 3

*Cho tam giác $ABC$. Các đường cao $AD, BE, CF$ đồng quy tại $M$. Chứng minh rằng:*
- *a) Nếu $\triangle ABC$ có ba góc nhọn thì $M$ là tâm đường tròn nội tiếp $\triangle DEF$.*
- *b) Nếu $\triangle ABC$ có góc $B$ tù thì điểm $B$ là tâm đường tròn nội tiếp $\triangle AMC$ (và $\triangle DEF$ có $M$ là tâm bàng tiếp).*

**Chứng minh.**
a) Nếu $\triangle ABC$ nhọn thì $M$ nằm trong $\triangle ABC$ (h. 1). Theo BT 2 thì $DA, EB, FC$ là các phân giác trong của $\triangle DEF$ nên $M$ là tâm đường tròn nội tiếp $\triangle DEF$.
b) Nếu $\widehat{B}$ tù thì $M$ nằm ngoài $\triangle ABC$ (h. 2). Tam giác $AMC$ nhọn có các đường cao $AF, ME, CD$ đồng quy tại $B$, nên theo phần a) điểm $B$ là tâm đường tròn nội tiếp $\triangle DEF$ ứng với tam giác nhọn $AMC$ (tức tam giác chân đường cao của $\triangle AMC$, chính là $\triangle DEF$; trong bản gốc ghi ngắn gọn theo vai trò trực tâm).

### Bài toán 4 (Mệnh đề đảo của BT 2a)

*Cho tam giác $ABC$ với đường cao $AD$ ($D \in BC$).*
- *a) Giả sử các tia $DE, DF$ nằm về hai phía của đường thẳng $AD$, cắt $AC, AB$ tại $E, F$ sao cho $\widehat{ADE} = \widehat{ADF}$. Chứng minh rằng $AD, BE, CF$ đồng quy.*
- *b) Giả sử các tia $DE, DF$ nằm về một phía của đường thẳng $AD$, cắt $AC, AB$ tại $E, F$ sao cho $\widehat{ADE} + \widehat{ADF} = 180^\circ$. Chứng minh rằng $AD, BE, CF$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/334/figures/thcs-hinh-3-4.svg' | relative_url }}" alt="Hình 3 và Hình 4 — Bài toán 4 và Bài toán 5">
  <figcaption>Hình 3 (Bài toán 4) và Hình 4 (Bài toán 5)</figcaption>
</figure>

**Chứng minh.** a) Giả sử tia $BE$ cắt tia $DA$ tại $M$ (h. 1, h. 3), tia $CM$ cắt tia $BA$ tại $F'$. Theo BT 2a thì $DA$ là phân giác trong của $\triangle DEF'$ nên $\widehat{ADF'} = \widehat{ADE}$. Theo giả thiết $\widehat{ADE} = \widehat{ADF}$, suy ra $\widehat{ADF'} = \widehat{ADF}$, do đó $F \equiv F'$, nghĩa là $AD, BE, CF$ đồng quy. Phần b) chứng minh tương tự (h. 2).

### Bài toán 5

*Cho tam giác $ABC$ với đường cao $AD$. Đường phân giác trong (hoặc phân giác ngoài) của góc $BAC$ cắt đường thẳng $BC$ tại $I$. Gọi $E$ và $F$ lần lượt là chân các đường vuông góc hạ từ $I$ đến $AC$ và $AB$. Chứng minh rằng $AD, BE, CF$ đồng quy.*

**Chứng minh.** Xét $AI$ là đường phân giác trong của $\triangle ABC$ (h. 4; trường hợp phân giác ngoài tương tự). Từ đó $\widehat{AIE} = \widehat{AIF}$. Chú ý các điểm $A, I, D, E, F$ cùng nằm trên đường tròn đường kính $AI$. Vì vậy:

$$\widehat{ADF} = \widehat{AIF} = \widehat{AIE} = \widehat{ADE}.$$

Theo Bài toán 4 thì $AD, BE, CF$ đồng quy.

### Bài toán 6

*Từ một điểm $A$ nằm ngoài đường tròn tâm $I$ kẻ các tiếp tuyến $AE$ và $AF$ tới đường tròn đó ($E, F$ là tiếp điểm). Một đường thẳng qua $I$ cắt các đường thẳng $AF, AE$ lần lượt ở $B$ và $C$ ($B, C$ khác $A, E, F$). Gọi $O$ là tâm đường tròn ngoại tiếp tam giác $ABC$. Đường thẳng $AO$ cắt các đường thẳng $IE$ và $IF$ lần lượt ở $Q$ và $N$. Các cặp đường thẳng $IE$ và $CN$, $IF$ và $BQ$, $BE$ và $CF$ cắt nhau tại $S, P, M$ theo thứ tự. Chứng minh rằng các điểm $A, S, P, M$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/334/figures/thcs-hinh-5.svg' | relative_url }}" alt="Hình 5 — Bài toán 6">
  <figcaption>Hình 5 — Minh họa Bài toán 6</figcaption>
</figure>

**Chứng minh.**
- Theo Bài toán 5 có $AI$ là phân giác ngoài của $\triangle ABC$ và $IE \perp AC, IF \perp AB$ nên $BE, CF$ cắt nhau tại điểm $M$ nằm trên đường cao $AD$ của $\triangle ABC$.
- Ta chứng minh $P \in AD$. Kẻ $OK \perp AC$ tại $K$ (giả sử $O$ nằm trong $\triangle ABC$, trường hợp $O$ nằm ngoài tương tự). Ta có $\widehat{ABC} = \widehat{AOK} = \widehat{AQI}$ nên tứ giác $ABIQ$ nội tiếp được. Từ đó $\widehat{ABQ} = \widehat{AIQ}$, mà $\widehat{BAI} = \widehat{EAI}$ suy ra $AI \perp BQ$, nghĩa là $P$ là trực tâm của $\triangle ABI$ nên $P \in AD$.
- Chứng minh tương tự, $S$ là trực tâm của $\triangle ACI$ nên $S \in AD$.

Vậy $A, D, P, M, S$ thẳng hàng.
