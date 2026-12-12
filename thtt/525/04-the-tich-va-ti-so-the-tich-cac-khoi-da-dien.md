---
layout: thtt_article
title: "Thể tích và tỉ số thể tích các khối đa diện trong không gian"
slug: "04-the-tich-va-ti-so-the-tich-cac-khoi-da-dien"
section: "Chuẩn bị cho kỳ thi THPT Quốc gia"
author: "Lê Văn Quý (GV THPT Bình Sơn, Quảng Ngãi)"
issue: 525
month: 3
year: 2021
magazine_pages: "8–15"
pages: "8–15"
lang: vi
permalink: /thtt/525/04-the-tich-va-ti-so-the-tich-cac-khoi-da-dien/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/525/photos/sec-thptqg.webp' | relative_url }}" alt="Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia">
</figure>

Trong phần hình học không gian lớp 12, vấn đề thể tích và tỉ số thể tích của các khối đa diện là rất quan trọng, thường được đề cập trong các kỳ thi HSG cấp tỉnh và thi THPT Quốc gia. Bài viết này giới thiệu với bạn đọc một số kết quả quan trọng và ứng dụng của nó.

## I. Các kết quả quan trọng

**Mệnh đề 1.** *Cho tam giác $ABC$ có trung tuyến $AM$. Một đường thẳng cắt các cạnh $AB, AC$ lần lượt tại $P, Q$ và cắt $AM$ tại $I$. Khi đó ta có:*

a) $\dfrac{AB}{AP} + \dfrac{AC}{AQ} = 2\dfrac{AM}{AI}$.

b) $\dfrac{S_{\triangle APQ}}{S_{\triangle ABC}} = \dfrac{AP \cdot AQ}{AB \cdot AC}$.

*Chứng minh.*

a) Vì $M$ là trung điểm của $BC$ nên ta có:
$$\overrightarrow{AB} + \overrightarrow{AC} = 2\overrightarrow{AM} \Rightarrow \frac{AB}{AP}\overrightarrow{AP} + \frac{AC}{AQ}\overrightarrow{AQ} = 2\frac{AM}{AI}\overrightarrow{AI}.$$

Vì 3 điểm $I, P, Q$ thẳng hàng nên
$$\frac{AB}{AP} + \frac{AC}{AQ} = 2\frac{AM}{AI}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-04-1.svg' | relative_url }}" alt="Hình vẽ Mệnh đề 1: Tam giác ABC có trung tuyến AM và cát tuyến PQ cắt AM tại I">
</figure>

b) Ta có
$$\frac{S_{\triangle APQ}}{S_{\triangle ABC}} = \frac{\dfrac{1}{2}AP \cdot AQ \cdot \sin\widehat{PAQ}}{\dfrac{1}{2}AB \cdot AC \cdot \sin\widehat{BAC}} = \frac{AP \cdot AQ}{AB \cdot AC}.$$

**Mệnh đề 2.** *Cho hình chóp $S.ABC$. Gọi $G$ là trọng tâm tam giác $ABC$. Một mặt phẳng $(P)$ bất kỳ cắt các cạnh $SA, SB, SC$ của hình chóp lần lượt tại $A_1, B_1, C_1$ và cắt $SG$ tại điểm $G_1$. Khi đó:*

a) $\dfrac{SA}{SA_1} + \dfrac{SB}{SB_1} + \dfrac{SC}{SC_1} = 3\dfrac{SG}{SG_1}$.

b) $\dfrac{V_{S.A_1B_1C_1}}{V_{S.ABC}} = \dfrac{SA_1}{SA} \cdot \dfrac{SB_1}{SB} \cdot \dfrac{SC_1}{SC}$.

*Chứng minh.*

a) Vì $G$ là trọng tâm của tam giác $ABC$ nên:
$$\overrightarrow{SA} + \overrightarrow{SB} + \overrightarrow{SC} = 3\overrightarrow{SG} \Rightarrow \frac{SA}{SA_1}\overrightarrow{SA_1} + \frac{SB}{SB_1}\overrightarrow{SB_1} + \frac{SC}{SC_1}\overrightarrow{SC_1} = 3\frac{SG}{SG_1}\overrightarrow{SG_1}.$$
Vì 4 điểm $A_1, B_1, C_1, G_1$ đồng phẳng nên
$$\frac{SA}{SA_1} + \frac{SB}{SB_1} + \frac{SC}{SC_1} = 3\frac{SG}{SG_1}.$$

b) Gọi $H, H_1$ lần lượt là hình chiếu của $A$ và $A_1$ trên $(SBC)$. Khi đó 3 điểm $S, H, H_1$ thẳng hàng. Vì $A_1H_1 \parallel AH$ nên $\dfrac{A_1H_1}{AH} = \dfrac{SA_1}{SA}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-04-2.svg' | relative_url }}" alt="Hình vẽ Mệnh đề 2: Hình chóp S.ABC với trọng tâm G và thiết diện A1B1C1">
</figure>

Áp dụng công thức tính thể tích khối chóp và Mệnh đề 1b, ta có:
$$\frac{V_{S.A_1B_1C_1}}{V_{S.ABC}} = \frac{\dfrac{1}{3}S_{\triangle SB_1C_1} \cdot A_1H_1}{\dfrac{1}{3}S_{\triangle SBC} \cdot AH} = \frac{SA_1}{SA} \cdot \frac{SB_1}{SB} \cdot \frac{SC_1}{SC}.$$

*Nhận xét.* Nếu 3 đường thẳng $a, b, c$ không đồng phẳng và cắt nhau tại $S$. Trên các đường thẳng này lần lượt lấy các cặp điểm $A, A_1;\ B, B_1;\ C, C_1$ (không trùng với $S$) thì kết quả của Mệnh đề 2b vẫn đúng.

**Mệnh đề 3.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Một mặt phẳng $(P)$ thay đổi cắt các cạnh $SA, SB, SC, SD$ của hình chóp lần lượt tại các điểm $A_1, B_1, C_1, D_1$. Đặt $a = \dfrac{SA}{SA_1},\ b = \dfrac{SB}{SB_1},\ c = \dfrac{SC}{SC_1},\ d = \dfrac{SD}{SD_1}$. Khi đó:*

a) $a + c = b + d$.

b) $\dfrac{V_{S.A_1B_1C_1D_1}}{V_{S.ABCD}} = \dfrac{a + b + c + d}{4abcd}$.

*Chứng minh.*

