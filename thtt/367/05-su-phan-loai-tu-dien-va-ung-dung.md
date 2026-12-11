---
layout: thtt_article
title: "Sự phân loại tứ diện và ứng dụng"
slug: "05-su-phan-loai-tu-dien-va-ung-dung"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Lê Quốc Hán (GV Đại học Vinh)"
issue: 367
month: "01"
year: 2008
magazine_pages: "8–11"
pages: "8–11"
lang: vi
permalink: /thtt/367/05-su-phan-loai-tu-dien-va-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/367/photos/banner-daihoc.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Tứ diện là mô hình cơ bản và thường gặp nhất trong hình học không gian, đặc biệt trong các kì thi tuyển sinh Đại học và Olympic Toán. Phân loại tứ diện theo những đặc trưng hình học nổi bật giúp ta nhận diện nhanh tính chất và phương pháp giải quyết nhiều lớp bài toán.

## I. Tứ diện đều

**Định nghĩa.** *Tứ diện đều là tứ diện có tất cả các cạnh bằng nhau.*

**Tính chất.** Trong một tứ diện đều:
- Bốn mặt là các tam giác đều bằng nhau *(chú thích: bản in gốc ghi nhầm "sáu mặt")*.
- Chân đường cao hạ từ một đỉnh bất kì xuống mặt đối diện trùng với trực tâm, trọng tâm, tâm đường tròn ngoại tiếp và tâm đường tròn nội tiếp của mặt đó.

**Mệnh đề 1.** *Giả sử $ABCD$ là tứ diện đều cạnh $a$. Khi đó:*
1. Tâm mặt cầu ngoại tiếp, tâm mặt cầu nội tiếp và trọng tâm của tứ diện trùng nhau.
2. Đường cao bằng $\dfrac{a\sqrt{6}}{3}$ và thể tích bằng $\dfrac{a^3\sqrt{2}}{24}$.
3. Bán kính mặt cầu ngoại tiếp $R = \dfrac{a\sqrt{6}}{4}$ và bán kính mặt cầu nội tiếp $r = \dfrac{a\sqrt{6}}{12}$.
4. Các cặp cạnh đối diện đôi một vuông góc với nhau.
5. Đoạn nối trung điểm hai cạnh đối diện bất kì là đoạn vuông góc chung của hai đường thẳng chứa hai cạnh ấy.
6. Khoảng cách giữa hai cạnh đối diện bất kì bằng $\dfrac{a\sqrt{2}}{2}$.
7. Hình hộp ngoại tiếp tứ diện đều cạnh $a$ là hình lập phương cạnh $\dfrac{a\sqrt{2}}{2}$.

### Thí dụ 1

*Trong không gian $Oxyz$, cho $A(a; 0; 0)$, $B(0; a; 0)$, $C(0; 0; a)$ với $a > 0$.*
*a) Gọi $H$ là chân đường vuông góc hạ từ $O$ xuống mặt phẳng $(ABC)$. Tìm tọa độ điểm $H$.*
*b) Gọi $D$ là điểm đối xứng của $H$ qua $O$. Chứng minh $ABCD$ là tứ diện đều.*

**Lời giải.**
a) Vì $AB = BC = CA = a\sqrt{2}$ nên $\triangle ABC$ đều; lại có $OA = OB = OC = a$ nên $OABC$ là hình chóp tam giác đều. Do đó $H$ là trọng tâm $\triangle ABC$, suy ra $H\!\left(\dfrac{a}{3}; \dfrac{a}{3}; \dfrac{a}{3}\right)$.

b) Vì $O(0; 0; 0)$ là trung điểm $DH$ nên $D\!\left(-\dfrac{a}{3}; -\dfrac{a}{3}; -\dfrac{a}{3}\right)$. Khi đó $\overrightarrow{DA} = \left(\dfrac{4a}{3}; \dfrac{a}{3}; \dfrac{a}{3}\right)$, suy ra:

