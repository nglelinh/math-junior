---
layout: thtt_article
title: "Từ một bài toán tính khoảng cách trong Sách giáo khoa Hình học 11"
slug: "04-tu-mot-bai-toan-tinh-khoang-cach-trong-sgk-hinh-hoc-11"
section: "Chuẩn bị thi vào đại học"
author: "Cao Thị Thanh Lê (GV THPT Ba Đình, Nga Sơn, Thanh Hóa)"
issue: 416
month: "02"
year: 2012
magazine_pages: "5–7, 31"
pages: "5–7, 31"
lang: vi
permalink: /thtt/416/04-tu-mot-bai-toan-tinh-khoang-cach-trong-sgk-hinh-hoc-11/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/photos/header-dh.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Trong SGK Hình học Nâng cao 11 có bài tập: *Cho tứ diện $OABC$ có ba cạnh $OA, OB, OC$ đôi một vuông góc. Khi đó hình chiếu $H$ của $O$ trên mặt phẳng $(ABC)$ là trực tâm tam giác $ABC$ và*

$$\frac{1}{OH^2} = \frac{1}{OA^2} + \frac{1}{OB^2} + \frac{1}{OC^2} \quad \text{(Bài 17 trang 103)}.$$

Trong bài viết này, chúng tôi xin phát biểu bài tập đó theo một cách khác để tạo ra các bài toán cơ bản mà vận dụng chúng có thể giải quyết được nhiều bài toán tính khoảng cách trong không gian. Việc chứng minh các bài toán này đơn giản xin dành cho bạn đọc.

## I. Các bài toán