a) Gọi $O$ là tâm của hình bình hành $ABCD$ và $O_1 = A_1C_1 \cap B_1D_1$ thì ba điểm $S, O_1, O$ thẳng hàng. Theo Mệnh đề 1a, ta có:
$$\frac{SA}{SA_1} + \frac{SC}{SC_1} = 2\frac{SO}{SO_1} \quad \text{và} \quad \frac{SB}{SB_1} + \frac{SD}{SD_1} = 2\frac{SO}{SO_1}.$$
Suy ra: $a + c = b + d$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-04-3.svg' | relative_url }}" alt="Hình vẽ Mệnh đề 3: Hình chóp S.ABCD đáy hình bình hành và mặt phẳng cắt tại A1B1C1D1">
</figure>

b) Áp dụng Mệnh đề 2b, ta có:
$$\frac{V_{S.A_1B_1C_1D_1}}{V_{S.ABCD}} = \frac{V_{S.A_1B_1C_1} + V_{S.A_1C_1D_1}}{V_{S.ABCD}} = \frac{V_{S.A_1B_1C_1}}{2V_{S.ABC}} + \frac{V_{S.A_1C_1D_1}}{2V_{S.ACD}}$$
$$= \frac{1}{2}\frac{SA_1 \cdot SB_1 \cdot SC_1}{SA \cdot SB \cdot SC} + \frac{1}{2}\frac{SA_1 \cdot SC_1 \cdot SD_1}{SA \cdot SC \cdot SD} = \frac{1}{2}\frac{SA_1 \cdot SC_1}{SA \cdot SC}\left(\frac{SB_1}{SB} + \frac{SD_1}{SD}\right) = \frac{b + d}{2abcd} = \frac{a + c}{2abcd} = \frac{a + b + c + d}{4abcd}.$$

**Mệnh đề 4.** *Gọi $K$ là một điểm thuộc đáy của hình chóp có đỉnh $O$ và $S$ là diện tích hình chiếu của đáy hình chóp trên mặt phẳng vuông góc với $OK$. Khi đó thể tích của khối chóp này là $V = \dfrac{1}{3}OK \cdot S$.*

*Chứng minh.* Gọi $H$ là hình chiếu của $O$ trên mặt phẳng đáy của hình chóp và $\alpha$ là góc giữa đường thẳng $OK$ và $OH$. Khi đó $\alpha$ là góc giữa mặt phẳng đáy và mặt phẳng vuông góc với đường thẳng $OK$. Ta có:
$$OH = OK \cdot \cos\alpha \quad \text{và} \quad S = S' \cdot \cos\alpha$$
với $S'$ là diện tích đáy của hình chóp. Do đó:
$$V = \frac{1}{3}S' \cdot OH = \frac{1}{3}\frac{S}{\cos\alpha} \cdot \cos\alpha \cdot OK = \frac{1}{3}OK \cdot S.$$

**Mệnh đề 5.** *Trên ba đường thẳng song song lấy các vectơ cùng hướng $\overrightarrow{AA_1}, \overrightarrow{BB_1}, \overrightarrow{CC_1}$. Gọi $S$ là diện tích tam giác thu được khi cắt các đường thẳng này bằng một mặt phẳng vuông góc với chúng. Khi đó thể tích $V$ của khối đa diện lồi $ABCA_1B_1C_1$ là $V = \dfrac{1}{3}(AA_1 + BB_1 + CC_1) \cdot S$.*

*Chứng minh.* Gọi $I$ là trung điểm $A_1B_1$ và $B_2$ là giao điểm của $AI$ và $BB_1$. Ta có $V_{C_1.AA_1I} = V_{C_1.B_2IB_1}$ (vì hai khối chóp này có cùng chiều cao và diện tích đáy bằng nhau). Do đó $V = V_{ABCC_1B_2}$. Gọi $J$ là trung điểm $B_2C_1$ và $C_2$ là giao điểm của $BJ$ và $CC_1$. Ta có:
$$CC_2 = AA_1 + BB_1 + CC_1 \quad \text{và} \quad V_{ABB_2J} = V_{AC_1C_2J}$$
và do đó $V_{ABCC_1B_2} = V_{C_2ABC}$. Vậy $V = V_{C_2ABC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-04-4.svg' | relative_url }}" alt="Hình vẽ Mệnh đề 5: Khối lăng trụ cụt ABCA1B1C1 và phép chuyển thể tích về chóp C2.ABC">
</figure>

Theo Mệnh đề 4, ta có
$$V = V_{C_2ABC} = \frac{1}{3}CC_2 \cdot S = \frac{1}{3}(AA_1 + BB_1 + CC_1) \cdot S.$$

**Mệnh đề 6.** *Cho lăng trụ $ABC.A_1B_1C_1$. Một mặt phẳng $(P)$ thay đổi cắt các cạnh $AA_1, BB_1, CC_1$ của hình lăng trụ lần lượt tại $M, N, P$. Khi đó*
$$\frac{V_{ABC.MNP}}{V_{ABC.A_1B_1C_1}} = \frac{1}{3}\left(\frac{AM}{AA_1} + \frac{BN}{BB_1} + \frac{CP}{CC_1}\right).$$

*Chứng minh.* Gọi $S$ là diện tích tam giác thu được khi cắt lăng trụ bởi một mặt phẳng vuông góc $AA_1$. Áp dụng Mệnh đề 5, ta có:
$$V_{ABC.MNP} = \frac{1}{3}(AM + BN + CP) \cdot S \quad \text{và} \quad V_{ABC.A_1B_1C_1} = \frac{1}{3}(AA_1 + BB_1 + CC_1) \cdot S.$$
Suy ra:
$$\frac{V_{ABC.MNP}}{V_{ABC.A_1B_1C_1}} = \frac{AM + BN + CP}{AA_1 + BB_1 + CC_1}.$$
Do $AA_1 = BB_1 = CC_1$ nên
$$\frac{V_{ABC.MNP}}{V_{ABC.A_1B_1C_1}} = \frac{1}{3}\left(\frac{AM}{AA_1} + \frac{BN}{BB_1} + \frac{CP}{CC_1}\right).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-04-5.svg' | relative_url }}" alt="Hình vẽ Mệnh đề 6: Lăng trụ tam giác ABC.A1B1C1 bị cắt bởi mặt phẳng (MNP)">
</figure>

**Mệnh đề 7.** *Cho hình hộp $ABCD.A_1B_1C_1D_1$. Một mặt phẳng $(P)$ thay đổi cắt các cạnh $AA_1, BB_1, CC_1, DD_1$ của hình hộp lần lượt tại $M, N, P, Q$. Đặt $a = \dfrac{AM}{AA_1},\ b = \dfrac{BN}{BB_1},\ c = \dfrac{CP}{CC_1},\ d = \dfrac{DQ}{DD_1}$. Khi đó:*

a) $a + c = b + d$.

