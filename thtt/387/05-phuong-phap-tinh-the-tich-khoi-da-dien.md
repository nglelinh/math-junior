---
layout: thtt_article
title: "Phương pháp tính thể tích khối đa diện"
slug: "05-phuong-phap-tinh-the-tich-khoi-da-dien"
section: "Chuẩn bị thi vào đại học"
author: "Nguyễn Minh Nhiên (GV THPT Quế Võ số 1, Quế Võ, Bắc Ninh)"
issue: 387
month: "09"
year: 2009
magazine_pages: "7–10"
pages: "7–10"
lang: vi
permalink: /thtt/387/05-phuong-phap-tinh-the-tich-khoi-da-dien/
---

*LTS: Bắt đầu từ số 387, tháng 9.2009 đến số 396, tháng 6.2010 THTT sẽ lần lượt đăng các chuyên đề toán cho chuyên mục Chuẩn bị thi tốt nghiệp THPT và thi vào Đại học do các thầy cô giáo có kinh nghiệm biên soạn. Tập hợp các chuyên đề đó các bạn sẽ được một tài liệu bổ ích, có hệ thống về các dạng toán thi vào Đại học và Cao đẳng. Xin giới thiệu chuyên đề thứ nhất với các bạn đọc.*

Bài hình học không gian trong các đề thi thường được coi là câu khó đối với nhiều bạn học sinh. Nhằm giúp các bạn ôn thi tốt chúng tôi xin giới thiệu một số phương pháp tính thể tích khối đa diện thông dụng.

## I. Phương pháp 1. Tính trực tiếp

Hai yếu tố quan trọng để tính thể tích khối đa diện là chiều cao và diện tích đáy. Trong quá trình tính cần lưu ý:

- Các hệ thức lượng trong tam giác, đặc biệt là hệ thức lượng trong tam giác vuông.
- Với khối chóp cần chính xác hóa vị trí chân đường cao của hình chóp, cụ thể:
  - Hình chóp có các cạnh bên bằng nhau (hoặc hợp đáy những góc bằng nhau) thì chân đường cao là tâm đường tròn ngoại tiếp đáy.
  - Hình chóp có các mặt bên tạo với đáy những góc bằng nhau thì chân đường cao là tâm đường tròn nội tiếp đáy.
  - Hình chóp có một mặt bên vuông góc với đáy thì chân đường cao nằm trên giao tuyến của mặt đó với đáy.
  - Hình chóp có hai mặt bên kề nhau cùng vuông góc với đáy thì đường cao của nó là giao tuyến của hai mặt đó.
- Với khối lăng trụ có thể tính thể tích theo các hướng trên, hoặc chia nhỏ thành nhiều khối chóp đơn giản để tính.
- Với khối đa diện phức tạp, để tính thể tích ta thường chia nhỏ nó thành nhiều khối chóp đơn giản để tính.

### ★ Thí dụ 1

*Cho hình chóp $S.ABCD$, đáy $ABCD$ là hình thang vuông tại $A$ và $D$; $AB = AD = 2a$, $CD = a$. Góc giữa hai mặt phẳng $(SBC)$ và $(ABCD)$ bằng $60^\circ$. Gọi $I$ là trung điểm của $AD$. Biết hai mặt phẳng $(SBI)$ và $(SCI)$ cùng vuông góc với mặt phẳng $(ABCD)$. Tính thể tích hình chóp $S.ABCD$.* *(Đề TSĐH khối A năm 2009)*

**Hướng dẫn giải (Hình 1).** Gọi $H$ là hình chiếu của $I$ trên $BC$. Từ giả thiết suy ra $SI$ vuông góc với mặt phẳng đáy. Tính được

$$IC = a\sqrt{2}, \quad IB = BC = a\sqrt{5}, \quad S_{ABCD} = \frac{1}{2}AD \cdot (AB + CD) = 3a^2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/05-hinh-1.svg' | relative_url }}" alt="Hình 1 — Hình chóp S.ABCD với SI vuông góc đáy và IH vuông góc BC">
  <figcaption>Hình 1</figcaption>
</figure>

Ta có

$$\frac{1}{2}IH \cdot BC = S_{IBC} = S_{ABCD} - S_{ABI} - S_{CDI} = 3a^2 - a^2 - \frac{a^2}{2} = \frac{3a^2}{2}.$$

