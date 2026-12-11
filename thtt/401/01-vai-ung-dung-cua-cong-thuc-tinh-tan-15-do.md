---
layout: thtt_article
title: "Vài ứng dụng của công thức tính tan 15°"
slug: "01-vai-ung-dung-cua-cong-thuc-tinh-tan-15-do"
section: "Dành cho Trung học cơ sở"
author: "Hoàng Đức Nguyên (GV THPT chuyên ĐHSP Hà Nội)"
issue: 401
month: "11"
year: 2010
magazine_pages: "1–2, 11"
pages: "1–2, 11"
lang: vi
permalink: /thtt/401/01-vai-ung-dung-cua-cong-thuc-tinh-tan-15-do/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/401/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Trong bài báo "Về một tam giác vuông thú vị" đăng trên Tạp chí THTT số 387, tháng 9 năm 2009, ta đã xét tam giác $ABC$ có $\widehat{A} = 90^\circ$, $\widehat{B} = 15^\circ$, đường trung tuyến $AM$ và đường cao $AH$ (h. 1). Ta đi tìm $\tan B$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/401/figures/01-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tam giác vuông ABC có góc B bằng 15 độ">
  <figcaption>Hình 1</figcaption>
</figure>

Vì tam giác $MAB$ cân tại $M$, nên $\widehat{AMC} = 30^\circ$. Tam giác $AHM$ vuông tại $H$ có $\widehat{AMH} = 30^\circ$, suy ra $AH = \dfrac{1}{2}AM = \dfrac{1}{4}BC$.

Mặt khác $S_{ABC} = \dfrac{1}{2}AH\cdot BC = \dfrac{1}{2}AB\cdot AC$ nên

$$AB\cdot AC = \frac{1}{4}BC^2 \Leftrightarrow BC^2 = 4AB\cdot AC$$

$$\Leftrightarrow AB^2 + AC^2 = 4AB\cdot AC \Leftrightarrow AC^2 - 4AC\cdot AB + AB^2 = 0$$

$$\Leftrightarrow \left(\frac{AC}{AB}\right)^2 - 4\cdot\frac{AC}{AB} + 1 = 0 \Leftrightarrow \frac{AC}{AB} = 2 - \sqrt{3} \quad (\text{vì } AC < AB),$$

hay $\tan 15^\circ = 2 - \sqrt{3}$.

Công thức này được ứng dụng khá nhiều trong giải toán, đặc biệt là các bài toán tính số đo của một góc. Sau đây là một số thí dụ áp dụng.

---

**Thí dụ 1.** *Cho tam giác $ABC$ cân tại $B$, $\widehat{B} = 30^\circ$. Trên cạnh $BC$ lấy điểm $D$ sao cho $BD = \dfrac{AC\sqrt{2}}{2}$. Tính số đo góc $CAD$.*

**Lời giải.** (h. 2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/401/figures/01-hinh-2.svg' | relative_url }}" alt="Hình 2 — Thí dụ 1">
  <figcaption>Hình 2</figcaption>
</figure>

Kẻ $AH \perp BC$ và đặt $AH = x$. Tam giác $ABH$ vuông tại $H$ và $\widehat{B} = 30^\circ$ nên $AB = 2x$. Lại có

$$HC = AH\cdot\tan\widehat{HAC} = AH\cdot\tan 15^\circ = x(2 - \sqrt{3});$$

$$BH = AH\cdot\cot 30^\circ = x\sqrt{3};$$

$$AC^2 = AH^2 + HC^2 = 4x^2(2 - \sqrt{3}).$$

Suy ra $AC = x(\sqrt{6} - \sqrt{2}) \Rightarrow BD = x(\sqrt{3} - 1)$.

Do đó $DH = x$, hay tam giác $ADH$ vuông cân tại $H$ nên $\widehat{DAH} = 45^\circ$, từ đó $\widehat{CAD} = 60^\circ$. $\square$

---

**Thí dụ 2.** *Cho tam giác $ABC$ có $\widehat{CAB} = 15^\circ$; $\widehat{ABC} = 30^\circ$. Gọi $M$ là trung điểm của cạnh $AB$.*
*a) Tính số đo góc $ACM$.*
*b) Chứng minh rằng $CM = \dfrac{AB\cdot BC}{2AC}$.*

