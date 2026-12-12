---
layout: thtt_article
title: "Tổng quát hóa bài toán giao điểm của mặt phẳng với các đường thẳng chứa cạnh bên của hình chóp tứ giác"
slug: 11-tong-quat-hoa-bai-toan-giao-diem-cua-mat-phang-voi-cac-duong-thang-chua-canh-ben-cua-hinh-chop-tu-giac
section: "Bạn đọc tìm tòi"
author: "Lê Xuân Vinh (Tổ dân phố Phan Bội Châu 2, TTr. Diên Khánh, Diên Khánh, Khánh Hòa)"
issue: 501
month: "03"
year: 2019
magazine_pages: "37–43"
pages: [39, 40, 41, 42, 43, 44, 45]
lang: vi
permalink: /thtt/501/11-tong-quat-hoa-bai-toan-giao-diem-cua-mat-phang-voi-cac-duong-thang-chua-canh-ben-cua-hinh-chop-tu-giac/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/501/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Mục Bạn đọc tìm tòi">
</figure>

### 1. Bài toán giao điểm với hình chóp tứ giác

#### 1.1. Đặt vấn đề

**Bài toán gốc.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành tâm $O$. Mặt phẳng $(\alpha)$ cắt các cạnh $SA, SB, SC, SD$ lần lượt tại $A', B', C', D'$. Khi đó:*

$$\frac{SA}{SA'} + \frac{SC}{SC'} = \frac{SB}{SB'} + \frac{SD}{SD'}.$$

Ta mở rộng kết quả này cho trường hợp đáy $ABCD$ là tứ giác lồi tùy ý và các giao điểm $A', B', C', D'$ thuộc các *đường thẳng* chứa cạnh bên.

#### 1.2. Bài toán mở rộng

**Bài toán mở rộng.** *Cho hình chóp $S.ABCD$, $O = AC \cap BD$ với $\dfrac{AO}{AC} = t$, $\dfrac{BO}{BD} = s$. Mặt phẳng $(\alpha)$ cắt các đường thẳng $SA, SB, SC, SD$ lần lượt tại $A', B', C', D'$ (khác $S$). Đặt $a = \dfrac{\overline{SA'}}{\overline{SA}}$, $b = \dfrac{\overline{SB'}}{\overline{SB}}$, $c = \dfrac{\overline{SC'}}{\overline{SC}}$, $d = \dfrac{\overline{SD'}}{\overline{SD}}$. Khi đó:*

$$\frac{1 - t}{a} + \frac{t}{c} = \frac{1 - s}{b} + \frac{s}{d}.$$

<figure class="thtt-fig">
<img src="{{ '/public/thtt/501/figures/hinh-27-chop-mo-rong.svg' | relative_url }}" alt="Hình chóp S.ABCD bị cắt bởi mặt phẳng (A'B'C'D') với tâm giao O và O'">
<figcaption>Hình vẽ chứng minh Bài toán mở rộng (phần 1).</figcaption>
</figure>

**Chứng minh.** Gọi $O' = A'C' \cap B'D' \in (SAC) \cap (SBD) = SO$. Áp dụng định lí Menelaus cho $\triangle SAC$ và $\triangle SAO$ với cát tuyến $A'C'K$ ($K = A'C' \cap AC$):

$$\frac{\overline{KC}}{\overline{KA}} = \frac{\overline{A'S}}{\overline{A'A}} \cdot \frac{\overline{C'C}}{\overline{C'S}} \quad (1), \qquad \frac{\overline{KO}}{\overline{KA}} = \frac{\overline{A'S}}{\overline{A'A}} \cdot \frac{\overline{O'O}}{\overline{O'S}} \quad (2).$$