Nên $IH = \dfrac{2S_{IBC}}{BC} = \dfrac{3\sqrt{5}}{5}a$ *(từ đó $SI = IH \tan 60^\circ = \dfrac{3\sqrt{15}}{5}a$)*. Từ đó

$$V_{S.ABCD} = \frac{3\sqrt{15}}{5}a^3 \text{ (đvtt).} \quad \square$$

### ★ Thí dụ 2

*Cho hình lăng trụ tam giác $ABC.A'B'C'$ có $BB' = a$. Góc giữa đường thẳng $BB'$ và mặt phẳng $(ABC)$ bằng $60^\circ$; tam giác $ABC$ vuông tại $C$ và $\widehat{BAC} = 60^\circ$. Hình chiếu vuông góc của điểm $B'$ lên mặt phẳng $(ABC)$ trùng với trọng tâm của tam giác $ABC$. Tính thể tích khối tứ diện $A'ABC$ theo $a$.* *(Đề TSĐH khối B năm 2009)*

**Hướng dẫn giải (Hình 2).** Gọi $M$ là trung điểm của $AC$, $H$ là trọng tâm tam giác $ABC$. Tính được

$$BH = \frac{a}{2} \Rightarrow BM = \frac{3}{4}a, \qquad B'H = \frac{a\sqrt{3}}{2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/05-hinh-2.svg' | relative_url }}" alt="Hình 2 — Hình lăng trụ ABC.A'B'C' với B'H vuông góc đáy tại trọng tâm H">
  <figcaption>Hình 2</figcaption>
</figure>

Đặt $BC = x$ thì $CM = \dfrac{1}{2}AC = \dfrac{1}{2} \cdot \dfrac{BC}{\tan\widehat{BAC}} = \dfrac{x}{2\sqrt{3}}$. Ta có

$$BM^2 = BC^2 + CM^2 \iff \frac{9}{16}a^2 = x^2 + \frac{x^2}{12} \Rightarrow x^2 = \frac{27}{52}a^2.$$

Suy ra $S_{ABC} = \dfrac{1}{2}BC \cdot AC = \dfrac{x^2}{2\sqrt{3}} = \dfrac{9\sqrt{3}}{104}a^2$. Do đó

$$V_{A'ABC} = V_{B'ABC} = \frac{1}{3}B'H \cdot S_{ABC} = \frac{9a^3}{208} \text{ (đvtt).} \quad \square$$

### ★ Thí dụ 3

*Cho hình chóp $S.ABC$ có $\triangle ABC$ vuông tại $C$, $AC = a$, $AB = 2a$, $SA$ vuông góc với đáy. Góc giữa mặt phẳng $(SAB)$ và mặt phẳng $(SBC)$ bằng $60^\circ$. Gọi $H, K$ lần lượt là hình chiếu của $A$ lên $SB$ và $SC$. Chứng minh rằng $AK \perp HK$ và tính thể tích hình chóp $S.ABC$.*

**Hướng dẫn giải (Hình 3).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/05-hinh-3.svg' | relative_url }}" alt="Hình 3 — Hình chóp S.ABC có SA vuông góc đáy, H trên SB và K trên SC">
  <figcaption>Hình 3</figcaption>
</figure>

- Ta có $SA \perp BC, AC \perp BC \Rightarrow BC \perp (SAC) \Rightarrow BC \perp AK$. Mà $AK \perp SC$ nên $AK \perp (SBC) \Rightarrow AK \perp HK$.
- Dễ dàng tính được $S_{ABC} = \dfrac{a^2\sqrt{3}}{2}$ (đvdt). Trong tam giác vuông $AKH$, $AK = AH \sin 60^\circ = \dfrac{\sqrt{3}}{2}AH$. Các tam giác $SAB, SAC$ vuông tại $A$ nên

$$\frac{1}{AH^2} = \frac{1}{SA^2} + \frac{1}{AB^2} = \frac{1}{SA^2} + \frac{1}{4a^2}, \qquad (1)$$