**Lời giải.** (h. 3)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/401/figures/01-hinh-3.svg' | relative_url }}" alt="Hình 3 — Thí dụ 2">
  <figcaption>Hình 3</figcaption>
</figure>

a) Kẻ $MN \perp AC$, $BD \perp AC$, khi đó tam giác $BCD$ vuông cân tại $D$.

Đặt $CD = BD = x$, ta có $CB = x\sqrt{2}$;

$$AD = \frac{DB}{\tan 15^\circ} = x(2 + \sqrt{3}) \Rightarrow ND = \frac{x(2 + \sqrt{3})}{2} = x + \frac{\sqrt{3}x}{2};$$

$$NC = \frac{\sqrt{3}x}{2}; \quad MN = \frac{x}{2}.$$

Lại có $MC^2 = MN^2 + NC^2 = x^2 \Rightarrow MC = x$.

Tam giác $MNC$ vuông tại $N$ và $MN = \dfrac{MC}{2}$ nên $\widehat{ACM} = 30^\circ$.

b) Ta có $AC = AD - CD = x(1 + \sqrt{3})$;

$$AB^2 = AD^2 + BD^2 = 4x^2(2 + \sqrt{3}) \Rightarrow AB = x(\sqrt{6} + \sqrt{2}).$$

Do đó

$$\frac{AB\cdot BC}{2AC} = \frac{x(\sqrt{6} + \sqrt{2})\cdot x\sqrt{2}}{2\cdot x(1 + \sqrt{3})} = x = CM \quad (\text{đpcm}). \quad \square$$

---

**Thí dụ 3.** *Trên cạnh $BC$ của tam giác $ABC$ lấy một điểm $P$ sao cho $PC = 2PB$. Tính số đo góc $ACB$ nếu biết $\widehat{ABC} = 45^\circ$, $\widehat{APC} = 60^\circ$.*

**Lời giải.** (h. 4)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/401/figures/01-hinh-4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 3">
  <figcaption>Hình 4</figcaption>
</figure>

Kẻ $PQ \perp AB$; $CH \perp AB$ thì $\triangle HBC$ và $\triangle QBP$ vuông cân lần lượt tại $H$ và $Q$.

Đặt $QB = QP = x$. Suy ra $BP = x\sqrt{2}$; $QH = 2x$; $PC = 2\sqrt{2}x$; $HC = 3x$.

Từ giả thiết tính được $\widehat{PAQ} = 15^\circ$, nên

$$AQ = \frac{PQ}{\tan 15^\circ} = x(2 + \sqrt{3}), \quad \text{do đó } AH = x\sqrt{3};$$

$$AC^2 = AH^2 + HC^2 = 12x^2 \Leftrightarrow AC = 2\sqrt{3}x.$$

Tam giác $AHC$ vuông tại $H$ và $\dfrac{AH}{AC} = \dfrac{1}{2}$, nên $\widehat{ACH} = 30^\circ \Rightarrow \widehat{ACB} = 75^\circ$. $\square$

---

**Thí dụ 4.** *Cho tam giác $ABC$ có $E$ là trung điểm của $BC$ sao cho $\widehat{EAB} = 15^\circ$; $\widehat{EAC} = 30^\circ$. Tính số đo góc $ACB$.*

**Lời giải.** (h. 5)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/401/figures/01-hinh-5.svg' | relative_url }}" alt="Hình 5 — Thí dụ 4">
  <figcaption>Hình 5</figcaption>
</figure>

Kẻ $EH \perp AB$; $CD \perp AB$ thì tam giác $ACD$ vuông cân tại $D$.

Đặt $DA = DC = x$, suy ra $AC = x\sqrt{2}$;

$$EH = \frac{x}{2}; \quad AH = \frac{EH}{\tan 15^\circ} = \frac{x(2 + \sqrt{3})}{2}$$

$$\Rightarrow DH = \frac{x\sqrt{3}}{2}; \quad DB = 2DH = x\sqrt{3}; \quad BC = \sqrt{DB^2 + DC^2} = 2x.$$

Tam giác $BDC$ vuông tại $D$ có $\dfrac{DC}{BC} = \dfrac{1}{2} \Rightarrow \widehat{CBD} = 30^\circ$, do đó $\widehat{BCD} = 60^\circ \Rightarrow \widehat{ACB} = 105^\circ$. $\square$

---

