---
layout: thtt_article
title: "Về một tam giác thú vị"
slug: "02-ve-mot-tam-giac-thu-vi"
section: "Dành cho Trung học Cơ sở"
author: "Hoàng Đức Nguyên (GV trường THPT chuyên ĐHSP Hà Nội), Lương Đình Giáp (GV trường THPT Sơn Động số 3, Bắc Giang)"
issue: 387
month: "09"
year: 2009
magazine_pages: "2–4"
pages: "2–4"
lang: vi
permalink: /thtt/387/02-ve-mot-tam-giac-thu-vi/
---

Chúng ta đã biết nhiều tính chất đẹp của hai loại tam giác vuông đặc biệt là tam giác vuông cân và tam giác vuông có góc bằng $30^\circ$. Bài viết này giới thiệu một tam giác vuông khá thú vị khác, tam giác vuông có một góc bằng $15^\circ$.

Xét tam giác $ABC$ có $\widehat{BAC} = 90^\circ$, $\widehat{ABC} = 15^\circ$, kẻ đường trung tuyến $AM$ và đường cao $AH$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/02-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tam giác ABC vuông tại A, góc B = 15 độ, trung tuyến AM và đường cao AH">
  <figcaption>Hình 1</figcaption>
</figure>

Ta có $MA = MB$ hay $\triangle MAB$ cân tại $M$, suy ra $\widehat{AMC} = 30^\circ$. Tam giác $AHM$ vuông tại $H$ có $\widehat{AMH} = 30^\circ$, suy ra

$$AH = \frac{1}{2}AM = \frac{1}{4}BC. \qquad (1)$$

Mặt khác $S_{ABC} = \dfrac{1}{2}AH \cdot BC = \dfrac{1}{2}AB \cdot AC$. Vậy

$$AB \cdot AC = \frac{1}{4}BC^2 \iff BC^2 = 4AB \cdot AC. \qquad (2)$$

Ngược lại ta cũng chỉ ra được nếu tam giác $ABC$ vuông tại $A$ và thỏa mãn hệ thức $(1)$ hoặc $(2)$ thì tam giác $ABC$ có một góc bằng $15^\circ$. Ta có mệnh đề sau, chứng minh chi tiết xin dành cho bạn đọc.

**Mệnh đề.** *Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$. Tam giác $ABC$ có một góc bằng $15^\circ$ khi và chỉ khi một trong các khẳng định sau đúng:*

i) $AH = \dfrac{1}{4}BC$;

ii) $BC^2 = 4AB \cdot AC$;

iii) $S_{ABC} = \dfrac{1}{8}BC^2 = 2AH^2$;

iv) $(AB + AC)^2 = 6AB \cdot AC$;

v) $\dfrac{(AB + AC)^2}{3} = \dfrac{BC^2}{2}$.

---

### ★ Bài toán 1

*Cho tam giác $ABC$ vuông tại $A$, trung tuyến $BM$, $\widehat{ABM} = 15^\circ$ và $S_{ABC} = 16$. Tính độ dài đoạn thẳng $BM$.*

**Lời giải (Hình 2).** Ta có $S_{ABM} = \dfrac{1}{2}S_{ABC} = 8$. Tam giác $ABM$ vuông tại $A$ có $\widehat{ABM} = 15^\circ$, nên theo Mệnh đề trên ta có

$$S_{ABM} = \frac{1}{8}BM^2 = 8.$$

Do đó $BM = 8$. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/02-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tam giác ABC vuông tại A với trung tuyến BM">
  <figcaption>Hình 2</figcaption>
</figure>

### ★ Bài toán 2

*Cho tam giác $ABC$ vuông tại $A$ có đường cao $AH$ và $AH^2 = 4AM \cdot AN$, trong đó $M, N$ theo thứ tự là chân đường vuông góc hạ từ $H$ đến $AC, AB$. Tính số đo các góc nhọn của tam giác $ABC$.*

**Lời giải (Hình 3).** Tứ giác $AMHN$ là hình chữ nhật nên $AM = HN$. Theo hệ thức lượng cho tam giác vuông $AHC$ ta có $AH^2 = AM \cdot AC$. Kết hợp với giả thiết $AH^2 = 4AM \cdot AN$ suy ra

$$AC = 4AN = 4HM.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/02-hinh-3.svg' | relative_url }}" alt="Hình 3 — Tam giác vuông ABC với đường cao AH và hình chữ nhật AMHN">
  <figcaption>Hình 3</figcaption>
</figure>

Theo Mệnh đề trên thì tam giác $AHC$ có một góc bằng $15^\circ$.

- Nếu $\widehat{ACB} = 15^\circ$ thì $\widehat{ABC} = 75^\circ$.
- Nếu $\widehat{CAH} = 15^\circ$ thì $\widehat{ACB} = 75^\circ \Rightarrow \widehat{ABC} = 15^\circ$.

Vậy số đo các góc nhọn của tam giác $ABC$ là $15^\circ$ và $75^\circ$. $\square$

### ★ Bài toán 3