Vì $O$ nằm trên đoạn $AC$ với $\dfrac{AO}{AC} = t$, ta có $t\overline{KC} + (1 - t)\overline{KA} = \overline{KO} \Rightarrow \dfrac{\overline{KC}}{\overline{KA}} = \dfrac{t - 1}{t} + \dfrac{1}{t}\dfrac{\overline{KO}}{\overline{KA}} \quad (3)$.

Thay $(1), (2)$ vào $(3)$ và rút gọn theo $a, c$ thu được:

$$\frac{\overline{SO}}{\overline{SO'}} = \frac{1 - t}{a} + \frac{t}{c}. \qquad (*)$$

Tương tự trong $\triangle SBD$ và $\triangle SBO$ thu được:

$$\frac{\overline{SO}}{\overline{SO'}} = \frac{1 - s}{b} + \frac{s}{d}. \qquad (**)$$

Từ $(*)$ và $(**)$ suy ra $\dfrac{1 - t}{a} + \dfrac{t}{c} = \dfrac{1 - s}{b} + \dfrac{s}{d}$. $\square$

#### 1.3. Một số áp dụng

- **Bài toán 1.3.1.** Với $t = \dfrac{1}{2}, s = \dfrac{2}{3}, a = \dfrac{1}{3}, b = -\dfrac{1}{2}, c = \dfrac{4}{3}$, thay vào công thức mở rộng tìm được $d = \dfrac{16}{61}$.
- **Bài toán 1.3.2.** Khi $ABCD$ là hình bình hành thì $t = s = \dfrac{1}{2}$, công thức trở về $\dfrac{SA}{SA'} + \dfrac{SC}{SC'} = \dfrac{SB}{SB'} + \dfrac{SD}{SD'}$.
- **Bài toán 1.3.3.** Cho $S_{ABD} = 3S_{BCD}, S_{ABC} = 2S_{ACD}$; $M$ là trung điểm $SA$, $SP = 2PC$, $N \in SB$. Tìm điều kiện của $b = \dfrac{\overline{SN}}{\overline{SB}}$ để $(MNP)$ cắt cạnh $SD$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/501/figures/hinh-28-chop-133.svg' | relative_url }}" alt="Hình chóp S.ABCD với mặt phẳng (MNPQ) cho Bài toán 1.3.3">
<figcaption>Hình vẽ Bài toán 1.3.3.</figcaption>
</figure>

*Giải:* $t = \dfrac{3}{4}, s = \dfrac{2}{3}, a = \dfrac{1}{2}, c = \dfrac{2}{3} \Rightarrow d = \dfrac{16b}{39b - 8}$. Điểm $Q \in SD \Leftrightarrow 0 \le d \le 1 \Leftrightarrow \dfrac{8}{23} \le b \le 1$.

- **Bài toán 1.3.4.** Cho $\overrightarrow{AD} = \dfrac{3}{2}\overrightarrow{BC}$, $\overrightarrow{SM} = 2\overrightarrow{SA}$, $\overrightarrow{SN} = \dfrac{1}{5}\overrightarrow{SB}$, $\overrightarrow{SP} = \dfrac{5}{4}\overrightarrow{SC}$. Tính $d = \dfrac{\overline{SQ}}{\overline{SD}}$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/501/figures/hinh-29-chop-134-135.svg' | relative_url }}" alt="Hình chóp S.ABCD cắt bởi (MNPQ) cho Bài toán 1.3.4 và 1.3.5">
<figcaption>Hình vẽ Bài toán 1.3.4 (trái) và Bài toán 1.3.5 (phải).</figcaption>
</figure>

*Giải:* $t = \dfrac{3}{5}, s = \dfrac{2}{5}, a = 2, b = \dfrac{1}{5}, c = \dfrac{5}{4} \Rightarrow d = -\dfrac{5}{29}$.

- **Bài toán 1.3.5.** Cho $\overrightarrow{AD} = 3\overrightarrow{BC}$, $\overrightarrow{SA} = 2\overrightarrow{SM}$, $2\overrightarrow{SB} = 3\overrightarrow{SN}$, $5\overrightarrow{SP} = 3\overrightarrow{SC}$. Tính tỉ số thể tích $\dfrac{V_2}{V_1}$ khi $(MNP)$ chia $S.ABCD$.

*Giải:* $t = \dfrac{3}{4}, s = \dfrac{1}{4}, a = \dfrac{1}{2}, b = \dfrac{2}{3}, c = \dfrac{3}{5} \Rightarrow d = \dfrac{2}{5}$. Ta có $V_{S.ABC} = \dfrac{V}{4}, V_{S.ACD} = \dfrac{3V}{4}$, suy ra $V_{S.MNP} = \dfrac{V}{20}, V_{S.MPQ} = \dfrac{9V}{100} \Rightarrow V_1 = \dfrac{7V}{50} \Rightarrow \dfrac{V_2}{V_1} = \dfrac{43}{7}$.

### 2. Bài toán giao điểm và tỉ lệ thể tích với hình lăng trụ đáy tứ giác lồi

#### 2.1. Hai bổ đề hình thang

<figure class="thtt-fig">
<img src="{{ '/public/thtt/501/figures/hinh-30-bo-de-hinh-thang.svg' | relative_url }}" alt="Hình thang ABCD minh họa Bổ đề 1 và Bổ đề 2">
<figcaption>Hình vẽ Bổ đề 1 (trái) và Bổ đề 2 (phải).</figcaption>
</figure>

- **Bổ đề 1.** Cho hình thang $ABCD$ ($AD \parallel BC$), $M \in AB, N \in CD$ với $MN \parallel AD$. Khi đó $\overline{MN} = \dfrac{AM}{AB}\overline{BC} + \dfrac{BM}{AB}\overline{AD}$.
- **Bổ đề 2.** Cho hình thang $ABCD$ ($AD \parallel BC$), $M \in BD, N \in AC$ với $MN \parallel AD$. Khi đó $\overline{MN} = \dfrac{DM}{BD}\overline{BC} + \dfrac{BM}{BD}\overline{DA}$.

#### 2.2. Bài toán mở rộng cho lăng trụ tứ giác

**Bài toán mở rộng.** *Cho lăng trụ $ABCD.A'B'C'D'$ có đáy $ABCD$ là tứ giác lồi, $O = AC \cap BD$, $O' = A'C' \cap B'D'$, $t = \dfrac{AO}{AC}, s = \dfrac{BO}{BD}$. Bốn điểm đồng phẳng $M, N, P, Q$ lần lượt thuộc các đường thẳng $AA', BB', CC', DD'$ với $a = \dfrac{\overline{AM}}{\overline{AA'}}, b = \dfrac{\overline{BN}}{\overline{BB'}}, c = \dfrac{\overline{CP}}{\overline{CC'}}, d = \dfrac{\overline{DQ}}{\overline{DD'}}$. Khi đó:*

i) $(1 - t)a + tc = (1 - s)b + sd$.

ii) Nếu $0 \le a, b, c, d \le 1$ thì

$$\frac{V_{ABCD.MNPQ}}{V_{ABCD.A'B'C'D'}} = \frac{1}{3s}\left[(1 - t + ts)a + (2s - 1)b + (s + t - ts)c\right].$$

<figure class="thtt-fig">
<img src="{{ '/public/thtt/501/figures/hinh-31-lang-tru-mo-rong.svg' | relative_url }}" alt="Hình lăng trụ tứ giác ABCD.A'B'C'D' cắt bởi mặt phẳng (MNPQ) với giao điểm J trên OO'">
<figcaption>Hình vẽ chứng minh Bài toán mở rộng cho lăng trụ.</figcaption>
</figure>

**Chứng minh.**
i) Gọi $J = MP \cap NQ \in OO'$. Áp dụng Bổ đề 1 (nếu $\overline{AM}\cdot\overline{CP} > 0$) hoặc Bổ đề 2 (nếu $\overline{AM}\cdot\overline{CP} < 0$) cho hình thang $ACPM$ thu được $\dfrac{\overline{OJ}}{\overline{OO'}} = (1 - t)a + tc$. Tương tự $\dfrac{\overline{OJ}}{\overline{OO'}} = (1 - s)b + sd$, suy ra đpcm.

ii) Chia khối lăng trụ thành hai lăng trụ tam giác $ABC.A'B'C'$ (tỉ số thể tích $s$) và $ACD.A'C'D'$ (tỉ số thể tích $1 - s$):

$$\frac{V_{ABCD.MNPQ}}{V} = \frac{(a + b + c)s}{3} + \frac{(a + c + d)(1 - s)}{3}.$$

Thay $d = \dfrac{(1 - t)a + tc - (1 - s)b}{s}$ từ câu i) vào, ta được công thức cần chứng minh. $\square$

