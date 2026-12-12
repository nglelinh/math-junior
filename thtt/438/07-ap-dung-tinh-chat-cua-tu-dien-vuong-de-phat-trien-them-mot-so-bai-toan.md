---
layout: thtt_article
title: "Áp dụng tính chất của tứ diện vuông để phát triển thêm một số bài toán"
slug: "07-ap-dung-tinh-chat-cua-tu-dien-vuong-de-phat-trien-them-mot-so-bai-toan"
section: "Bạn đọc tìm tòi"
author: "Phạm Phương Liên (GV THPT chuyên Nguyễn Trãi, TP. Hải Dương)"
issue: 438
month: "12"
year: 2013
magazine_pages: "12–14, tiếp 30"
pages: "12–14, tiếp 30"
lang: vi
permalink: /thtt/438/07-ap-dung-tinh-chat-cua-tu-dien-vuong-de-phat-trien-them-mot-so-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

## I. MỘT SỐ TÍNH CHẤT CƠ BẢN CỦA KHỐI TỨ DIỆN VUÔNG

Cho tứ diện vuông $OABC$ có $OA, OB, OC$ vuông góc với nhau từng đôi một và $OA = a, OB = b, OC = c$. Khi đó:
1. Tam giác $ABC$ có ba góc nhọn.
2. Hình chiếu vuông góc của điểm $O$ lên mặt phẳng $(ABC)$ là trực tâm $H$ của tam giác $ABC$ và $\dfrac{1}{OH^2} = \dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2}$.
3. $S_{OBC}^2 = S_{HBC} \cdot S_{ABC};\; S_{OAC}^2 = S_{HAC} \cdot S_{ABC};\; S_{OAB}^2 = S_{HAB} \cdot S_{ABC}$.
4. $S_{OBC}^2 + S_{OAC}^2 + S_{OAB}^2 = S_{ABC}^2$.
5. $V_{OABC} = \dfrac{1}{6}abc$. Nếu $M, N, P$ là trung điểm của các cạnh $AB, BC, CA$ khi đó tứ diện $OMNP$ là tứ diện gần đều và $V_{OMNP} = \dfrac{1}{4}V_{OABC} = \dfrac{1}{24}abc$.
6. Gọi $\alpha, \beta, \gamma$ thứ tự là các góc tạo bởi $OH$ với $OA, OB, OC$ thì $\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1$.

## II. THÊM MỘT SỐ BÀI TOÁN CHO KHỐI TỨ DIỆN VUÔNG

**Bài toán 1.** *Cho tứ diện $OABC$ có $OA, OB, OC$ vuông góc với nhau từng đôi một, $OA = a, OB = b, OC = c$.*
*1) Gọi $A, B, C$ là ba góc của tam giác $ABC$. Chứng minh rằng $a^2\tan A = b^2\tan B = c^2\tan C$.*
*2) Vẽ các đường phân giác của các góc $AOB, BOC, COA$ theo thứ tự là $Ox, Oy, Oz$. Chứng minh rằng $\widehat{xOy} = \widehat{yOz} = \widehat{zOx} = 60^\circ$.*

**Lời giải.**
1) Gọi giao điểm của $CH$ với $AB$ là $D$. Ta có

$$\tan A = \frac{CD}{AD} = \frac{CD \cdot AB}{AD \cdot AB} = \frac{2S_{ABC}}{OA^2}$$

từ đó suy ra $2S_{ABC} = a^2\tan A$, tương tự $2S_{ABC} = b^2\tan B = c^2\tan C$, suy ra đpcm.

2) (h. 1) Giả sử $Ox, Oy, Oz$ cắt $AB, BC, CA$ lần lượt ở $P, Q, R$. Không giảm tính tổng quát, giả sử $c = \min\{a, b, c\}$. Khi đó ta đặt $OA' = OB' = OC = c$; $Ox, Oy, Oz$ cắt $A'B', B'C, CA'$ lần lượt tại $P', Q', R'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/figures/fig-07-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1">
  <figcaption>Hình 1</figcaption>
</figure>

Dễ dàng chứng minh tứ diện $OP'Q'R'$ là tứ diện đều nên $\widehat{P'OQ'} = \widehat{Q'OR'} = \widehat{R'OP'} = 60^\circ$, hay $\widehat{xOy} = \widehat{yOz} = \widehat{zOx} = 60^\circ$. $\blacksquare$