*Cho tam giác $ABC$ có $\widehat{BAC} = 45^\circ$, $\widehat{ABC} = 75^\circ$. Trên cạnh $AB$ lấy điểm $M$ sao cho $AM = \dfrac{1}{3}AB$. Tính số đo góc $ACM$.*

**Lời giải (Hình 4).** Kẻ $MN \perp AC$, $BD \perp AC$ ta có $\widehat{ABD} = 45^\circ$, $\widehat{CBD} = 30^\circ$. Đặt $AN = x$ suy ra $ND = 2x$, $MN = x$, $BD = 3x$, $CD = x\sqrt{3}$, $NC = (2 + \sqrt{3})x$,

$$MC^2 = MN^2 + NC^2 = 4x^2(2 + \sqrt{3}) = 4MN \cdot NC.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/02-hinh-4.svg' | relative_url }}" alt="Hình 4 — Tam giác ABC với MN và BD vuông góc AC">
  <figcaption>Hình 4</figcaption>
</figure>

Vì $\widehat{NMC} > \widehat{NCM}$ nên theo Mệnh đề trên ta có $\widehat{ACM} = 15^\circ$. $\square$

### ★ Bài toán 4

*Cho tam giác $ABC$ vuông tại $A$ có $BE$ là đường phân giác trong, $I$ là tâm đường tròn nội tiếp. Biết $\dfrac{BI}{IE} = \dfrac{\sqrt{3} + 1}{\sqrt{3} - 1}$. Tính số đo góc $ACB$.*

**Lời giải (Hình 5).** Theo tính chất đường phân giác ta có

$$\frac{AB}{AE} = \frac{IB}{IE} = \frac{\sqrt{3} + 1}{\sqrt{3} - 1}.$$

Đặt $AB = (\sqrt{3} + 1)x \Rightarrow AE = (\sqrt{3} - 1)x$. Theo định lí Pythagore ta có

$$BE^2 = AB^2 + AE^2 = (\sqrt{3} + 1)^2 x^2 + (\sqrt{3} - 1)^2 x^2 = 8x^2 = 4AB \cdot AE,$$

tức là $BE^2 = 4AB \cdot AE$. Vì $\widehat{AEB} > \widehat{ABE}$ nên theo Mệnh đề trên ta có

$$\widehat{ABE} = 15^\circ \Rightarrow \widehat{ABC} = 30^\circ \Rightarrow \widehat{ACB} = 60^\circ. \quad \square$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/02-hinh-5.svg' | relative_url }}" alt="Hình 5 — Tam giác vuông ABC với phân giác BE và tâm nội tiếp I">
  <figcaption>Hình 5</figcaption>
</figure>

### ★ Bài toán 5

*Cho tam giác $ABC$ có $\widehat{BAC} = 75^\circ$, đường cao $CH$ thỏa mãn $CH = \dfrac{1}{2}AB$. Chứng minh rằng tam giác $ABC$ cân.*

**Lời giải.**

**Cách 1 (Hình 6).** Kẻ $BD \perp AC$, $DP \perp AB$. Tam giác $ADB$ vuông tại $D$ có $\widehat{BAD} = 75^\circ$ nên $\widehat{ABD} = 15^\circ$, theo Mệnh đề trên suy ra $DP = \dfrac{1}{4}AB$. Theo giả thiết $CH = \dfrac{1}{2}AB$, nên $DP = \dfrac{1}{2}CH$. Lại có $DP \parallel CH$ nên $DP$ là đường trung bình của tam giác $ACH$, hay $D$ là trung điểm của $AC$. Vậy tam giác $ABC$ cân tại $B$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/02-hinh-6.svg' | relative_url }}" alt="Hình 6 — Tam giác ABC có góc A = 75 độ và đường cao CH = AB/2">
  <figcaption>Hình 6</figcaption>
</figure>

**Cách 2** *(bạn đọc tự vẽ hình).* Đường thẳng qua $C$ và vuông góc với $AC$ cắt $AB$ tại $B'$. Tam giác $CAB'$ vuông tại $C$ và $\widehat{B'} = 15^\circ$ suy ra $CH = \dfrac{1}{4}AB'$. Theo giả thiết $CH = \dfrac{1}{2}AB$ nên $AB = \dfrac{1}{2}AB'$ hay $B$ là trung điểm của $AB'$. Từ đó suy ra $BC = BA$. Vậy tam giác $ABC$ cân tại $B$. $\square$

### ★ Bài toán 6

*Cho $M$ là điểm nằm trong hình vuông $ABCD$ thỏa mãn $\widehat{MAD} = \widehat{MDA} = 15^\circ$. Chứng minh tam giác $MBC$ đều.*

**Lời giải (Hình 7).** Dễ thấy tam giác $MBC$ cân tại $M$. Kẻ $MH \perp AB$ suy ra $MH = \dfrac{1}{2}AD = \dfrac{1}{2}AB$. Xét tam giác $ABM$ có $\widehat{MAB} = 75^\circ$, $MH = \dfrac{1}{2}AB$, nên theo Bài toán 5 thì tam giác $ABM$ cân tại $B$ suy ra $BM = BA = BC$. Tương tự có $MC = BC$. Vậy tam giác $MBC$ đều. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/02-hinh-7.svg' | relative_url }}" alt="Hình 7 — Hình vuông ABCD với điểm M thỏa mãn góc MAD = góc MDA = 15 độ">
  <figcaption>Hình 7</figcaption>
</figure>

### ★ Bài toán 7

*Cho tam giác $ABC$ có $\widehat{BAC} = 75^\circ$, kẻ đường cao $AH$, biết $AH = \dfrac{1}{2}BC$. Chứng minh rằng tam giác $ABC$ cân.*

**Lời giải (Hình 8).** Qua $A$ kẻ đường thẳng $d$ song song với $BC$. Qua $B$ kẻ đường thẳng $Bx$ cắt $d$ tại $A'$ sao cho $\widehat{A'BC} = 75^\circ$. Kẻ $A'H' \perp BC \Rightarrow A'H' = AH = \dfrac{1}{2}BC$. Theo Bài toán 5 thì tam giác $A'BC$ cân tại $C$. Xét hai trường hợp:

i) Nếu $A' \equiv A$ thì tam giác $ABC$ cân tại $C$.

ii) Nếu $A' \neq A$ (Hình 8) thì $\widehat{BA'C} = \widehat{BAC} = 75^\circ$, hình thang $BA'AC$ nội tiếp nên nó là hình thang cân, suy ra $BA = CA' = CB$ hay tam giác $ABC$ cân tại $B$.

Vậy tam giác $ABC$ cân tại $B$ hoặc $C$. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/02-hinh-8.svg' | relative_url }}" alt="Hình 8 — Đường thẳng d song song BC qua A và tia Bx cắt d tại A'">
  <figcaption>Hình 8</figcaption>
</figure>

### ★ Bài toán 8

*Cho tam giác $ABC$ vuông cân tại $C$. Gọi $P$ là điểm trên cạnh $BC$, $M$ là trung điểm của $AB$. Các điểm $L, N$ thuộc đoạn $AP$ sao cho $CN \perp AP$ và $AL = CN$. Biết rằng $S_{ABC} = 4S_{LMN}$. Tính số đo góc $CAP$.*

*(Cuộc thi toán mùa xuân ở Bulgaria 1999).*

**Lời giải (Hình 9).** Ta có $\triangle AML = \triangle CMN$ (c.g.c) $\Rightarrow \triangle MLN$ vuông cân tại $M$. Do đó $S_{MLN} = \dfrac{1}{4}LN^2$ và $S_{ABC} = \dfrac{1}{2}AC^2$. Theo giả thiết

$$S_{ABC} = 4S_{LMN} \iff AC^2 = 2LN^2 \iff AC = \sqrt{2}LN.$$

Đặt $LN = x$, $AL = CN = y$ ta có $AC = \sqrt{2}x$ và

$$AC^2 = AN^2 + CN^2 \iff 2x^2 = (x + y)^2 + y^2 \iff y = \frac{x(\sqrt{3} - 1)}{2},$$

suy ra $AN = \dfrac{x(\sqrt{3} + 1)}{2}$ và

$$AC^2 = 2x^2 = 4\left(\frac{x(\sqrt{3} - 1)}{2}\right)\left(\frac{x(\sqrt{3} + 1)}{2}\right) = 4AN \cdot CN.$$

Theo Mệnh đề trên ta có $\widehat{CAP} = 15^\circ$. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/02-hinh-9.svg' | relative_url }}" alt="Hình 9 — Tam giác vuông cân ABC với điểm P trên BC, M là trung điểm AB và các điểm L, N trên AP">
  <figcaption>Hình 9</figcaption>
</figure>

---

### Bài tập tự luyện

Cuối cùng mời bạn đọc cùng luyện tập thông qua một số bài tập dưới đây.

1. Cho hình chữ nhật $ABCD$ có $AD = 2AB$ và $M$ là điểm trên cạnh $AD$ sao cho $\widehat{ABM} = 15^\circ$. Chứng minh rằng $MC = BC$.
2. Cho hình chữ nhật $ABCD$ với $AB = 2AD$, $M$ là trung điểm của $AB$. Trên cạnh $AB$ lấy điểm $H$ sao cho $\widehat{ADH} = 15^\circ$. Hai đường thẳng $CH$ và $DM$ cắt nhau tại $K$. Hãy so sánh độ dài các đoạn thẳng $DH$ và $DK$. *(THTT, T2/325).*
3. Cho tam giác $ABC$ có góc $B$ tù. Đường trung trực của cạnh $AB$ cắt $AC$ tại $M$, đường trung trực của cạnh $AC$ cắt $AB$ tại $N$ (giả sử $B$ nằm giữa $A$ và $N$). Cho $MN = BC$ và $MN \perp BC$. Tính số đo góc $ABC$.
4. Cho tam giác $ABC$ vuông tại $A$ và $\widehat{ABC} = 60^\circ$. Lấy điểm $M$ thuộc cạnh $BC$ sao cho $AB + BM = AC + CM$. Tính số đo góc $CAM$.