**Thí dụ 5.** *Cho tam giác $ABC$ có $\widehat{ABC} + \widehat{ACB} = 105^\circ$ và $AB + AC\sqrt{2} = 2BC$. Tính số đo các góc $ABC$ và $ACB$.*

**Lời giải.** Kẻ $BH \perp AC$, đặt $BH = x$, $HC = y$. Từ giả thiết ta có $\widehat{A} = 75^\circ$, suy ra $\widehat{ABH} = 15^\circ$. Xét hai khả năng xảy ra.

*Trường hợp 1.* Điểm $H$ nằm giữa hai điểm $A$ và $C$ (h. 6).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/401/figures/01-hinh-6.svg' | relative_url }}" alt="Hình 6 — Thí dụ 5">
  <figcaption>Hình 6</figcaption>
</figure>

Ta có

$$AH = BH\cdot\tan 15^\circ = x(2 - \sqrt{3});$$

$$AB^2 = AH^2 + BH^2 = 4x^2(2 - \sqrt{3}) \Rightarrow AB = x(\sqrt{6} - \sqrt{2}); \quad BC = \sqrt{x^2 + y^2}.$$

Giả thiết $AB + AC\sqrt{2} = 2BC$

$$\Leftrightarrow x(\sqrt{6} - \sqrt{2}) + \big(x(2 - \sqrt{3}) + y\big)\sqrt{2} = 2\sqrt{x^2 + y^2}$$

$$\Leftrightarrow \sqrt{2}(x + y) = 2\sqrt{x^2 + y^2} \Leftrightarrow (x - y)^2 = 0 \Leftrightarrow x = y.$$

Từ đó, tam giác $BHC$ vuông cân tại $H \Rightarrow \widehat{ACB} = 45^\circ$, $\widehat{ABC} = 45^\circ + 15^\circ = 60^\circ$.

*Trường hợp 2.* Điểm $H$ nằm ngoài hai điểm $A$ và $C$.

Từ giả thiết, ta có $\widehat{ABC} = 15^\circ$. Suy ra $\widehat{ACB} = 90^\circ$ tức là $C \equiv H$. Đặt $BC = x$, tính được

$$AC = BC\cdot\tan 15^\circ = x(2 - \sqrt{3});$$

$$AB = \sqrt{BC^2 + AC^2} = \sqrt{x^2 + x^2(2 - \sqrt{3})^2} = (\sqrt{6} - \sqrt{2})x.$$

Theo giả thiết $AB + AC\sqrt{2} = 2BC \Leftrightarrow (\sqrt{6} - \sqrt{2})x + x(2 - \sqrt{3})\sqrt{2} = 2x \Leftrightarrow x = \sqrt{2}x$ (vô lí).

Vậy không xảy ra trường hợp này.

*Kết luận:* $\widehat{B} = 60^\circ$; $\widehat{C} = 45^\circ$. $\square$

Qua các thí dụ trên chúng ta thấy rằng trong nhiều bài toán công thức tính $\tan 15^\circ$ tỏ ra rất thuận lợi. Rất mong tiếp tục nhận được sự trao đổi của các bạn.

### Bài tập tự luyện

1. Tính các cạnh của tam giác $ABC$, biết $\widehat{A} = 105^\circ$, $\widehat{B} = 45^\circ$ và chu vi của tam giác bằng $\sqrt{27} + \sqrt{18} + 9$.
2. Cho $M$ là một điểm nằm trong hình vuông $ABCD$ thỏa mãn $\widehat{MAD} = \widehat{MDA} = 15^\circ$. Chứng minh rằng tam giác $MBC$ đều.
3. Cho hình chữ nhật $ABCD$ có $AD = 2AB$ và điểm $M$ nằm trên cạnh $AD$ sao cho $\widehat{ABM} = 15^\circ$. Chứng minh rằng $MC = BC$.
4. Cho tam giác $ABC$ có $\widehat{BAC} = 45^\circ$, $\widehat{ABC} = 75^\circ$. $M$ là điểm trên cạnh $AB$ sao cho $MB = 2MA$. Tính số đo của góc $ACM$.
5. Cho tam giác $ABC$ có $\widehat{BAC} = 75^\circ$, đường cao $CH$ và $CH = \dfrac{1}{2}AB$. Chứng minh rằng tam giác $ABC$ cân.