**Bài toán 1.** *Cho tứ diện $OABC$ có ba cạnh $OA, OB, OC$ đôi một vuông góc. Đặt $OA = a, OB = b, OC = c$. Khi đó khoảng cách $d$ từ $O$ đến mặt phẳng $(ABC)$ là khoảng cách từ $O$ đến $AK$ (với $K$ là hình chiếu của $O$ trên $BC$) và $\frac{1}{d^2} = \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}$* (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/figures/fig-04-h1.svg' | relative_url }}" alt="Hình 1 — Tứ diện OABC">
  <figcaption>Hình 1</figcaption>
</figure>

Sau đây chúng tôi đưa ra bài toán khái quát của Bài toán 1 bằng cách thay giả thiết ba cạnh $OA, OB, OC$ đôi một vuông góc bằng giả thiết hai trong ba cặp cạnh đó vuông góc.

**Bài toán 2.** *Cho tứ diện $OABC$ có $OA$ vuông góc với mặt phẳng $(OBC)$. Khi đó khoảng cách từ $O$ đến mặt phẳng $(ABC)$ là khoảng cách từ $O$ đến $AK$ (với $K$ là hình chiếu của $O$ trên $BC$)* (h. 1).

Bằng cách đặc biệt hóa Bài toán 2 ta được nhiều bài toán. Bây giờ xét một trường hợp đặc biệt: tam giác $OBC$ vuông ở $C$.

**Bài toán 3.** *Cho tứ diện $OABC$ có $OA \perp (OBC)$, $OC \perp BC$. Khi đó khoảng cách từ $O$ đến mặt phẳng $(ABC)$ là khoảng cách từ $O$ đến $AC$* (h. 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/figures/fig-04-h2.svg' | relative_url }}" alt="Hình 2 — Tứ diện OABC có OC vuông góc BC">
  <figcaption>Hình 2</figcaption>
</figure>

## II. Các thí dụ

**Thí dụ 1.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SC \perp (ABCD)$, $SC = a\sqrt{2}$. Gọi $O = AC \cap BD$. Tính khoảng cách từ $O$ đến mặt phẳng $(SAB)$.*

### Cách 1 (h. 3)

**Phân tích.** Thay đổi tên gọi mặt phẳng đáy để tạo ra tứ diện vuông đỉnh $O$. Bằng cách lấy $I$ là trung điểm $SA$ thì $OI, OA, OB$ đôi một vuông góc. Khoảng cách từ $O$ đến mặt phẳng $(SAB)$ là khoảng cách từ $O$ đến mặt phẳng $(IAB)$ và được tính theo Bài toán 1.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/figures/fig-04-h3.svg' | relative_url }}" alt="Hình 3 — Thí dụ 1, Cách 1">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Gọi $I$ là trung điểm của $SA$ thì $OI$ là đường trung bình của tam giác $SCA$ nên $OI \parallel SC$ và $OI = \frac{1}{2}SC = \frac{a\sqrt{2}}{2}$. Từ đó $OI \perp (ABCD)$.

Gọi $d$ là khoảng cách từ $O$ đến $(SAB)$ thì $d$ cũng là khoảng cách từ $O$ đến $(IAB)$. Vì tứ diện $OIAB$ có $OA, OB, OI$ đôi một vuông góc nên theo Bài toán 1, ta có

$$\frac{1}{d^2} = \frac{1}{OI^2} + \frac{1}{OA^2} + \frac{1}{OB^2} = \frac{2}{a^2} + \frac{2}{a^2} + \frac{2}{a^2} = \frac{6}{a^2}.$$

Vậy $d = \frac{a\sqrt{6}}{6}$. $\blacksquare$

### Cách 2 (h. 4)

**Phân tích.** Quy khoảng cách từ $O$ đến mặt phẳng $(SAB)$ về khoảng cách từ $C$ đến mặt phẳng $(SAB)$, khoảng cách này được tính theo Bài toán 3.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/figures/fig-04-h4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 1, Cách 2">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Ta có $\frac{d(O; (SAB))}{d(C; (SAB))} = \frac{OA}{CA} = \frac{1}{2}$.

Vì $AB \perp SC, AB \perp CB$ nên $AB \perp (SBC)$. Do đó $(SAB) \perp (SBC)$.

Hạ $CL \perp SB$ ($L \in SB$) thì $CL \perp (SAB)$, suy ra $d(C; (SAB)) = CL$. Ta có

$$\frac{1}{CL^2} = \frac{1}{CS^2} + \frac{1}{CB^2} = \frac{1}{2a^2} + \frac{1}{a^2} = \frac{3}{2a^2}.$$

Suy ra $CL = \frac{a\sqrt{6}}{3} \Rightarrow d(O; (SAB)) = \frac{a\sqrt{6}}{6}$. $\blacksquare$

**Thí dụ 2.** *Cho hình chóp $S.ABC$ có đáy $ABC$ là tam giác vuông cân tại $B$, $AB = BC = 2a$. Hai mặt phẳng $(SAB)$ và $(SAC)$ cùng vuông góc với mặt phẳng $(ABC)$. Gọi $M$ là trung điểm của $AB$; mặt phẳng qua $SM$ và song song với $BC$, cắt $AC$ tại $N$. Biết góc giữa hai mặt phẳng $(SBC)$ và $(ABC)$ bằng $60^\circ$. Tính khoảng cách giữa hai đường thẳng $AB$ và $SN$ theo $a$.* *(Trích Câu IV đề thi Đại học khối A năm 2011)*

**Phân tích.** Để tính khoảng cách giữa hai đường thẳng $AB$ và $SN$ ta sẽ quy về tính khoảng cách giữa đường thẳng và mặt phẳng song song bằng cách trong $\text{mp}(ABC)$ kẻ đường thẳng $\Delta$ đi qua $N$ và song song với $AB$.

Khi đó $d(AB; SN) = d(AB; \text{mp}(S, \Delta)) = d(A; \text{mp}(S, \Delta))$. Vì $SA \perp (ABC)$ (hay $\text{mp}(A, \Delta)$) nên theo cách xác định của Bài toán 2, hạ $AQ \perp \Delta$ ($Q \in \Delta$), $AH \perp SQ$ ($H \in SQ$) thì $d(AB; SN) = d(A; \text{mp}(S, \Delta)) = AH$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/figures/fig-04-h5.svg' | relative_url }}" alt="Hình 5 — Thí dụ 2">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải** (h. 5). Từ giả thiết ta có $SA \perp \text{mp}(ABC)$. Mà $AB \perp BC$ nên $SB \perp BC$, góc giữa hai mặt phẳng $(SBC)$ và $(ABC)$ là $\widehat{SBA} \Rightarrow \widehat{SBA} = 60^\circ \Rightarrow SA = AB\tan 60^\circ = 2a\sqrt{3}$.

Suy ra $MN \parallel BC$, nên $N$ là trung điểm của $AC$.

Gọi $\Delta$ là đường thẳng đi qua $N$ và song song với $AB$. Hạ $AQ \perp \Delta$ ($Q \in \Delta$). Ta có $AB \parallel (SQN) \Rightarrow d(AB; SN) = d(AB; (SQN)) = d(A; (SQN))$.

Hạ $AH \perp SQ$ ($H \in SQ$). Vì $QN \perp AQ$, $QN \perp SA$ nên $QN \perp (SAQ) \Rightarrow (SQN) \perp (SAQ) \Rightarrow AH \perp (SQN)$. Do đó $d(AB; SN) = AH$.

Vì $AQ = MN = \frac{1}{2}BC = a$ nên

$$\frac{1}{AH^2} = \frac{1}{SA^2} + \frac{1}{AQ^2} = \frac{13}{12a^2}.$$

Vậy $d(AB; SN) = AH = \frac{2a\sqrt{39}}{13}$. $\blacksquare$

**Thí dụ 3.** *Cho lăng trụ đứng $ABC.A'B'C'$ có đáy $ABC$ là tam giác vuông, $AB = BC = a$, cạnh bên $AA' = a\sqrt{2}$. Gọi $M$ là trung điểm của $BC$. Tính khoảng cách giữa hai đường thẳng $AM$ và $B'C$.* *(Trích Câu V.b.2 đề thi Đại học khối D năm 2008)*

**Lời giải.** Từ giả thiết suy ra tam giác $ABC$ vuông ở $B$.

- **Cách 1** (h. 6). Gọi $N$ là trung điểm của $BB'$ thì $MN$ là đường trung bình của tam giác $BCB'$. Từ đó $MN \parallel CB' \Rightarrow CB' \parallel (AMN) \Rightarrow d(AM; B'C) = d(B'C; (AMN)) = d(B'; (AMN))$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/figures/fig-04-h6.svg' | relative_url }}" alt="Hình 6 — Thí dụ 3, Cách 1">
  <figcaption>Hình 6</figcaption>
</figure>

Mặt khác $\frac{d(B'; (AMN))}{d(B; (AMN))} = \frac{B'N}{BN} = 1$, nên $d(AM; B'C) = d(B; (AMN))$.

Vì tứ diện $BAMN$ có $BA, BM, BN$ đôi một vuông góc nên theo Bài toán 1 ta có

$$\frac{1}{d^2} = \frac{1}{BA^2} + \frac{1}{BM^2} + \frac{1}{BN^2} = \frac{7}{a^2} \Rightarrow d = \frac{a\sqrt{7}}{7}.$$

- **Cách 2** (h. 7). Gọi $N$ là trung điểm của $B'C$ thì $MN \parallel BB' \Rightarrow MN \perp (ABC)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/figures/fig-04-h7.svg' | relative_url }}" alt="Hình 7 — Thí dụ 3, Cách 2">
  <figcaption>Hình 7</figcaption>
</figure>

Vẽ hình bình hành $AMCD$ ta có $AM \parallel CD \Rightarrow AM \parallel (CDB')$.

Suy ra $d(AM; B'C) = d(AM; (CDB')) = d(M; (CDB')) = d(M; (CDN))$.

Vì $DM \parallel AB$ và $AB \perp BC$ nên $DM \perp BC$. Tứ diện $MDCN$ có $MD, MC, MN$ đôi một vuông góc. Theo Bài toán 1 ta có

$$\frac{1}{(d(M; (CND)))^2} = \frac{1}{MD^2} + \frac{1}{MC^2} + \frac{1}{MN^2} = \frac{7}{a^2}.$$

Suy ra $d = \frac{a\sqrt{7}}{7}$. $\blacksquare$

**Thí dụ 4.** *Cho hình chóp $S.ABCD$ có đáy là hình thang vuông ở $A$ và $B$, $AB = BC = a$, $AD = 2a$. Cạnh bên $SA$ vuông góc với đáy, $SA = a\sqrt{2}$. Gọi $H$ là hình chiếu vuông góc của $A$ trên $SB$. Chứng minh rằng tam giác $SCD$ vuông và tính (theo $a$) khoảng cách từ $H$ đến mặt phẳng $(SCD)$.* *(Câu V.b.2 đề thi Đại học khối D năm 2007)*

**Lời giải.** Trong tam giác $SAB$ vuông tại $A$, đường cao $AH$ có $SH \cdot SB = SA^2$

$$\Rightarrow \frac{SH}{SB} = \frac{SA^2}{SB^2} = \frac{SA^2}{SA^2 + AB^2} = \frac{2a^2}{2a^2 + a^2} = \frac{2}{3}$$

$$\Rightarrow \frac{d(H; (SCD))}{d(B; (SCD))} = \frac{HS}{BS} = \frac{2}{3}.$$

- **Cách 1** (h. 8). Gọi $F$ là trung điểm của $AD$. Vì $AD = 2BC$ nên $AF = DF = BC$. Do đó $AFCB, BFDC$ là các hình bình hành, suy ra $CF = AB = a$, $BF \parallel CD$, $CF \parallel AB \Rightarrow CF \perp AD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/figures/fig-04-h8.svg' | relative_url }}" alt="Hình 8 — Thí dụ 4, Cách 1">
  <figcaption>Hình 8</figcaption>
</figure>

Vì $CF = AF = DF = a$ nên tam giác $ACD$ vuông tại $C \Rightarrow AC \perp CD$. Mặt khác $AC$ là hình chiếu của $SC$ trên $\text{mp}(ABCD)$ nên $CD \perp SC$ hay tam giác $SCD$ vuông tại $C$.

Ta có $BF \parallel (SCD) \Rightarrow d(B; (SCD)) = d(F; (SCD)) \Rightarrow d(H; (SCD)) = \frac{2}{3}d(F; (SCD))$.

Lại có $CF \perp AD$ nên $CF \perp (FSD)$. Do đó theo Bài toán 2, hạ $FK \perp SD$, $FI \perp CK$ thì $FI$ là khoảng cách từ $F$ đến $(SCD)$ và

$$\frac{1}{FI^2} = \frac{1}{FC^2} + \frac{1}{FK^2}.$$

Ta có $SD = \sqrt{SA^2 + AD^2} = a\sqrt{6}$. Từ $\triangle SAD \backsim \triangle FKD$ suy ra $\frac{FK}{SA} = \frac{FD}{SD} \Rightarrow FK = \frac{SA \cdot FD}{SD} = \frac{a}{\sqrt{3}}$.

Do đó $\frac{1}{FI^2} = \frac{1}{a^2} + \frac{3}{a^2} = \frac{4}{a^2} \Rightarrow FI = \frac{a}{2}$.

Vậy $d(H; (SCD)) = \frac{2}{3}FI = \frac{a}{3}$. $\blacksquare$

- **Cách 2** (h. 9). Gọi $E = AB \cap CD$. Vì $BC \parallel AD$ nên $\frac{EB}{EA} = \frac{BC}{AD} = \frac{1}{2} \Rightarrow EB = AB = a = BC$. Do đó tam giác $ACE$ vuông tại $C$ hay $AC \perp CD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/figures/fig-04-h9.svg' | relative_url }}" alt="Hình 9 — Thí dụ 4, Cách 2">
  <figcaption>Hình 9</figcaption>
</figure>

Mặt khác $AC$ là hình chiếu của $SC$ trên $\text{mp}(ABCD)$ nên $SC \perp CD$. Vậy tam giác $SCD$ vuông tại $C$.

Vì $\frac{d(B; (SCD))}{d(A; (SCD))} = \frac{BE}{AE} = \frac{1}{2}$ nên $d(H; (SCD)) = \frac{1}{3}d(A; (SCD))$.

Tứ diện $ASCD$ có $SA \perp (ACD)$ và $AC \perp CD$ nên theo Bài toán 3 ta có $d(A; (SCD)) = AK$ (trong đó $K$ là hình chiếu của $A$ trên $SC$) và

$$\frac{1}{AK^2} = \frac{1}{SA^2} + \frac{1}{AC^2} = \frac{1}{a^2} \Rightarrow AK = a.$$

Vậy $d(H; (SCD)) = \frac{AK}{3} = \frac{a}{3}$. $\blacksquare$

## III. Bài tập tự luyện

1. Cho hình chóp $S.ABCD$ có đáy $ABCD$ là nửa lục giác đều nội tiếp đường tròn đường kính $AD = 2a$. Các mặt phẳng $(SAB)$, $(SAD)$ vuông góc với đáy; $SC$ tạo với đáy một góc $45^\circ$. Tính khoảng cách giữa $AD$ và mặt phẳng $(SBC)$.
2. Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB = 2a$, $BC = 2a$, $AA' = a$. Lấy điểm $M$ trên cạnh $AD$ sao cho $AM = 3MD$. Tính khoảng cách từ $M$ đến mặt phẳng $(AB'C)$.
3. Cho tứ diện đều $ABCD$ có cạnh bằng $a$. Gọi $M, N$ lần lượt là trung điểm của $BC$ và $CD$. Tính khoảng cách giữa hai đường thẳng $AM$ và $BN$.
4. Cho hình chóp $S.ABCD$ có đáy là hình thang, $AB \parallel CD$. Tam giác $ABC$ vuông tại $A$, $AB = a$, $BC = CD = 2a$, $SA = SB = SC = a\sqrt{2}$. Tính khoảng cách giữa hai đường thẳng $AB$ và $SC$.
5. Cho hình chóp $S.ABC$ có đáy $ABC$ là tam giác đều cạnh $a$ và cạnh bên $SA$ vuông góc mặt phẳng đáy $(ABC)$. Tính khoảng cách từ điểm $A$ tới mặt phẳng $(SBC)$ theo $a$, biết rằng $SA = \frac{a\sqrt{6}}{2}$.
6. Cho hình chóp $S.ABC$ có $SA$ vuông góc với mặt phẳng $(ABC)$; $\widehat{ABC} = 90^\circ$, $SA = AB = BC = a$. Tính khoảng cách giữa hai đường thẳng $AC$ và $SB$.