b) $\dfrac{V_{ABCD.MNPQ}}{V_{ABCD.A_1B_1C_1D_1}} = \dfrac{a + b + c + d}{4}$.

*Chứng minh.* Dành cho bạn đọc.

## II. Các thí dụ áp dụng

**Thí dụ 1.** *Cho khối tứ diện $ABCD$ có thể tích $V$. Trên đường trung tuyến $BM$ của tam giác $BCD$ lấy điểm $I$ sao cho $\overrightarrow{BI} = k\overrightarrow{BM}$ với $0 < k < 1$. Mặt phẳng $(P)$ thay đổi chứa $AI$ và cắt các cạnh $BC, BD$ của tam giác $BCD$ lần lượt tại $P, Q$. Tìm giá trị lớn nhất và nhỏ nhất của thể tích khối tứ diện $ABPQ$.*

**Lời giải.** Đặt $\dfrac{BC}{BP} = x;\ \dfrac{BD}{BQ} = y$, với $x, y \ge 1$.

Theo Mệnh đề 1a, ta có
$$\frac{BC}{BP} + \frac{BD}{BQ} = 2\frac{BM}{BI} = \frac{2}{k}, \quad \text{hay } x + y = \frac{2}{k}.$$

Ta có:
$$\frac{V_{ABPQ}}{V} = \frac{BP}{BC} \cdot \frac{BQ}{BD} \Rightarrow V_{ABPQ} = \frac{BP}{BC} \cdot \frac{BQ}{BD} \cdot V = \frac{1}{xy}V = \frac{1}{x\left(\dfrac{2}{k} - x\right)}V.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-04-6.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1: Tứ diện ABCD với trung tuyến BM, điểm I và thiết diện APQ">
</figure>

Với $y \ge 1$ thì $y = \dfrac{2}{k} - x \ge 1 \Rightarrow x \le \dfrac{2 - k}{k}$.

Xét hàm số $f(x) = x\left(\dfrac{2}{k} - x\right)$ với $1 \le x \le \dfrac{2 - k}{k}$.

Ta có $f'(x) = \dfrac{2}{k} - 2x;\ f'(x) = 0 \Leftrightarrow x = \dfrac{1}{k}$.

Bảng biến thiên của $f(x)$ trên $\left[1; \dfrac{2 - k}{k}\right]$:
- Trên $\left(1; \dfrac{1}{k}\right)$: $f'(x) > 0$, $f(x)$ đồng biến từ $\dfrac{2 - k}{k}$ đến $\dfrac{1}{k^2}$.
- Tại $x = \dfrac{1}{k}$: $f'(x) = 0$, $f(x) = \dfrac{1}{k^2}$.
- Trên $\left(\dfrac{1}{k}; \dfrac{2 - k}{k}\right)$: $f'(x) < 0$, $f(x)$ nghịch biến từ $\dfrac{1}{k^2}$ về $\dfrac{2 - k}{k}$.

Từ BBT ta thấy:
- $\min\limits_{\left[1; \frac{2-k}{k}\right]} f(x) = \dfrac{2 - k}{k}$ đạt tại $x = 1$ hoặc $x = \dfrac{2 - k}{k}$.
- $\max\limits_{\left[1; \frac{2-k}{k}\right]} f(x) = \dfrac{1}{k^2}$ đạt tại $x = \dfrac{1}{k}$.

Hơn nữa $f(x)$ liên tục và dương trên $\left[1; \dfrac{2 - k}{k}\right]$ nên:
- $\min V_{ABPQ} = k^2 V$ khi $x = y = \dfrac{1}{k}$ hay $(P)$ chứa $AI$ và song song với $CD$.
- $\max V_{ABPQ} = \dfrac{k}{2 - k}V$ khi $x = 1;\ y = \dfrac{2 - k}{k}$ hoặc $x = \dfrac{2 - k}{k};\ y = 1$ hay $(P) \equiv (AIC)$ hoặc $(P) \equiv (AID)$.

**Thí dụ 2.** *Cho khối chóp $S.ABC$ có thể tích $V$. Gọi $G, G_1$ lần lượt là trọng tâm tam giác $ABC, SBC$. Trên đường trọng tuyến $SG$ của hình chóp lấy điểm $I$ sao cho $\overrightarrow{SI} = k\overrightarrow{SG}$ với $0 < k \le \dfrac{3}{4}$. Mặt phẳng $(P)$ thay đổi chứa $G_1I$ và cắt các cạnh $SA, SB, SC$ lần lượt tại $A_1, B_1, C_1$.*

a) *Chứng minh rằng:* $\dfrac{SB}{SB_1} + \dfrac{SC}{SC_1} = 3$ và $\dfrac{SA}{SA_1} = \dfrac{3 - 3k}{k}$.

b) *Xác định vị trí của $(P)$ để tam giác $SB_1C_1$ có diện tích nhỏ nhất.*

c) *Tìm giá trị lớn nhất và giá trị nhỏ nhất của thể tích khối chóp $S.A_1B_1C_1$.*

**Lời giải.**

a) Gọi $M$ là trung điểm của $BC$ thì $G \in AM,\ G_1 \in SM$ và $SM = \dfrac{3}{2}SG_1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-04-7.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2: Khối chóp S.ABC với trọng tâm G, G1 và mặt phẳng (A1B1C1)">
</figure>

Theo Mệnh đề 1a, ta có $\dfrac{SB}{SB_1} + \dfrac{SC}{SC_1} = 2\dfrac{SM}{SG_1} = 3$.

Mặt khác, theo Mệnh đề 2a, ta có:
$$\frac{SA}{SA_1} + \frac{SB}{SB_1} + \frac{SC}{SC_1} = 3\frac{SG}{SI} = \frac{3}{k} \Rightarrow \frac{SA}{SA_1} = \frac{3 - 3k}{k}.$$

b) Ta có $S_{\triangle SB_1C_1} = \dfrac{1}{2}SB_1 \cdot SC_1 \cdot \sin\widehat{BSC}$. Áp dụng bất đẳng thức Cauchy ta có:
$$9 = \left(\frac{SB}{SB_1} + \frac{SC}{SC_1}\right)^2 \ge 4\frac{SB}{SB_1} \cdot \frac{SC}{SC_1} \Rightarrow SB_1 \cdot SC_1 \ge \frac{4}{9}SB \cdot SC.$$