$$|\overrightarrow{DA}| = \sqrt{\frac{16a^2}{9} + \frac{a^2}{9} + \frac{a^2}{9}} = a\sqrt{2}.$$

Tương tự $|\overrightarrow{DB}| = |\overrightarrow{DC}| = a\sqrt{2}$. Vậy $ABCD$ là tứ diện đều cạnh $a\sqrt{2}$. $\square$

### Thí dụ 2

*Cho tứ diện đều $ABCD$ cạnh $a$.*
*a) Gọi $(\alpha)$ là mặt phẳng chứa $BD$ và song song với $AC$. Chứng minh rằng $AB, AD, CB, CD$ tạo với $(\alpha)$ những góc bằng nhau.*
*b) Gọi $H$ là chân đường vuông góc hạ từ $A$ xuống $(BCD)$ và $I$ là trung điểm $AH$. Mặt phẳng $(\pi)$ quay quanh $I$, cắt các cạnh $AB, AC, AD$ tại $M, N, P$. Chứng minh rằng $\dfrac{1}{AM} + \dfrac{1}{AN} + \dfrac{1}{AP}$ có giá trị không đổi.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/367/figures/fig-05-hinh1.svg' | relative_url }}" alt="Hình 1 — Thí dụ 2">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.**
a) Dựng hình lập phương $AB_1CD_1.A_1BC_1D$ ngoại tiếp tứ diện đều $ABCD$. Mặt phẳng $(\alpha)$ chính là mặt đáy $(A_1BC_1D)$, nên bốn đường chéo mặt bên $AB, AD, CB, CD$ đều tạo với $(\alpha)$ góc $45^\circ$.

b) Gọi $V = V_{ABCD}$. Ta có $V_{ABCH} = V_{ACDH} = V_{ABDH} = \dfrac{1}{3}V$. Mặt khác:

$$\frac{V_{AMNP}}{V} = \frac{AM}{AB} \cdot \frac{AN}{AC} \cdot \frac{AP}{AD} = \frac{AM \cdot AN \cdot AP}{a^3}. \tag{1}$$

Lại có $\dfrac{V_{AMNI}}{V_{ABCH}} = \dfrac{AM}{AB} \cdot \dfrac{AN}{AC} \cdot \dfrac{AI}{AH} \Rightarrow \dfrac{V_{AMNI}}{V} = \dfrac{1}{6} \cdot \dfrac{AM \cdot AN}{a^2}$. Tương tự cho $V_{ANPI}$ và $V_{AMPI}$, cộng theo vế ta được:

$$\frac{V_{AMNP}}{V} = \frac{AM \cdot AN + AN \cdot AP + AM \cdot AP}{6a^2}. \tag{2}$$

Từ (1) và (2) suy ra:

$$\frac{AM \cdot AN \cdot AP}{a^3} = \frac{AM \cdot AN + AN \cdot AP + AM \cdot AP}{6a^2} \iff \frac{1}{AM} + \frac{1}{AN} + \frac{1}{AP} = \frac{6}{a} \quad \text{(đpcm)}. \quad \square$$

## II. Tứ diện gần đều

**Định nghĩa.** *Tứ diện gần đều (còn gọi là tứ diện cân) là tứ diện có các cặp cạnh đối diện bằng nhau từng đôi một.*

**Tính chất.** Trong một tứ diện gần đều:
1. Bốn mặt là các tam giác bằng nhau.
2. Mỗi mặt là một tam giác có ba góc nhọn.
3. Đoạn nối trung điểm hai cạnh đối diện bất kì là đoạn vuông góc chung của chúng.
4. Tâm mặt cầu ngoại tiếp, tâm mặt cầu nội tiếp và trọng tâm tứ diện trùng nhau.
5. Hình hộp ngoại tiếp tứ diện là hình hộp chữ nhật.

