---
layout: thtt_article
title: "Điểm Schiffler của tam giác"
slug: "05-diem-schiffler-cua-tam-giac"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Lê Đức Thịnh (GV THPT NK Trần Phú, Hải Phòng)"
issue: 365
month: "11"
year: 2007
magazine_pages: "10, 27–28"
pages: "10, 27–28"
lang: vi
permalink: /thtt/365/05-diem-schiffler-cua-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/photos/banner-so-cap.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

Điểm Schiffler là một điểm đặc biệt thú vị gắn liền với tam giác, thường được chứng minh bằng tọa độ tỉ cự. Bài viết này trình bày các chứng minh thuần túy hình học sơ cấp cho định nghĩa và hai tính chất đồng quy tiêu biểu của điểm Schiffler.

### Bài toán 1 (Định nghĩa điểm Schiffler)

*Cho tam giác $ABC$ có tâm đường tròn nội tiếp $I$. Chứng minh rằng bốn đường thẳng Euler của bốn tam giác $BIC, CIA, AIB$ và $ABC$ đồng quy tại một điểm $S$ (gọi là **điểm Schiffler** của tam giác $ABC$).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/figures/schiffler-h1.svg' | relative_url }}" alt="Hình 1 — Đường thẳng Euler của các tam giác BIC và ABC cắt nhau tại S">
  <figcaption>Hình 1</figcaption>
</figure>

**Chứng minh.** Gọi $O, G$ là tâm ngoại tiếp và trọng tâm $\triangle ABC$; $M$ là trung điểm $BC$; $G'$ là trọng tâm $\triangle BIC$. Đường thẳng $AI$ cắt $BC$ tại $D$ và cắt $(O)$ tại $J$. Đường tròn $(I)$ tiếp xúc $BC$ tại $K$. Giả sử $JG'$ cắt $OG$ tại $S$ và cắt $AM$ tại $E$.

Ta có $J$ là tâm đường tròn ngoại tiếp $\triangle BIC$, nên $JG'$ chính là đường thẳng Euler của $\triangle BIC$. Áp dụng định lí Menelaus cho $\triangle GOM$ với cát tuyến $SEJ$:

$$\frac{SG}{SO} \cdot \frac{JO}{JM} \cdot \frac{EM}{EG} = 1 \Rightarrow \frac{SG}{SO} = \frac{JM}{JO} \cdot \frac{EG}{EM} = \frac{JM}{R} \cdot \frac{EG}{EM}$$

(với $R$ là bán kính ngoại tiếp $\triangle ABC$). Áp dụng tiếp định lí Menelaus cho $\triangle IAM$ với cát tuyến $JG'E$:

$$\frac{JI}{JA} \cdot \frac{EA}{EM} \cdot \frac{G'M}{G'I} = 1.$$