Do đó $S_{\triangle SB_1C_1} \ge \dfrac{2}{9}SB \cdot SC \cdot \sin\widehat{BSC}$ (không đổi).

Dấu đẳng thức xảy ra $\Leftrightarrow \dfrac{SB}{SB_1} = \dfrac{SC}{SC_1} = \dfrac{3}{2}$. Vậy diện tích tam giác $SB_1C_1$ nhỏ nhất $\Leftrightarrow (P)$ qua $IG_1$ và song song với $BC$.

c) Đặt $\dfrac{SA}{SA_1} = x;\ \dfrac{SB}{SB_1} = y;\ \dfrac{SC}{SC_1} = z$ với $x, y, z \ge 1$. Theo câu a, ta có $y + z = 3$ và $x = \dfrac{3 - 3k}{k}$. Ta có:
$$\frac{V_{S.A_1B_1C_1}}{V} = \frac{SA_1}{SA} \cdot \frac{SB_1}{SB} \cdot \frac{SC_1}{SC} = \frac{1}{xyz} \Rightarrow V_{S.A_1B_1C_1} = \frac{1}{xyz}V = \frac{kV}{(3 - 3k)y(3 - y)}.$$

Với $z \ge 1$ thì $z = 3 - y \ge 1 \Rightarrow y \le 2$. Xét hàm số $f(y) = y(3 - y)$ với $1 \le y \le 2$. Lập bảng biến thiên của hàm số $f(y)$ trên $[1; 2]$ ta tìm được:
- $\min\limits_{[1;2]} f(y) = 2$ đạt tại $y = 1$ hoặc $y = 2$.
- $\max\limits_{[1;2]} f(y) = \dfrac{9}{4}$ đạt tại $y = \dfrac{3}{2}$.

Vì $f(y)$ liên tục và dương trên $[1; 2]$ nên:
- $\min V_{S.A_1B_1C_1} = \dfrac{4kV}{9(3 - 3k)}$ khi $x = \dfrac{3 - 3k}{k},\ y = z = \dfrac{3}{2}$; hay $(P)$ chứa $G_1I$ và $(P) \parallel BC$.
- $\max V_{S.A_1B_1C_1} = \dfrac{kV}{2(3 - 3k)}$ khi $x = \dfrac{3 - 3k}{k};\ y = 1; z = 2$ hoặc $x = \dfrac{3 - 3k}{k};\ y = 2; z = 1$ hay $(P) \equiv (G_1IC)$ hoặc $(P) \equiv (G_1IB)$.

**Thí dụ 3.** *Cho khối chóp $S.ABC$ có thể tích là $V$, $G$ là trọng tâm tam giác $ABC$. Mặt phẳng $(P)$ thay đổi cắt các cạnh $SA, SB, SC$ lần lượt tại $A_1, B_1, C_1$ thỏa mãn đẳng thức $\dfrac{SA}{SA_1} + \dfrac{SB}{SB_1} + \dfrac{SC}{SC_1} = 3k$, với $k$ không đổi và $k > 1$. Gọi $G_1$ là giao điểm của $SG$ với $(P)$; $V_1, V_2, V_3$ lần lượt là thể tích của các khối tứ diện $SA_1B_1G_1,\ SB_1C_1G_1,\ SC_1A_1G_1$. Chứng minh rằng:*

a) *Mặt phẳng $(P)$ luôn đi qua một điểm cố định.*

b) $\sqrt{\dfrac{1}{V_1}} + \sqrt{\dfrac{1}{V_2}} + \sqrt{\dfrac{1}{V_3}} \le 3k\sqrt{\dfrac{3k}{V}}$.

c) $\dfrac{V_{S.A_1B_1C_1}}{V} \ge \dfrac{1}{k^3}$ và $\dfrac{V_{G.A_1B_1C_1}}{V} \ge \dfrac{k - 1}{k^3}$.

**Lời giải.**

a) Theo Mệnh đề 2a, ta có $\dfrac{SA}{SA_1} + \dfrac{SB}{SB_1} + \dfrac{SC}{SC_1} = 3\dfrac{SG}{SG_1}$. Từ giả thiết suy ra $3\dfrac{SG}{SG_1} = 3k \Rightarrow SG_1 = \dfrac{1}{k}SG$ (không đổi). Suy ra $G_1$ cố định. Vậy mặt phẳng $(P)$ luôn đi qua điểm cố định $G_1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-04-8.svg' | relative_url }}" alt="Hình vẽ Thí dụ 3: Khối chóp S.ABC, trọng tâm G và điểm cố định G1">
</figure>

b) Ta có:
$$\sqrt{\frac{V}{3V_1}} = \sqrt{\frac{V_{SABG}}{V_1}} = \sqrt{\frac{SA}{SA_1} \cdot \frac{SB}{SB_1} \cdot \frac{SG}{SG_1}} \le \frac{1}{2}\sqrt{k}\left(\frac{SA}{SA_1} + \frac{SB}{SB_1}\right) \quad (1).$$
Tương tự:
$$\sqrt{\frac{V}{3V_2}} \le \frac{1}{2}\sqrt{k}\left(\frac{SB}{SB_1} + \frac{SC}{SC_1}\right) \quad (2), \qquad \sqrt{\frac{V}{3V_3}} \le \frac{1}{2}\sqrt{k}\left(\frac{SC}{SC_1} + \frac{SA}{SA_1}\right) \quad (3).$$

Cộng ba BĐT $(1), (2)$ và $(3)$ theo vế ta được:
$$\sqrt{\frac{V}{3V_1}} + \sqrt{\frac{V}{3V_2}} + \sqrt{\frac{V}{3V_3}} \le \sqrt{k}\left(\frac{SA}{SA_1} + \frac{SB}{SB_1} + \frac{SC}{SC_1}\right).$$
Suy ra: $\sqrt{\dfrac{1}{V_1}} + \sqrt{\dfrac{1}{V_2}} + \sqrt{\dfrac{1}{V_3}} \le 3k\sqrt{\dfrac{3k}{V}}$.

c) Ta có $\dfrac{V}{V_{S.A_1B_1C_1}} = \dfrac{SA}{SA_1} \cdot \dfrac{SB}{SB_1} \cdot \dfrac{SC}{SC_1} \le \dfrac{1}{27}\left(\dfrac{SA}{SA_1} + \dfrac{SB}{SB_1} + \dfrac{SC}{SC_1}\right)^3 = k^3$. Suy ra $\dfrac{V_{S.A_1B_1C_1}}{V} \ge \dfrac{1}{k^3}$. Dấu "$=$" xảy ra $\Leftrightarrow \dfrac{SA}{SA_1} = \dfrac{SB}{SB_1} = \dfrac{SC}{SC_1} = k$.