**Bài toán 2.** *Cho tứ diện $OABC$ có $OA, OB, OC$ vuông góc với nhau từng đôi một và $OA = a, OB = b, OC = c$. Gọi $O_1$ là điểm nằm trong tam giác $ABC$. Khoảng cách từ $O_1$ đến ba mặt phẳng $OBC, OAC, OAB$ lần lượt là $a_1, b_1, c_1$. Tính $a, b, c$ theo $a_1, b_1, c_1$ sao cho:*
*1) Thể tích khối tứ diện $OABC$ nhỏ nhất.*
*2) Tổng $a + b + c$ nhỏ nhất.*

**Lời giải.**
1) Theo tính chất 5 ta có $V_{OABC} = \dfrac{1}{6}abc$ và

$$V_{OABC} = V_{O_1OBC} + V_{O_1OAC} + V_{O_1OAB} = \frac{1}{6}bca_1 + \frac{1}{6}acb_1 + \frac{1}{6}abc_1.$$

Suy ra $abc = bca_1 + acb_1 + abc_1 \Leftrightarrow \dfrac{a_1}{a} + \dfrac{b_1}{b} + \dfrac{c_1}{c} = 1$.

Áp dụng BĐT Cauchy cho ba số dương ta có

$$1 \ge 27 \cdot \frac{a_1b_1c_1}{abc} \Rightarrow V_{OABC} = \frac{1}{6}abc \ge \frac{9}{2}a_1b_1c_1.$$

Vậy giá trị nhỏ nhất của $V_{OABC}$ là $\dfrac{9}{2}a_1b_1c_1$ khi $\dfrac{a_1}{a} = \dfrac{b_1}{b} = \dfrac{c_1}{c} = \dfrac{1}{3} \Leftrightarrow a = 3a_1;\; b = 3b_1;\; c = 3c_1$.

2) Theo BĐT Bunyakovsky, ta có

$$\left(\sqrt{a_1} + \sqrt{b_1} + \sqrt{c_1}\right)^2 \le (a + b + c)\left(\frac{a_1}{a} + \frac{b_1}{b} + \frac{c_1}{c}\right).$$

Từ đó ta có $a + b + c \ge \left(\sqrt{a_1} + \sqrt{b_1} + \sqrt{c_1}\right)^2$, đẳng thức xảy ra khi

$$\begin{cases} a = \sqrt{a_1}\left(\sqrt{a_1} + \sqrt{b_1} + \sqrt{c_1}\right) \\ b = \sqrt{b_1}\left(\sqrt{a_1} + \sqrt{b_1} + \sqrt{c_1}\right) \\ c = \sqrt{c_1}\left(\sqrt{a_1} + \sqrt{b_1} + \sqrt{c_1}\right). \end{cases} \quad \blacksquare$$

**Bài toán 3.** *Tứ diện $OABC$ có $OA, OB, OC$ vuông góc với nhau từng đôi một.*
*1) Gọi $M, N, P$ lần lượt trung điểm của các cạnh $AB, BC, CA$; $\alpha, \beta, \gamma$ lần lượt là góc phẳng của các nhị diện $(MN), (NP), (PM)$ của tứ diện $OMNP$. Chứng minh rằng $\cos\alpha + \cos\beta + \cos\gamma = 1$.*
*2) Cho $OA + OB = OC$. Chứng minh rằng tổng các góc phẳng ở đỉnh $C$ của tứ diện $OABC$ bằng $90^\circ$.*

**Lời giải.**
1) Gọi $H$ là hình chiếu vuông góc của $O$ lên mặt phẳng $(ABC)$ thì $H$ là trực tâm của tam giác $ABC$ có ba góc nhọn, do đó $H$ nằm trong tam giác $ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/figures/fig-07-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán 3a">
  <figcaption>Hình 2</figcaption>
</figure>

- *Trường hợp 1.* $H$ nằm trong tam giác $MNP$ (h. 2). Khi đó

$$S_{HMN} + S_{HNP} + S_{HPM} = S_{MNP} \Leftrightarrow S_{OMN}\cos\alpha + S_{ONP}\cos\beta + S_{OPM}\cos\gamma = S_{MNP}.$$

Ta chứng minh được $\triangle OMN = \triangle ONP = \triangle OPM = \triangle MNP$ (c.c.c) nên $\cos\alpha + \cos\beta + \cos\gamma = 1$.
- *Trường hợp 2.* $H$ không nằm trong tam giác $MNP$. Giả sử $H$ nằm trong tam giác $AMP$, khi đó