Do $G'$ là trọng tâm $\triangle BIC$ nên $\dfrac{G'I}{G'M} = 2$, kết hợp $JI^2 = JB^2 = JA \cdot JD$ ta có:

$$\frac{EA}{EM} = 2 \cdot \frac{JA}{JI} = 2 \cdot \frac{JA}{JB} = 2 \cdot \frac{JB}{JD} = 2 \cdot \frac{JI}{JD}.$$

Từ đó:

$$\frac{EG}{EM} = \frac{GM}{EM} - 1 = \frac{1}{3}\cdot\frac{AM}{EM} - 1 = \frac{1}{3}\left(\frac{EA}{EM} + 1\right) - 1 = \frac{1}{3}\cdot\frac{EA}{EM} - \frac{2}{3}$$

$$= \frac{2}{3}\cdot\frac{JI}{JD} - \frac{2}{3} = \frac{2}{3}\cdot\frac{ID}{JD} = \frac{2}{3}\cdot\frac{IK}{JM} = \frac{2}{3}\cdot\frac{r}{JM}$$

(với $r$ là bán kính nội tiếp $\triangle ABC$). Thay vào tỉ số $\dfrac{SG}{SO}$ được:

$$\frac{SG}{SO} = \frac{JM}{R} \cdot \frac{2}{3}\cdot\frac{r}{JM} = \frac{2r}{3R}. \quad (1)$$

Tương tự, đường thẳng Euler của $\triangle CIA$ và $\triangle AIB$ đều cắt $OG$ tại chính điểm $S$ thỏa mãn (1). Vậy bốn đường thẳng Euler đồng quy tại $S$. $\square$

### Bài toán 2

*Cho $\triangle ABC$ nội tiếp $(O)$ với các tâm bàng tiếp $I_1, I_2, I_3$ ứng với các góc $A, B, C$. Gọi $A_1 = OI_1 \cap BC$, $B_1 = OI_2 \cap CA$, $C_1 = OI_3 \cap AB$. Chứng minh rằng $AA_1, BB_1, CC_1$ đồng quy tại điểm Schiffler $S$ của $\triangle ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/figures/schiffler-h2.svg' | relative_url }}" alt="Hình 2 — Chứng minh A, S, A1 thẳng hàng bằng định lí Ceva lượng giác">
  <figcaption>Hình 2</figcaption>
</figure>

**Chứng minh.** Ta chứng minh $A, S, A_1$ thẳng hàng (tức $AA_1, OG, JG'$ đồng quy trong $\triangle AOJ$). Tính tỉ số Ceva dạng lượng giác:

$$\frac{\sin\widehat{AJG'}}{\sin\widehat{OJG'}} \cdot \frac{\sin\widehat{JOG}}{\sin\widehat{AOG}} \cdot \frac{\sin\widehat{OAA_1}}{\sin\widehat{JAA_1}} = \frac{\sin\widehat{IJG'}}{\sin\widehat{MJG'}} \cdot \frac{\sin\widehat{MOG}}{\sin\widehat{AOG}} \cdot \frac{\sin\widehat{OAA_1}}{\sin\widehat{I_1AA_1}}$$

$$= \frac{\dfrac{2S_{IJG'}}{IJ \cdot JG'}}{\dfrac{2S_{MJG'}}{MJ \cdot JG'}} \cdot \frac{\dfrac{2S_{MOG}}{MO \cdot OG}}{\dfrac{2S_{AOG}}{AO \cdot OG}} \cdot \frac{\dfrac{2S_{OAA_1}}{OA \cdot AA_1}}{\dfrac{2S_{I_1AA_1}}{I_1A \cdot AA_1}} = \frac{2MJ}{IJ} \cdot \frac{AO}{2OM} \cdot \frac{OA_1}{I_1A_1} \cdot \frac{I_1A}{OA}$$

$$= \frac{2MJ}{BJ} \cdot \frac{BO}{2OM} \cdot \frac{OM}{I_1P} \cdot \frac{I_1P}{OA\sin\dfrac{A}{2}} = 2\sin\frac{A}{2} \cdot \frac{1}{2\sin\dfrac{A}{2}} = 1.$$

Theo định lí Ceva dạng lượng giác trong $\triangle AOJ$, ba đường thẳng $AA_1, OG, JG'$ đồng quy tại $S$. Tương tự suy ra $AA_1, BB_1, CC_1$ đồng quy tại $S$. $\square$

Như vậy, điểm Schiffler $S$ là điểm đồng quy của ít nhất 7 đường thẳng (4 đường thẳng Euler và 3 đường thẳng $AA_1, BB_1, CC_1$).

### Bài toán 3

*Đường tròn bàng tiếp góc $A$ của $\triangle ABC$ tiếp xúc với các đường thẳng $BC, CA, AB$ lần lượt tại $A', B', C'$. Gọi $A''$ là điểm đối xứng của $A'$ qua $B'C'$; định nghĩa tương tự cho $B'', C''$. Chứng minh rằng $AA'', BB'', CC''$ đồng quy tại điểm Schiffler $S$ của $\triangle ABC$.*

**Chứng minh.** Ta chứng minh hai bổ đề:

**Bổ đề 1.** *$OI_1$ là đường thẳng Euler của $\triangle A'B'C'$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/figures/schiffler-h3.svg' | relative_url }}" alt="Hình 3 — Bổ đề 1: OI1 là đường thẳng Euler của tam giác A'B'C'">
  <figcaption>Hình 3</figcaption>
</figure>

*Chứng minh bổ đề 1.* Dựng các đường thẳng qua $A, B, C$ lần lượt song song với $B'C', C'A', A'B'$; chúng cắt nhau tạo thành $\triangle DEF$. Vì $AI_1 \perp B'C' \Rightarrow AI_1 \perp EF$ và $BI_1 \perp A'C' \Rightarrow BI_1 \perp DE$, nên $I_1$ là trực tâm $\triangle DEF$. Nhận thấy $O$ là tâm đường tròn Euler của $\triangle DEF$, nên $OI_1$ là đường thẳng Euler của $\triangle DEF$. Do $\triangle A'B'C'$ và $\triangle DEF$ có các cặp cạnh tương ứng song song và đường thẳng Euler của chúng cùng đi qua $I_1$, nên $OI_1$ cũng là đường thẳng Euler của $\triangle A'B'C'$. $\square$

**Bổ đề 2.** *Ba điểm $A, A_1, A''$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/figures/schiffler-h4.svg' | relative_url }}" alt="Hình 4 — Bổ đề 2: Ba điểm A, A1, A'' thẳng hàng">
  <figcaption>Hình 4</figcaption>
</figure>

*Chứng minh bổ đề 2.* Theo bổ đề 1, giao điểm $H'$ của $OI_1$ và $A'A''$ chính là trực tâm $\triangle A'B'C'$. Gọi $I$ là chân đường phân giác kẻ từ $A$ xuống $BC$, ta có:

$$\frac{II_1}{IA} = \frac{r_a}{h_a} = \frac{a}{b + c - a}, \quad (2)$$

trong đó $r_a, h_a$ là bán kính bàng tiếp góc $A$ và đường cao từ $A$ của $\triangle ABC$. Mặt khác:

$$\frac{A'H'}{A'A''} = \frac{A'H' \cdot B'C'}{A'A'' \cdot B'C'} = \frac{-2r_a\cos A' \cdot 2r_a\sin A'}{4S_{A'B'C'}} = \frac{-2r_a^2\sin 2A'}{8r_a^2\sin A'\sin B'\sin C'} = \frac{-\sin 2A'}{\sin 2A' + \sin 2B' + \sin 2C'}.$$

Hơn nữa $\widehat{B'} = \widehat{A'C'A} = \dfrac{C}{2}$, $\widehat{C'} = \widehat{A'B'A} = \dfrac{B}{2}$, suy ra $\widehat{A'} = 90^\circ + \dfrac{A}{2}$. Do đó:

$$\frac{A'H'}{A'A''} = \frac{\sin A}{-\sin A + \sin B + \sin C} = \frac{a}{b + c - a}. \quad (3)$$

Từ (2) và (3) suy ra $\dfrac{II_1}{IA} = \dfrac{A'H'}{A'A''}$, kéo theo $A, A_1, A''$ thẳng hàng. Kết hợp Bổ đề 2 với Bài toán 2, ta có $AA'', BB'', CC''$ đồng quy tại $S$. $\square$