$$\frac{1}{AK^2} = \frac{1}{SA^2} + \frac{1}{AC^2} \Rightarrow \frac{4}{3AH^2} = \frac{1}{SA^2} + \frac{1}{a^2} \Rightarrow \frac{1}{AH^2} = \frac{3}{4SA^2} + \frac{3}{4a^2}. \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $\dfrac{1}{4SA^2} = \dfrac{1}{2a^2}$, suy ra $SA = \dfrac{a\sqrt{2}}{2}$. Vậy $V_{S.ABC} = \dfrac{a^3\sqrt{6}}{12}$ (đvtt). $\square$

### ★ Thí dụ 4

*Cho lăng trụ đều $ABC.A'B'C'$ có cạnh đáy bằng $a$, khoảng cách từ tâm $O$ của tam giác $ABC$ đến mặt phẳng $(A'BC)$ bằng $\dfrac{a}{6}$. Tính thể tích hình lăng trụ đều đó.*

**Hướng dẫn giải (Hình 4).** Gọi $M$ là trung điểm của $BC$, $H$ là hình chiếu của $O$ lên $A'M$. Có $AM \perp BC$, $AA' \perp BC \Rightarrow BC \perp (AA'M) \Rightarrow BC \perp OH$. Do đó

$$OH \perp (A'BC) \Rightarrow d(O, (A'BC)) = OH = \frac{a}{6}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/05-hinh-4.svg' | relative_url }}" alt="Hình 4 — Lăng trụ đều ABC.A'B'C' với trung điểm M của BC, tâm O và đường cao OH lên A'M">
  <figcaption>Hình 4</figcaption>
</figure>

Đặt $AA' = x$, ta có $\triangle MOH \sim \triangle MA'A$ nên

$$\frac{OH}{AA'} = \frac{MO}{MA'} \Rightarrow \frac{\frac{a}{6}}{x} = \frac{\frac{a\sqrt{3}}{6}}{\sqrt{x^2 + \frac{3}{4}a^2}} \Rightarrow x = \frac{\sqrt{6}}{4}a.$$