Ta lại có $\dfrac{V_{G.A_1B_1C_1}}{V_{S.A_1B_1C_1}} = \dfrac{GG_1}{SG_1} = k - 1,\ \dfrac{V_{S.ABC}}{V_{S.A_1B_1C_1}} = \dfrac{SA}{SA_1}\dfrac{SB}{SB_1}\dfrac{SC}{SC_1}$
$$\Rightarrow \frac{V_{S.ABC}}{V_{G.A_1B_1C_1}} = \frac{1}{k - 1} \cdot \frac{SA}{SA_1}\frac{SB}{SB_1}\frac{SC}{SC_1} \le \frac{1}{27(k - 1)}\left(\frac{SA}{SA_1} + \frac{SB}{SB_1} + \frac{SC}{SC_1}\right)^3 = \frac{k^3}{k - 1}.$$
Vậy $\dfrac{V_{G.A_1B_1C_1}}{V} \ge \dfrac{k - 1}{k^3}$. Dấu "$=$" xảy ra khi $(P)$ đi qua $G_1$ và song song với $(ABC)$.

**Thí dụ 4.** *(Đề thi HSG tỉnh Quảng Ngãi năm học 2020–2021)* *Cho khối chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành, thể tích là $V$. Gọi $M$ là trung điểm cạnh $SA$, $N$ là điểm nằm trên cạnh $SB$ sao cho $SN = 2NB$; mặt phẳng $(\alpha)$ di động qua các điểm $M, N$ và cắt các cạnh $SC, SD$ lần lượt tại $P, Q$. Tính thể tích lớn nhất của khối chóp $S.MNPQ$.*

**Lời giải.** Đặt $\dfrac{SC}{SP} = x;\ \dfrac{SD}{SQ} = y$, với $x, y \ge 1$.

Theo Mệnh đề 3a, ta có:
$$\frac{SA}{SM} + \frac{SC}{SP} = \frac{SB}{SN} + \frac{SD}{SQ} \quad \text{hay} \quad 2 + x = \frac{3}{2} + y \Rightarrow y = x + \frac{1}{2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-04-9.svg' | relative_url }}" alt="Hình vẽ Thí dụ 4: Khối chóp S.ABCD và thiết diện MNPQ">
</figure>

Theo Mệnh đề 3b, ta có:
$$\frac{V_{S.MNPQ}}{V} = \frac{2 + x + \dfrac{3}{2} + y}{4 \cdot 2 \cdot x \cdot \dfrac{3}{2} \cdot y} = \frac{x + 2}{6x^2 + 3x}.$$

Xét hàm số $f(x) = \dfrac{x + 2}{6x^2 + 3x}$ với $x \ge 1$. Ta có $f'(x) = \dfrac{-6x^2 - 24x - 6}{(6x^2 + 3x)^2} < 0,\ \forall x \ge 1$. Vì $f(x)$ liên tục trên $[1; +\infty)$ nên hàm số $f(x)$ nghịch biến trên $[1; +\infty)$. Suy ra $\max\limits_{[1; +\infty)} f(x) = f(1) = \dfrac{1}{3}$.

Từ đó ta có $\dfrac{V_{S.MNPQ}}{V} \le \dfrac{1}{3} \Rightarrow V_{S.MNPQ} \le \dfrac{1}{3}V$.

Vậy $\max V_{S.MNPQ} = \dfrac{1}{3}V$. Dấu "$=$" xảy ra khi và chỉ khi $x = 1, y = \dfrac{3}{2}$ hay $(\alpha) \equiv (MNC)$.

**Thí dụ 5.** *Cho khối hình chóp $S.ABCD$ có thể tích là $V$, đáy $ABCD$ là hình bình hành. Mặt phẳng $(P)$ thay đổi cắt các cạnh $SA, SB, SC, SD$ lần lượt tại $A_1, B_1, C_1, D_1$ thỏa mãn đẳng thức $\dfrac{SA}{SA_1} + \dfrac{SB}{SB_1} + \dfrac{SC}{SC_1} + \dfrac{SD}{SD_1} = 2k$, với $k$ không đổi và $k > 2$. Gọi $V_0, V_1, V_2$ lần lượt là thể tích của khối chóp $S.A_1B_1C_1D_1,\ S.A_1B_1C_1$ và $S.A_1C_1D_1$. Chứng minh rằng:*

a) *Mặt phẳng $(P)$ luôn đi qua một điểm cố định.*

b) $\sqrt[3]{\dfrac{1}{V_1}} + \sqrt[3]{\dfrac{1}{V_2}} \le k\sqrt[3]{\dfrac{2}{V}}$.

c) $\dfrac{8}{k^3} \le \dfrac{V_0}{V} \le \dfrac{k}{2(k - 1)^2}$.

**Lời giải.**

a) Gọi $O = AC \cap BD$ và $O_1 = SO \cap (A_1B_1C_1D_1)$. Theo Mệnh đề 1a, ta có:
$$\frac{SA}{SA_1} + \frac{SC}{SC_1} = \frac{SB}{SB_1} + \frac{SD}{SD_1} = 2\frac{SO}{SO_1} \quad (4).$$
Cùng với đẳng thức đã cho của giả thiết ta có $4\dfrac{SO}{SO_1} = 2k \Rightarrow SO_1 = \dfrac{2SO}{k}$ (không đổi). Suy ra $O_1$ cố định. Vậy $(P)$ luôn đi qua điểm cố định $O_1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-04-10.svg' | relative_url }}" alt="Hình vẽ Thí dụ 5: Khối chóp S.ABCD và điểm cố định O1 trên SO">
</figure>

b) Từ $(4)$ và giả thiết suy ra $\dfrac{SA}{SA_1} + \dfrac{SC}{SC_1} = \dfrac{SB}{SB_1} + \dfrac{SD}{SD_1} = k$. Ta có:
$$\sqrt[3]{\frac{V}{2V_1}} = \sqrt[3]{\frac{V_{S.ABC}}{V_1}} = \sqrt[3]{\frac{SA}{SA_1} \cdot \frac{SB}{SB_1} \cdot \frac{SC}{SC_1}} \le \frac{1}{3}\left(\frac{SA}{SA_1} + \frac{SB}{SB_1} + \frac{SC}{SC_1}\right) \quad (5).$$
Tương tự:
$$\sqrt[3]{\frac{V}{2V_2}} \le \frac{1}{3}\left(\frac{SA}{SA_1} + \frac{SC}{SC_1} + \frac{SD}{SD_1}\right) \quad (6).$$
Cộng hai BĐT $(5)$ và $(6)$ theo vế ta được:
$$\sqrt[3]{\frac{V}{2V_1}} + \sqrt[3]{\frac{V}{2V_2}} \le \frac{1}{3}\left(2k + \frac{SA}{SA_1} + \frac{SC}{SC_1}\right) = k.$$
Suy ra $\sqrt[3]{\dfrac{1}{V_1}} + \sqrt[3]{\dfrac{1}{V_2}} \le k\sqrt[3]{\dfrac{2}{V}}$.