**Mệnh đề 2.** *Cho tứ diện $ABCD$ có tâm mặt cầu ngoại tiếp và tâm mặt cầu nội tiếp trùng nhau. Chứng minh $ABCD$ là tứ diện gần đều.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/367/figures/fig-05-hinh2.svg' | relative_url }}" alt="Hình 2 — Mệnh đề 2">
  <figcaption>Hình 2</figcaption>
</figure>

**Chứng minh.** Gọi $O$ là tâm chung của mặt cầu ngoại tiếp và nội tiếp $ABCD$. Kẻ $OH \perp (ABC)$, $OK \perp (BCD)$ thì $H, K$ lần lượt là tâm đường tròn ngoại tiếp $\triangle ABC$ và $\triangle BCD$, nên $\widehat{BHC} = 2\widehat{BAC}$ và $\widehat{BKC} = 2\widehat{BDC}$.

Vì $OH = OK = r$ và $OB = R$, hai tam giác vuông $OHB, OKB$ bằng nhau nên $BH = BK$. Kết hợp $HB = HC$ và $KB = KC$ suy ra $\triangle BHC = \triangle BKC$ (c.c.c), do đó $\widehat{BHC} = \widehat{BKC} \Rightarrow \widehat{BAC} = \widehat{BDC} = \alpha$.

Tương tự đặt:
$$\widehat{ABC} = \widehat{ADC} = \beta, \quad \widehat{ACB} = \widehat{ADB} = \gamma, \quad \widehat{ABD} = \widehat{ACD} = \alpha_1, \quad \widehat{CAD} = \widehat{CBD} = \gamma_1, \quad \widehat{BAD} = \widehat{BCD} = \beta_1.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/367/figures/fig-05-hinh3.svg' | relative_url }}" alt="Hình 3 — Các góc của tứ diện gần đều">
  <figcaption>Hình 3</figcaption>
</figure>

Tổng ba góc trong bốn mặt cho ta:
$$\alpha + \beta + \gamma = 180^\circ \quad (1), \qquad \alpha_1 + \beta + \gamma_1 = 180^\circ \quad (2),$$
$$\alpha + \gamma_1 + \beta_1 = 180^\circ \quad (3), \qquad \alpha_1 + \beta_1 + \gamma = 180^\circ \quad (4).$$

Từ (1), (2) suy ra $\alpha + \gamma = \gamma_1 + \alpha_1$ (5); từ (2), (3) suy ra $\alpha + \gamma_1 = \gamma + \alpha_1$ (6). Cộng (5) và (6) thu được $\alpha = \alpha_1$. Tương tự $\beta = \beta_1$, $\gamma = \gamma_1$. Suy ra $\triangle ABC = \triangle DCB$ (g.c.g) $\Rightarrow AB = CD$, $AC = BD$; tương tự $AD = BC$. Vậy $ABCD$ là tứ diện gần đều. $\square$

### Thí dụ 3

*Trong không gian $Oxyz$, cho $A(1; 2; 2)$, $B(-1; 2; -1)$, $C(1; 6; -1)$, $D(-1; 6; 2)$.*
*a) Chứng minh $ABCD$ là tứ diện gần đều.*
*b) Tìm tọa độ trọng tâm $G$ của tứ diện $ABCD$.*
*c) Lập phương trình mặt cầu ngoại tiếp và mặt cầu nội tiếp tứ diện $ABCD$.*

**Lời giải.**
a) Tính các vectơ cạnh: $|\overrightarrow{AB}| = |\overrightarrow{CD}| = \sqrt{13}$, $|\overrightarrow{AC}| = |\overrightarrow{BD}| = 5$, $|\overrightarrow{AD}| = |\overrightarrow{BC}| = 2\sqrt{5}$. Vậy $ABCD$ là tứ diện gần đều.

b) Trọng tâm $G\!\left(0; 4; \dfrac{1}{2}\right)$.