$$S_{HMN} + S_{HNP} - S_{HPM} = S_{MNP} \Leftrightarrow \cos\alpha + \cos\beta - \cos(\pi - \gamma) = 1 \Leftrightarrow \cos\alpha + \cos\beta + \cos\gamma = 1.$$

2) Đặt $\widehat{ACB} = \alpha_1,\; \widehat{ACO} = \alpha_2,\; \widehat{BCO} = \alpha_3$. Trong mặt phẳng $(OAB)$, trên tia đối của $AO$ đặt $AE = OB$, trên tia đối của $BO$ đặt $BF = OA$. Dựng hình vuông $OEIF$ (h. 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/figures/fig-07-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bài toán 3b">
  <figcaption>Hình 3</figcaption>
</figure>

Ta có hai tam giác vuông $COA$ và $IFB$ bằng nhau nên $\alpha_2 = \widehat{BIF}$ và $CA = IB$. Tương tự hai tam giác vuông $COB$ và $IEA$ bằng nhau nên $\alpha_3 = \widehat{AIE}$ và $CB = IA$. Do $CA = IB, CB = IA$ và $AB$ chung nên $\triangle CAB = \triangle IBA$ (c.c.c), do đó $\alpha_1 = \widehat{AIB}$. Vậy $\alpha_1 + \alpha_2 + \alpha_3 = \widehat{AIB} + \widehat{BIF} + \widehat{AIE} = 90^\circ$. $\blacksquare$

**Bài toán 4.** *Cho tứ diện $OABC$ có $OA, OB, OC$ vuông góc với nhau từng đôi một. Gọi $\alpha, \beta, \gamma$ là các góc phẳng của nhị diện cạnh $AB, BC, CA$ của tứ diện $OABC$. Chứng minh rằng*

$$\frac{\sin^2\alpha}{1 + \sin\beta\sin\gamma} + \frac{\sin^2\beta}{1 + \sin\alpha\sin\gamma} + \frac{\sin^2\gamma}{1 + \sin\alpha\sin\beta} \ge \frac{6}{5}.$$

**Lời giải.** (h. 4) Gọi hình chiếu của $O$ lên mặt phẳng $(ABC)$ là $H$ thì $H$ là trực tâm tam giác $ABC$. Gọi giao điểm của $AH$ với $BC$ là $A'$, theo định lí ba đường vuông góc thì $OA' \perp BC$ nên $\widehat{OA'H} = \beta$. Tương tự $\widehat{OC'H} = \alpha,\; \widehat{OB'H} = \gamma$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/figures/fig-07-hinh-4.svg' | relative_url }}" alt="Hình 4 — Bài toán 4">
  <figcaption>Hình 4</figcaption>
</figure>

Do $OA \perp (OBC)$ nên tam giác $AOA'$ vuông tại $O$ có $OH$ là đường cao nên $\beta = \widehat{AOH}$, tương tự $\alpha = \widehat{COH},\; \gamma = \widehat{BOH}$. Theo tính chất 6 thì $\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1 \Leftrightarrow \sin^2\alpha + \sin^2\beta + \sin^2\gamma = 2$.

Ta có $\sin\beta\sin\gamma \le \dfrac{\sin^2\beta + \sin^2\gamma}{2}$ nên

$$\frac{\sin^2\alpha}{1 + \sin\beta\sin\gamma} \ge \frac{2\sin^2\alpha}{2 + \sin^2\beta + \sin^2\gamma} = \frac{2\sin^2\alpha}{4 - \sin^2\alpha} = \frac{8}{4 - \sin^2\alpha} - 2.$$

Tương tự cho hai phân thức còn lại. Từ đó, áp dụng BĐT $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} \ge \dfrac{9}{x + y + z}$:

$$VT + 6 \ge 8\left(\frac{1}{4 - \sin^2\alpha} + \frac{1}{4 - \sin^2\beta} + \frac{1}{4 - \sin^2\gamma}\right) \ge 8 \cdot \frac{9}{12 - (\sin^2\alpha + \sin^2\beta + \sin^2\gamma)} = \frac{36}{5}.$$

Vậy $VT \ge \dfrac{36}{5} - 6 = \dfrac{6}{5}$ (đpcm). $\blacksquare$

**Bài toán 5.** *Cho tứ diện $OABC$ có $OA, OB, OC$ vuông góc với nhau từng đôi một. Gọi $H$ trực tâm tam giác $ABC$. Bên trong tam giác $ABC$ lấy điểm $P$ ($P \neq H$). Chứng minh rằng*