c) Đặt $\dfrac{SA}{SA_1} = a;\ \dfrac{SB}{SB_1} = b;\ \dfrac{SC}{SC_1} = c;\ \dfrac{SD}{SD_1} = d$, với $a, b, c, d \ge 1$. Ta có $a + b + c + d = 2k$ và $a + c = b + d = k$. Theo Mệnh đề 3b, ta có $\dfrac{V_0}{V} = \dfrac{a + b + c + d}{4abcd} = \dfrac{k}{2abcd}$.

Theo bất đẳng thức Cauchy ta có: $2k = a + b + c + d \ge 4\sqrt[4]{abcd} \Rightarrow abcd \le \dfrac{k^4}{16}$. Do đó $\dfrac{V_0}{V} \ge \dfrac{8}{k^3}$. Dấu "$=$" xảy ra khi $a = b = c = d = \dfrac{k}{2}$.

Mặt khác vì $a, b, c, d \ge 1$ và $a + c = b + d = k$ nên $1 \le a, b, c, d \le k - 1$. Do đó:
$$ac = a(k - a) = (a - 1)(k - 1 - a) + k - 1 \ge k - 1 > 0.$$
Tương tự: $bd \ge k - 1 > 0 \Rightarrow abcd \ge (k - 1)^2 > 0$. Do đó $\dfrac{V_0}{V} \le \dfrac{k}{2(k - 1)^2}$. Dấu "$=$" xảy ra khi
$$(a, b, c, d) \in \{ (1, 1, k - 1, k - 1); (1, k - 1, k - 1, 1); (k - 1, 1, 1, k - 1); (k - 1, k - 1, 1, 1) \}.$$

**Thí dụ 6.** *Cho hình chóp $S.ABCD$, có $SA = a$, $(P)$ là mặt phẳng qua $A$ và vuông góc với $SA$. Gọi $B_1, C_1, D_1$ lần lượt là hình chiếu của $B, C, D$ lên $(P)$. Biết diện tích tứ giác $AB_1C_1D_1$ bằng $4a^2$. Tính thể tích của khối chóp $S.ABCD$ theo $a$.*

**Lời giải.** Áp dụng Mệnh đề 4, ta có:
$$V_{S.ABCD} = \frac{1}{3}S_{AB_1C_1D_1} \cdot SA = \frac{1}{3} \cdot 4a^2 \cdot a = \frac{4a^3}{3}.$$

**Thí dụ 7.** *Cho hình chóp $S.ABC$ và điểm $M$ tùy ý nằm trong tam giác $ABC$. Ba đường thẳng qua $M$ song song với $SA, SB, SC$ lần lượt cắt các mặt $(SBC), (SCA), (SAB)$ tại $A_1, B_1, C_1$.*

a) *Chứng minh rằng:* $\dfrac{SA}{MA_1} + \dfrac{SB}{MB_1} + \dfrac{SC}{MC_1} \ge 9$.

b) *Xác định vị trí của điểm $M$ để thể tích khối chóp $M.A_1B_1C_1$ nhận giá trị lớn nhất.*

**Lời giải.**

a) Kéo dài $AM, BM, CM$ cắt các cạnh $BC, CA, AB$ lần lượt tại $X, Y, Z$. Khi đó các điểm $A_1, B_1, C_1$ lần lượt thuộc $SX, SY, SZ$. Theo định lý Thales ta có:
$$\frac{MA_1}{SA} + \frac{MB_1}{SB} + \frac{MC_1}{SC} = \frac{XM}{XA} + \frac{YM}{YB} + \frac{ZM}{ZC}.$$
Mà $\dfrac{XM}{XA} + \dfrac{YM}{YB} + \dfrac{ZM}{ZC} = \dfrac{S_{\triangle MBC}}{S_{\triangle ABC}} + \dfrac{S_{\triangle MCA}}{S_{\triangle ABC}} + \dfrac{S_{\triangle MAB}}{S_{\triangle ABC}} = 1$. Do đó $\dfrac{MA_1}{SA} + \dfrac{MB_1}{SB} + \dfrac{MC_1}{SC} = 1$.

Áp dụng BĐT Cauchy ta có:
$$\left(\frac{SA}{MA_1} + \frac{SB}{MB_1} + \frac{SC}{MC_1}\right)\left(\frac{MA_1}{SA} + \frac{MB_1}{SB} + \frac{MC_1}{SC}\right) \ge 9 \Rightarrow \frac{SA}{MA_1} + \frac{SB}{MB_1} + \frac{SC}{MC_1} \ge 9.$$

b) Xét phép tịnh tiến theo vectơ $\overrightarrow{MS}$. Ta thấy $T_{\overrightarrow{MS}}: M.A_1B_1C_1 \mapsto S.A_2B_2C_2$ với $A_2, B_2, C_2$ lần lượt là ảnh của $A_1, B_1, C_1$ qua phép tịnh tiến theo vectơ $\overrightarrow{MS}$. Do đó $A_2, B_2, C_2$ lần lượt thuộc tia đối của các tia $SA, SB, SC$ tương ứng và $SA_2 = MA_1;\ SB_2 = MB_1;\ SC_2 = MC_1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-04-11.svg' | relative_url }}" alt="Hình vẽ Thí dụ 7: Phép tịnh tiến khối chóp M.A1B1C1 thành S.A2B2C2">
</figure>