c) Tính khoảng cách từ $G$ đến các đỉnh: $|\overrightarrow{GA}| = |\overrightarrow{GB}| = |\overrightarrow{GC}| = |\overrightarrow{GD}| = \dfrac{\sqrt{29}}{2}$. Vậy mặt cầu ngoại tiếp có tâm $G$, bán kính $R = \dfrac{\sqrt{29}}{2}$:

$$x^2 + (y - 4)^2 + \left(z - \frac{1}{2}\right)^2 = \frac{29}{4}.$$

Khoảng cách từ $G$ đến 4 mặt đều bằng $r = \dfrac{6}{\sqrt{61}}$, nên mặt cầu nội tiếp có tâm $G$ và phương trình:

$$x^2 + (y - 4)^2 + \left(z - \frac{1}{2}\right)^2 = \frac{36}{61}. \quad \square$$

## III. Tứ diện vuông

**Định nghĩa.** *Tứ diện vuông là tứ diện có một góc tam diện ba mặt vuông.*

**Tính chất.** Giả sử $OABC$ là tứ diện vuông với $OA, OB, OC$ đôi một vuông góc và $OA = a, OB = b, OC = c$. Khi đó:
1. Tam giác $ABC$ có ba góc nhọn.
2. Nếu $H$ là trực tâm $\triangle ABC$ thì $OH \perp (ABC)$ và $\dfrac{1}{OH^2} = \dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2}$.
3. Gọi $\alpha, \beta, \gamma$ là góc giữa $OH$ với $OA, OB, OC$ thì $\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1$.
4. $S_{OAB}^2 = S_{HAB} \cdot S_{ABC}$, $S_{OAC}^2 = S_{HAC} \cdot S_{ABC}$, $S_{OBC}^2 = S_{HBC} \cdot S_{ABC}$.
5. $S_{OAB}^2 + S_{OAC}^2 + S_{OBC}^2 = S_{ABC}^2$ *(Định lí Pythagore trong không gian)*.
6. $V_{OABC} = \dfrac{1}{6}abc$ và $S_{\text{tp}} = \dfrac{1}{2}\left(ab + ac + bc + \sqrt{a^2b^2 + b^2c^2 + c^2a^2}\right)$.
7. Nếu $M, N, P$ là trung điểm của $BC, CA, AB$ thì $OMNP$ là tứ diện gần đều và $V_{OMNP} = \dfrac{1}{4}V_{OABC} = \dfrac{1}{24}abc$.

### Thí dụ 4

*Trong không gian $Oxyz$, cho $M(1; 0; 2)$, $N(1; 1; 0)$, $P(0; 1; 2)$.*
*a) Viết phương trình mặt phẳng $(\alpha)$ đi qua $M, N, P$.*
*b) Gọi $A, B, C$ là giao điểm của $(\alpha)$ với $Ox, Oy, Oz$. Tính $V_{OABC}$ và $S_{ABC}$.*
*c) Chứng minh $AP, BM, CN$ đồng quy tại một điểm $G$ và tìm tọa độ $G$.*
*d) Gọi $\varphi_1, \varphi_2, \varphi_3$ là góc giữa $\overrightarrow{OG}$ với $\overrightarrow{OA}, \overrightarrow{OB}, \overrightarrow{OC}$. Chứng minh $\cos^2\varphi_1 + \cos^2\varphi_2 + \cos^2\varphi_3 = 1$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/367/figures/fig-05-hinh4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 4">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Phương trình mặt phẳng $(\alpha)$ là $2x + 2y + z - 4 = 0$, cắt ba trục tọa độ tại $A(2; 0; 0)$, $B(0; 2; 0)$, $C(0; 0; 4)$. Từ đó $V_{OABC} = \dfrac{1}{6} \cdot 2 \cdot 2 \cdot 4 = \dfrac{8}{3}$ và $S_{ABC} = \dfrac{1}{2}\sqrt{4^2 + 8^2 + 8^2} = 6$.