Suy ra $V_{ABC.A'B'C'} = AA' \cdot S_{ABC} = \dfrac{3\sqrt{2}}{16}a^3$ (đvtt). $\square$

## II. Phương pháp 2. Sử dụng tỉ số diện tích, tỉ số thể tích

- **Về tỉ số diện tích.** Cho $\triangle ABC$, $B' \in AB$, $C' \in AC$ (Hình 5). Khi đó

$$\frac{S_{B'BC}}{S_{ABC}} = \frac{B'B}{AB}; \qquad \frac{S_{AB'C'}}{S_{ABC}} = \frac{AB'}{AB} \cdot \frac{AC'}{AC}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/05-hinh-5.svg' | relative_url }}" alt="Hình 5 — Tỉ số diện tích trong tam giác ABC với B' trên AB và C' trên AC">
  <figcaption>Hình 5</figcaption>
</figure>

- **Về tỉ số thể tích.** Cho hình chóp $S.ABC$ với $A' \in SA$, $B' \in SB$, $C' \in SC$ (Hình 6). Khi đó

$$\frac{V_{A'ABC}}{V_{SABC}} = \frac{A'A}{SA}; \qquad (1)$$

$$\frac{V_{SA'B'C'}}{V_{SABC}} = \frac{SA'}{SA} \cdot \frac{SB'}{SB} \cdot \frac{SC'}{SC}.$$

*Lưu ý.* Công thức $(1)$ có thể mở rộng cho hình chóp đa giác.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/05-hinh-6.svg' | relative_url }}" alt="Hình 6 — Tỉ số thể tích trong hình chóp S.ABC">
  <figcaption>Hình 6</figcaption>
</figure>

### ★ Thí dụ 5

*Cho hình lăng trụ đứng $ABC.A'B'C'$ có đáy $ABC$ là tam giác vuông tại $B$, $AB = a$, $AA' = 2a$, $A'C = 3a$. Gọi $M$ là trung điểm của đoạn thẳng $A'C'$, $I$ là giao điểm của $AM$ và $A'C$. Tính thể tích khối tứ diện $IABC$ theo $a$.* *(Đề TSĐH khối D năm 2009)*

**Hướng dẫn giải (Hình 7).** Tính được $AC = a\sqrt{5}$, $BC = 2a$. Vì $I$ là trọng tâm tam giác $AA'C'$ nên $IA = \dfrac{2}{3}AM$. Vậy $\dfrac{V_{I.ABC}}{V_{M.ABC}} = \dfrac{2}{3}$, suy ra

$$V_{I.ABC} = \frac{2}{3}V_{M.ABC} = \frac{2}{3}V_{A'.ABC} = \frac{2}{3} \cdot \frac{1}{6} \cdot a \cdot 2a \cdot 2a = \frac{4}{9}a^3 \text{ (đvtt).} \quad \square$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/05-hinh-7.svg' | relative_url }}" alt="Hình 7 — Lăng trụ đứng ABC.A'B'C' với trung điểm M của A'C' và giao điểm I">
  <figcaption>Hình 7</figcaption>
</figure>

### ★ Thí dụ 6

*Cho tứ diện $ABCD$ có $\widehat{ABC} = \widehat{BAD} = 90^\circ$, $\widehat{CAD} = 120^\circ$, $AB = a$, $AC = 2a$, $AD = 3a$. Tính thể tích tứ diện đó.*

**Hướng dẫn giải (Hình 8).** Lấy $M \in AC$, $N \in AD$ sao cho $AM = AN = a$. Ta có $BM = \dfrac{1}{2}AC = a$ *(với $\widehat{BAC} = 60^\circ$ khi $\widehat{ABC} = 90^\circ$)*, $BN = a\sqrt{2}$,

$$MN^2 = AM^2 + AN^2 - 2AM \cdot AN \cos\widehat{MAN} = 3a^2 \Rightarrow MN = a\sqrt{3}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/05-hinh-8.svg' | relative_url }}" alt="Hình 8 — Tứ diện ABCD với M trên AC, N trên AD sao cho AM = AN = a và H là trung điểm MN">
  <figcaption>Hình 8</figcaption>
</figure>

Do đó tam giác $BMN$ vuông tại $B$. Vì $AB = AM = AN$ nên hình chiếu của $A$ trên $(BMN)$ là tâm $H$ của đường tròn ngoại tiếp $\triangle BMN$, $H$ cũng chính là trung điểm của $MN$. Có

$$\frac{V_{ABMN}}{V_{ABCD}} = \frac{AB}{AB} \cdot \frac{AM}{AC} \cdot \frac{AN}{AD} = \frac{1}{6};$$

$$V_{A.BMN} = \frac{1}{3}AH \cdot S_{BMN} = \frac{1}{3}\sqrt{a^2 - \frac{3}{4}a^2} \cdot \frac{1}{2}a \cdot a\sqrt{2} = \frac{a^3\sqrt{2}}{12} \Rightarrow V_{ABCD} = \frac{a^3\sqrt{2}}{2} \text{ (đvtt).} \quad \square$$

### ★ Thí dụ 7

*Cho hình chóp tứ giác đều $S.ABCD$ có cạnh đáy bằng $a$, cạnh bên hợp với đáy góc $60^\circ$. Gọi $M$ là điểm đối xứng với $C$ qua $D$, $N$ là trung điểm của $SC$, mặt phẳng $(BMN)$ chia khối chóp $S.ABCD$ thành hai phần. Tính tỉ số thể tích của hai phần đó.*

**Hướng dẫn giải (Hình 9).** Gọi $P$ là giao điểm của $MN$ và $SD$, $Q$ là giao điểm của $BM$ và $AD$. Khi đó $P$ là trọng tâm $\triangle SCM$, $Q$ là trung điểm của $MB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/05-hinh-9.svg' | relative_url }}" alt="Hình 9 — Hình chóp tứ giác đều S.ABCD và thiết diện tạo bởi mặt phẳng (BMN)">
  <figcaption>Hình 9</figcaption>
</figure>

Ta có

$$\frac{V_{MDPQ}}{V_{MBCN}} = \frac{MP}{MN} \cdot \frac{MD}{MC} \cdot \frac{MQ}{MB} = \frac{1}{6} \Rightarrow V_{DPQCNB} = \frac{5}{6}V_{MBCN}.$$

Vì $D$ là trung điểm của $MC$ nên $d(M, (BCN)) = 2d(D, (BCN))$, suy ra

$$V_{MBCN} = 2V_{DBCN} = V_{DBCS} = \frac{1}{2}V_{S.ABCD}.$$

Từ đó $V_{DPQCNB} = \dfrac{5}{12}V_{S.ABCD} \Rightarrow V_{SABNPQ} = \dfrac{7}{12}V_{S.ABCD} \Rightarrow \dfrac{V_{DPQCNB}}{V_{SABNPQ}} = \dfrac{5}{7}$. $\square$

### ★ Thí dụ 8

*Cho hình lập phương $ABCD.A'B'C'D'$ cạnh bằng $a$, $K$ là điểm thuộc đoạn $CC'$ sao cho $CK = \dfrac{2}{3}a$. Mặt phẳng $(\alpha)$ qua $A, K$ và song song với $BD$ chia khối lập phương thành hai phần. Tính tỉ số thể tích hai phần đó.*

**Hướng dẫn giải (Hình 10).** Gọi $O$ và $O'$ theo thứ tự là tâm của hình vuông $ABCD$ và $A'B'C'D'$, $M = AK \cap OO'$. Qua $M$ kẻ đường thẳng song song với $BD$ cắt $BB', DD'$ lần lượt tại $E, F$. Khi đó, thiết diện tạo bởi $(\alpha)$ và hình lập phương chính là hình bình hành $AEKF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/05-hinh-10.svg' | relative_url }}" alt="Hình 10 — Hình lập phương ABCD.A'B'C'D' với thiết diện hình bình hành AEKF">
  <figcaption>Hình 10</figcaption>
</figure>

Vì $OM$ là đường trung bình tam giác $ACK$ nên $OM = \dfrac{1}{2}CK = \dfrac{a}{3}$. Do đó $BE = DF = \dfrac{a}{3}$. Đặt $V_1 = V_{ABEKFDC}$, $V_2 = V_{AEKFA'B'C'D'}$. Để ý rằng mặt phẳng $(AA'C'C)$ chia khối $ABEKFDC$ thành hai phần bằng nhau nên

$$V_1 = 2V_{A.BCKE} = 2 \cdot \frac{1}{3}AB \cdot S_{BCKE} = \frac{2}{3}a \cdot \frac{1}{2}S_{BCC'B'} = \frac{a^3}{3},$$

$$V_2 = V_{ABCD.A'B'C'D'} - V_1 = a^3 - \frac{a^3}{3} = \frac{2a^3}{3}.$$

Vậy $\dfrac{V_1}{V_2} = \dfrac{1}{2}$. $\square$

---

### Bài tập tự luyện

Hi vọng rằng qua các thí dụ trên bạn đọc có thể nắm được phương pháp tính thể tích khối đa diện. Cuối cùng mời các bạn tham gia giải một số bài toán sau.

1. Cho tứ diện $ABCD$ có $\triangle ABC, \triangle ABD$ đều cạnh $a$, $(ACD) \perp (BCD)$. Tính $V_{ABCD}$.
2. Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $2a$, $SA = a$, $SB = a\sqrt{3}$ và mặt phẳng $(SAB)$ vuông góc với mặt đáy. Gọi $M$ và $N$ lần lượt là trung điểm của $AB$ và $BC$. Tính $V_{S.BMDN}$. *(Đề TSĐH khối B năm 2008)*
3. Cho tứ diện $ABCD$; các điểm $M, N, P$ lần lượt thuộc $BC, BD, AC$ sao cho $BC = 4BM$, $BD = 2BN$, $AC = 3AP$; mặt phẳng $(MNP)$ cắt $AD$ tại $Q$. Tính tỉ số thể tích hai phần khối tứ diện $ABCD$ bị phân chia bởi mặt phẳng $(MNP)$.
4. Cho lăng trụ $ABC.A'B'C'$ có các mặt phẳng $(A'AB), (A'BC), (A'CA)$ hợp với đáy $(ABC)$ góc $60^\circ$, góc $\widehat{ACB} = 60^\circ$, $AB = a\sqrt{7}$, $AC = 2a$. Tính $V_{ABC.A'B'C'}$.
5. Cho hình lập phương $ABCD.A'B'C'D'$ cạnh bằng $a$. Gọi $M, N, P$ lần lượt thuộc các đoạn $AA', BC, CD$ sao cho $AA' = 3A'M$, $BC = 3BN$, $CD = 3DP$. Mặt phẳng $(MNP)$ chia khối lập phương thành hai phần. Tính thể tích từng phần.