Vậy hai hình chóp $M.A_1B_1C_1$ và $S.A_2B_2C_2$ bằng nhau. Suy ra $V_{M.A_1B_1C_1} = V_{S.A_2B_2C_2}$. Ta có:
$$\frac{V_{M.A_1B_1C_1}}{V_{S.ABC}} = \frac{V_{S.A_2B_2C_2}}{V_{S.ABC}} = \frac{SA_2}{SA}\frac{SB_2}{SB}\frac{SC_2}{SC} = \frac{MA_1}{SA}\frac{MB_1}{SB}\frac{MC_1}{SC} \le \frac{1}{27}\left(\frac{MA_1}{SA} + \frac{MB_1}{SB} + \frac{MC_1}{SC}\right)^3 = \frac{1}{27}$$
$$\Rightarrow V_{M.A_1B_1C_1} \le \frac{1}{27}V_{S.ABC}.$$
Dấu "$=$" xảy ra $\Leftrightarrow \dfrac{MA_1}{SA} = \dfrac{MB_1}{SB} = \dfrac{MC_1}{SC} = \dfrac{1}{3} \Leftrightarrow \dfrac{XM}{XA} = \dfrac{YM}{YB} = \dfrac{ZM}{ZC} = \dfrac{1}{3}$, hay $M$ là trọng tâm tam giác $ABC$.

**Thí dụ 8.** *Cho khối chóp $S.ABC$ có thể tích $V$. $M$ là một điểm bất kỳ nằm trong khối chóp. Một mặt phẳng $(P)$ tùy ý qua $M$ và cắt các cạnh $SA, SB, SC$ lần lượt tại $A_1, B_1, C_1$. Đặt $V_A, V_B, V_C$ lần lượt là thể tích các khối chóp $S.MBC;\ S.MCA;\ S.MAB$. Chứng minh rằng:*

a) $V = \dfrac{SA}{SA_1}V_A + \dfrac{SB}{SB_1}V_B + \dfrac{SC}{SC_1}V_C$.

b) $V_{MABC} = \dfrac{AA_1}{SA_1}V_A + \dfrac{BB_1}{SB_1}V_B + \dfrac{CC_1}{SC_1}V_C$.

**Lời giải.**

a) Ta có: $\dfrac{V_{S.A_1B_1M}}{V_{S.ABM}} = \dfrac{SA_1}{SA} \cdot \dfrac{SB_1}{SB} \Rightarrow V_{S.A_1B_1M} = \dfrac{SA_1}{SA} \cdot \dfrac{SB_1}{SB}V_C\ (7)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-04-12.svg' | relative_url }}" alt="Hình vẽ Thí dụ 8: Khối chóp S.ABC với điểm M bên trong và mặt phẳng (A1B1C1)">
</figure>

Tương tự: $V_{S.B_1C_1M} = \dfrac{SB_1}{SB} \cdot \dfrac{SC_1}{SC}V_A\ (8)$;\quad $V_{S.C_1A_1M} = \dfrac{SC_1}{SC} \cdot \dfrac{SA_1}{SA}V_B\ (9)$.

Cộng các đẳng thức $(7), (8)$ và $(9)$ theo vế ta được:
$$V_{S.A_1B_1C_1} = \frac{SA_1}{SA} \cdot \frac{SB_1}{SB}V_C + \frac{SB_1}{SB} \cdot \frac{SC_1}{SC}V_A + \frac{SC_1}{SC} \cdot \frac{SA_1}{SA}V_B.$$

Mặt khác, $\dfrac{V_{S.A_1B_1C_1}}{V} = \dfrac{SA_1}{SA} \cdot \dfrac{SB_1}{SB} \cdot \dfrac{SC_1}{SC}$ nên
$$V_{S.A_1B_1C_1} = \frac{SC}{SC_1} \cdot \frac{V_{S.A_1B_1C_1}}{V}V_C + \frac{SA}{SA_1} \cdot \frac{V_{S.A_1B_1C_1}}{V}V_A + \frac{SB}{SB_1} \cdot \frac{V_{S.A_1B_1C_1}}{V}V_B.$$
Suy ra: $V = \dfrac{SA}{SA_1}V_A + \dfrac{SB}{SB_1}V_B + \dfrac{SC}{SC_1}V_C$.

b) Ta có:
$$V_{MABC} = V - (V_A + V_B + V_C) = \frac{SA}{SA_1}V_A + \frac{SB}{SB_1}V_B + \frac{SC}{SC_1}V_C - (V_A + V_B + V_C) = \frac{AA_1}{SA_1}V_A + \frac{BB_1}{SB_1}V_B + \frac{CC_1}{SC_1}V_C.$$

**Thí dụ 9 (OLP 30/4/2001).** *Cho lăng trụ đứng $ABC.A'B'C'$ có $BC \le CA \le AB$. Các điểm $M, N, P$ lần lượt di động trên các đoạn $AA', BB', CC'$ sao cho $AM \ge BN \ge CP$ và tỉ số diện tích xung quanh của lăng trụ cụt $A'B'C'.MNP$ và $ABC.MNP$ bằng $2021$. Tìm giá trị lớn nhất của tỉ số $\dfrac{V_{A'B'C'.MNP}}{V_{ABC.MNP}}$.*

**Lời giải.** Để cho gọn ta đặt $AM = x,\ BN = y,\ CP = z;\ AB = c,\ BC = a,\ CA = b$ và $AA' = l$ với $0 < a \le b \le c,\ l \ge x \ge y \ge z \ge 0$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-04-13.svg' | relative_url }}" alt="Hình vẽ Thí dụ 9: Lăng trụ đứng ABC.A'B'C' và thiết diện MNP">
</figure>

Gọi $S, S'$ lần lượt là diện tích xung quanh của hai lăng trụ $ABC.MNP,\ A'B'C'.MNP$. Ta có:
$$S = \frac{x + y}{2}c + \frac{y + z}{2}a + \frac{z + x}{2}b \quad \text{và} \quad S' + S = (a + b + c)l.$$