#### 2.3. Một số áp dụng

- **Bài toán 2.3.1 (Hình hộp):** $t = s = \dfrac{1}{2}$ cho $AM + CP = BN + DQ$ và $\dfrac{V_{ABCD.MNPQ}}{V} = \dfrac{AM + CP}{2AA'} = \dfrac{AM + BN + CP + DQ}{4AA'}$.
- **Bài toán 2.3.2 (Lăng trụ tam giác):** Coi $D \equiv C$ ($t = s = 1$) cho $\dfrac{V_{ABC.MNP}}{V_{ABC.A'B'C'}} = \dfrac{AM + BN + CP}{3AA'}$.
- **Bài toán 2.3.3:** Lăng trụ có $\overrightarrow{AD} = 3\overrightarrow{BC}$ ($t = \dfrac{3}{4}, s = \dfrac{1}{4}$), $a = c = \dfrac{1}{2}, b = \dfrac{3}{5} \Rightarrow d = \dfrac{1}{5}$ và $\dfrac{V_{ABCD.MNPQ}}{V_{A'B'C'D'.MNPQ}} = \dfrac{13}{17}$.
- **Bài toán 2.3.4:** Cho $OA = 4OC, OD = 2OB$ ($t = \dfrac{4}{5}, s = \dfrac{1}{3}$), $a = -\dfrac{1}{3}, b = 0, c = \dfrac{2}{3} \Rightarrow d = \dfrac{7}{5}$.
- **Bài toán 2.3.5:** Cho $AO = 2OC, BO = OD$ ($t = \dfrac{2}{3}, s = \dfrac{1}{2}$), $a = \dfrac{1}{2}, c = \dfrac{2}{3}$, $N \in KB'$ ($\dfrac{2}{9} \le b \le 1$). Khi đó $d = \dfrac{11}{9} - b \in \left[\dfrac{2}{9}; 1\right]$ và $\dfrac{V_{ABCD.MNPQ}}{V} = \dfrac{16}{27}$ không phụ thuộc vị trí của $N$.
- **Bài toán 2.3.6:** Cho $t = \dfrac{1}{2}, s = \dfrac{1}{3}$, $a = c = \dfrac{1}{3}$, $0 \le b \le \dfrac{3}{8}$. Khi đó $d = 1 - 2b$ và $\dfrac{V_{ABCD.MNPQ}}{V} = \dfrac{4}{9} - \dfrac{b}{3}$, đạt giá trị lớn nhất $\dfrac{4}{9}$ khi $N \equiv B$ ($b = 0$) và nhỏ nhất $\dfrac{23}{72}$ khi $b = \dfrac{3}{8}$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/501/figures/hinh-32-lang-tru-ap-dung.svg' | relative_url }}" alt="Minh họa các bài toán áp dụng lăng trụ 2.3.3 – 2.3.6">
<figcaption>Minh họa cắt lăng trụ tứ giác trong các bài toán áp dụng.</figcaption>
</figure>