$$\frac{AP^2}{AO^2} + \frac{BP^2}{BO^2} + \frac{CP^2}{CO^2} = \frac{HP^2}{HO^2} + 2.$$

**Lời giải.** Chọn hệ trục tọa độ như (h. 5), đặt $OA = a, OB = b, OC = c$. Phương trình mp $(ABC)$: $\dfrac{x}{a} + \dfrac{y}{b} + \dfrac{z}{c} = 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/figures/fig-07-hinh-5.svg' | relative_url }}" alt="Hình 5 — Bài toán 5">
  <figcaption>Hình 5</figcaption>
</figure>

Gọi $P(x_0; y_0; z_0)$, do $P \in (ABC)$ nên $\dfrac{x_0}{a} + \dfrac{y_0}{b} + \dfrac{z_0}{c} = 1$. Ta có

$$\frac{AP^2}{AO^2} = \frac{(a - x_0)^2 + y_0^2 + z_0^2}{a^2} = \frac{OP^2}{a^2} - \frac{2x_0}{a} + 1. \tag{1}$$

Tương tự $\dfrac{BP^2}{BO^2} = \dfrac{OP^2}{b^2} - \dfrac{2y_0}{b} + 1$ $(2)$ và $\dfrac{CP^2}{CO^2} = \dfrac{OP^2}{c^2} - \dfrac{2z_0}{c} + 1$ $(3)$.

Từ (1), (2), (3) và tính chất 2 ($\dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2} = \dfrac{1}{OH^2}$) ta có

$$\frac{AP^2}{AO^2} + \frac{BP^2}{BO^2} + \frac{CP^2}{CO^2} = OP^2\left(\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}\right) - 2\left(\frac{x_0}{a} + \frac{y_0}{b} + \frac{z_0}{c}\right) + 3 = \frac{OP^2}{OH^2} + 1 = \frac{HP^2 + OH^2}{OH^2} + 1 = \frac{HP^2}{HO^2} + 2 \quad (\text{đpcm}). \quad \blacksquare$$

## BÀI TẬP ĐỀ NGHỊ

**1.** Cho tứ diện $OABC$ có $OA, OB, OC$ vuông góc với nhau từng đôi một. Chứng minh rằng:
1) $(AB + BC + CA)^2 \le 6(OA^2 + OB^2 + OC^2)$;
2) $S_{OAB} + S_{OBC} + S_{OAC} \le \sqrt{3}S_{ABC}$. Đẳng thức xảy ra khi nào?

**2.** Cho tứ diện $OABC$ có $OA, OB, OC$ vuông góc với nhau từng đôi một, $H$ trực tâm tam giác $ABC$, $O_1$ là tâm đường tròn ngoại tiếp tam giác $ABC$. Chứng minh rằng

$$\frac{O_1H^2}{OH^2} + 2 = \frac{1}{4\cos A\cos B\cos C}$$

trong đó $A, B, C$ là độ lớn ba góc của tam giác $ABC$.

**3.** Gọi $\alpha, \beta, \gamma$ là số đo các nhị diện cạnh $AB, BC, AC$ của tứ diện $OABC$ có $OA, OB, OC$ vuông góc với nhau từng đôi một. Chứng minh rằng:
1) $\cot\alpha\cot\beta\cot\gamma \le \dfrac{\sqrt{2}}{4}$;
2) $\dfrac{\sin\alpha + \sin\beta + \sin\gamma}{\sin\alpha\sin\beta\sin\gamma} \ge \dfrac{9}{2}$.

**4.** Cho tứ diện $OABC$ có $OA, OB, OC$ vuông góc với nhau từng đôi một. Gọi $\alpha, \beta, \gamma$ lần lượt là các góc tạo bởi đường cao $OH$ của tứ diện với $OA, OB, OC$. Chứng minh rằng:
1) $\dfrac{\cos\alpha + \cos\beta}{\cos^2\gamma} + \dfrac{\cos\beta + \cos\gamma}{\cos^2\alpha} + \dfrac{\cos\gamma + \cos\alpha}{\cos^2\beta} \ge 6\sqrt{3}$;
2) $(2\cot^2\alpha + 1)(2\cot^2\beta + 1)(2\cot^2\gamma + 1) \ge 64\cot^2\alpha\cot^2\beta\cot^2\gamma$.