Theo giả thiết thì $\dfrac{S'}{S} = 2021$ nên $S' + S = 2022S$
$$\Leftrightarrow (a + b + c)l = 2022\left(\frac{x + y}{2}c + \frac{y + z}{2}a + \frac{z + x}{2}b\right) \Leftrightarrow (a + b + c)l = 1011\left[(x + y)c + (y + z)a + (z + x)b\right].$$

Theo Mệnh đề 5, ta có:
$$\frac{V_{A'B'C'.MNP}}{V_{ABC.MNP}} = \frac{\dfrac{1}{3}(l - x + l - y + l - z)S_{\triangle ABC}}{\dfrac{1}{3}(x + y + z)S_{\triangle ABC}} = \frac{3l}{x + y + z} - 1.$$

Ta có:
$$\frac{3l}{x + y + z} = \frac{3033\left[(x + y)c + (y + z)a + (z + x)b\right]}{(x + y + z)(a + b + c)} = \frac{3033\left[(x + y + z)(b + c) - (b - a)y - (c - a)z\right]}{(x + y + z)(a + b + c)}$$
$$\le \frac{3033(x + y + z)(b + c)}{(x + y + z)(a + b + c)} = \frac{3033(b + c)}{a + b + c} \Rightarrow \frac{V_{A'B'C'.MNP}}{V_{ABC.MNP}} \le \frac{3033(b + c)}{a + b + c} - 1.$$

Dấu "$=$" xảy ra $\Leftrightarrow x = \dfrac{(a + b + c)l}{1011(b + c)},\ y = z = 0$.

Vậy $\max \dfrac{V_{A'B'C'.MNP}}{V_{ABC.MNP}} = \dfrac{3033(b + c)}{a + b + c} - 1$.

**Thí dụ 10 (Trường hợp đặc biệt của bài toán IMO 1964).** *Cho tứ diện $ABCD$, $D_0$ là trọng tâm tam giác $ABC$, các đường thẳng song song với $DD_0$ và lần lượt qua $A, B, C$ tương ứng cắt các mặt phẳng $(BCD), (CDA), (ABD)$ tại $A_0, B_0, C_0$. Chứng minh rằng $V_{D.ABC} = \dfrac{1}{3}V_{D_0.A_0B_0C_0}$.*

**Lời giải.** Gọi $M = AD_0 \cap BC,\ N = BD_0 \cap AC,\ P = CD_0 \cap AB$ và $d_1, d_2, d_3$ là các đường thẳng song song với $DD_0$ và lần lượt qua $A, B, C$. Khi đó $A_0 = d_1 \cap MD,\ B_0 = d_2 \cap ND,\ C_0 = d_3 \cap PD$.

Ta có:
$$\frac{V_{D.MNP}}{V_{D.A_0B_0C_0}} = \frac{DM}{DA_0} \cdot \frac{DN}{DB_0} \cdot \frac{DP}{DC_0} = \frac{D_0M}{D_0A} \cdot \frac{D_0N}{D_0B} \cdot \frac{D_0P}{D_0C} = \frac{1}{8}$$
(vì $D_0$ là trọng tâm tam giác $ABC$). Mà $V_{DMNP} = \dfrac{1}{4}V_{D.ABC}$, do đó $V_{D.A_0B_0C_0} = 2V_{D.ABC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-04-14.svg' | relative_url }}" alt="Hình vẽ Thí dụ 10: Tứ diện ABCD và lăng trụ tam giác ABC.A0B0C0">
</figure>

Mặt khác, $\dfrac{DD_0}{AA_0} = \dfrac{MD_0}{MA} = \dfrac{1}{3} \Rightarrow AA_0 = 3DD_0$. Tương tự: $BB_0 = CC_0 = 3DD_0$. Do đó $ABC.A_0B_0C_0$ là một lăng trụ tam giác $\Rightarrow (ABC) \parallel (A_0B_0C_0)$.

Gọi $D_1 = DD_0 \cap (A_0B_0C_0)$, khi đó $D_0D_1 = AA_0$ và $D_0D_1 \parallel AA_0$
$$\Rightarrow \frac{d(D_0, (A_0B_0C_0))}{d(D, (A_0B_0C_0))} = \frac{D_0D_1}{DD_1} = \frac{3}{2} \Rightarrow V_{D_0.A_0B_0C_0} = \frac{3}{2}V_{D.A_0B_0C_0} = \frac{3}{2} \cdot 2V_{D.ABC} = 3V_{D.ABC}.$$
Vậy $V_{D.ABC} = \dfrac{1}{3}V_{D_0.A_0B_0C_0}$.

## III. Bài tập tự luyện

**Bài 1.** Cho hình chóp $S.ABCD$ có đáy là hình bình hành và có thể tích là $V$. Gọi $P$ là điểm trên cạnh $SC$ sao cho $SC = kSP$, với $k > 1$. Một mặt phẳng $(\alpha)$ qua $AP$ cắt hai cạnh $SB$ và $SD$ lần lượt tại $M$ và $N$. Gọi $V_1$ là thể tích của khối chóp $S.AMPN$. Chứng minh rằng:
$$\frac{2}{k(k + 1)} \le \frac{V_1}{V} \le \frac{k + 1}{2k^2}.$$

**Bài 2.** Cho khối chóp $S.ABC$ có thể tích là $V$, $G$ là trọng tâm tam giác $ABC$. Mặt phẳng $(P)$ thay đổi cắt các cạnh $SA, SB, SC$ lần lượt tại $A_1, B_1, C_1$ thỏa mãn đẳng thức $\dfrac{SA}{SA_1} + \dfrac{SB}{SB_1} + \dfrac{SC}{SC_1} = 3k$, với $k$ không đổi và $k > 1$. Gọi $G_1$ là giao điểm của $SG$ với $(P)$; $V_1, V_2, V_3$ lần lượt là thể tích của các khối tứ diện $SA_1B_1G_1,\ SB_1C_1G_1,\ SC_1A_1G_1$. Chứng minh rằng:
$$\sqrt[3]{\frac{1}{V_1}} + \sqrt[3]{\frac{1}{V_2}} + \sqrt[3]{\frac{1}{V_3}} \le 3k\sqrt[3]{\frac{3}{V}}.$$

**Bài 3.** Cho tứ diện $ABCD$. Hai điểm $M, N$ lần lượt di động trên hai đoạn thẳng $BC$ và $BD$ sao cho $2\dfrac{BC}{BM} + 3\dfrac{BD}{BN} = 10$. Chứng minh rằng
$$\frac{6}{25} \le \frac{V_{ABMN}}{V_{ABCD}} \le \frac{3}{8}.$$

**Bài 4.** Cho tứ diện đều $ABCD$ có cạnh bằng $1$. Hai điểm $M, N$ lần lượt di động trên hai cạnh $AB, AC$ sao cho $(DMN) \perp (ABC)$. Hãy tính giá trị $T$ là tích giá trị nhỏ nhất và giá trị lớn nhất của thể tích khối đa diện $ADMN$.

**Bài 5.** Cho khối tứ diện $SABC$ có thể tích $V$. Một mặt phẳng $(P)$ bất kỳ đi qua trọng tâm $G$ của tứ diện $SABC$ cắt các cạnh $SA, SB, SC$ lần lượt tại $A_1, B_1, C_1$.

a) Chứng minh rằng $\dfrac{SA}{SA_1} + \dfrac{SB}{SB_1} + \dfrac{SC}{SC_1} = 4$.

b) Tìm giá trị nhỏ nhất của thể tích khối chóp $S.A_1B_1C_1$.