Kiểm tra tọa độ thấy $P, M, N$ lần lượt là trung điểm của $BC, CA, AB$, nên $AP, BM, CN$ là ba trung tuyến của $\triangle ABC$, đồng quy tại trọng tâm $G\!\left(\dfrac{2}{3}; \dfrac{2}{3}; \dfrac{4}{3}\right)$.

Ta có $\overrightarrow{OG} = \dfrac{2}{3}\vec{u}$ với $\vec{u} = (1; 1; 2)$, $|\vec{u}| = \sqrt{6}$. Do đó:

$$\cos\varphi_1 = \frac{1}{\sqrt{6}}, \qquad \cos\varphi_2 = \frac{1}{\sqrt{6}}, \qquad \cos\varphi_3 = \frac{2}{\sqrt{6}} \implies \cos^2\varphi_1 + \cos^2\varphi_2 + \cos^2\varphi_3 = 1. \quad \square$$

### Thí dụ 5

*Trong không gian $Oxyz$, cho $A(a; 0; 0)$, $B(0; b; 0)$, $C(0; 0; c)$ với $a, b, c > 0$.*
*a) Gọi $R, r$ là bán kính mặt cầu ngoại tiếp và nội tiếp tứ diện $OABC$. Chứng minh $\dfrac{2R}{r} \ge 3(1 + \sqrt{3})$.*
*b) Giả sử $a, b, c$ thay đổi nhưng luôn thỏa mãn $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = \dfrac{1}{2}$. Chứng minh $(ABC)$ luôn đi qua một điểm cố định.*

**Lời giải.**
a) Vì $2R = \sqrt{a^2 + b^2 + c^2}$ và $r = \dfrac{3V}{S_{\text{tp}}} = \dfrac{abc}{ab + bc + ca + \sqrt{a^2b^2 + b^2c^2 + c^2a^2}}$, áp dụng bất đẳng thức Cauchy:

$$\frac{2R}{r} = \frac{\sqrt{a^2 + b^2 + c^2}\left(ab + bc + ca + \sqrt{a^2b^2 + b^2c^2 + c^2a^2}\right)}{abc} \ge \frac{\sqrt{3\sqrt[3]{a^2b^2c^2}}\left(3\sqrt[3]{a^2b^2c^2} + \sqrt{3\sqrt[3]{a^4b^4c^4}}\right)}{abc} = 3(1 + \sqrt{3}).$$

b) Phương trình $(ABC)$ là $\dfrac{x}{a} + \dfrac{y}{b} + \dfrac{z}{c} = 1$. Từ giả thiết $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = \dfrac{1}{2} \Rightarrow \dfrac{2}{a} + \dfrac{2}{b} + \dfrac{2}{c} = 1$, nên mặt phẳng $(ABC)$ luôn đi qua điểm cố định $M(2; 2; 2)$. $\square$

### Bài tập ôn tập

1. Cho tứ diện đều $ABCD$ cạnh $a$. Gọi $I, M, N$ lần lượt là trung điểm $AB, AC, CD$. Tính khoảng cách giữa: a) $BM$ và $AN$; b) $AN$ và $CI$.
2. Cho tứ diện gần đều $ABCD$. a) Chứng minh các mặt của tứ diện là những tam giác bằng nhau. b) Gọi $\alpha, \beta, \gamma$ là góc tạo bởi $(ABC), (ACD), (ABD)$ với $(BCD)$. Tìm hệ thức liên hệ giữa $\cos\alpha, \cos\beta, \cos\gamma$.
3. Trong không gian $Oxyz$, cho $A(a; 0; 0)$, $B(0; b; 0)$, $C(0; 0; c)$ với $a, b, c > 0$ và $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 2$. a) Chứng minh $(ABC)$ luôn đi qua một điểm cố định và tìm tọa độ điểm đó. b) Xác định tâm và bán kính $r$ của mặt cầu nội tiếp $OABC$; chứng minh $\dfrac{1}{4} < r \le \dfrac{\sqrt{3}}{2(1 + \sqrt{3})}$.
