---
layout: thtt_article
title: "Tổng quát hoá bài toán giao điểm của mặt phẳng với các đường thẳng chứa cạnh bên của hình chóp tứ giác"
slug: "11-tong-quat-hoa-bai-toan-giao-diem-hinh-chop-va-lang-tru"
section: "Bạn đọc tìm tòi"
author: "Lê Xuân Vinh (Tổ dân phố Phan Bội Châu 2, TTr. Diên Khánh, Diên Khánh, Khánh Hoà)"
issue: 501
month: 3
year: 2019
magazine_pages: "37–43"
lang: vi
permalink: /thtt/501/11-tong-quat-hoa-bai-toan-giao-diem-hinh-chop-va-lang-tru/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

### 1. Đặt vấn đề

Trong một số tài liệu toán ở bậc THPT, chúng ta đã gặp bài toán quen thuộc sau:

**Bài toán gốc.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành tâm $O$. Mặt phẳng $(\alpha)$ cắt các cạnh $SA, SB, SC, SD$ lần lượt tại $A', B', C', D'$. Khi đó ta có:*
$$\frac{SA}{SA'} + \frac{SC}{SC'} = \frac{SB}{SB'} + \frac{SD}{SD'}.$$

Liệu rằng chúng ta có thể mở rộng kết quả trên cho trường hợp đáy $ABCD$ là một tứ giác lồi tùy ý và các giao điểm $A', B', C', D'$ thuộc đường thẳng chứa các cạnh bên?

### 2. Bài toán mở rộng (Hình chóp tứ giác)

**Bài toán mở rộng.** *Cho hình chóp $S.ABCD$, $O$ là giao điểm của $AC$ và $BD$ và $\dfrac{AO}{AC} = t$, $\dfrac{BO}{BD} = s$. Mặt phẳng $(\alpha)$ cắt đường thẳng $SA, SB, SC, SD$ lần lượt tại $A', B', C', D'$ (khác $S$). Đặt $\dfrac{\overline{SA'}}{\overline{SA}} = a$, $\dfrac{\overline{SB'}}{\overline{SB}} = b$, $\dfrac{\overline{SC'}}{\overline{SC}} = c$, $\dfrac{\overline{SD'}}{\overline{SD}} = d$. Khi đó:*
$$\frac{1 - t}{a} + \frac{t}{c} = \frac{1 - s}{b} + \frac{s}{d}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-11-h1.svg' | relative_url }}" alt="Hình chóp S.ABCD và mặt phẳng (A'B'C'D')">
</figure>

**Chứng minh.** Ta có $SO = (SAC) \cap (SBD)$. Gọi $O'$ là giao điểm của $A'C'$ và $B'D'$, suy ra $O' \in SO$.

Áp dụng định lí Menelaus trong $\triangle SAC$ với cát tuyến $A'C'K$ ($K = A'C' \cap AC$) và trong $\triangle SAO$ với cát tuyến $A'O'K$:
$$\frac{\overline{KC}}{\overline{KA}} = \frac{\overline{A'S}}{\overline{A'A}} \cdot \frac{\overline{C'C}}{\overline{C'S}} \quad (1); \qquad \frac{\overline{KO}}{\overline{KA}} = \frac{\overline{A'S}}{\overline{A'A}} \cdot \frac{\overline{O'O}}{\overline{O'S}} \quad (2).$$
Từ $\overline{KC} = \overline{KO} + (1 - t)\overline{AC}$ và $\overline{KA} = \overline{KO} - t\overline{AC}$ suy ra $t\overline{KC} + (1 - t)\overline{KA} = \overline{KO} \Rightarrow \dfrac{\overline{KC}}{\overline{KA}} = \dfrac{t - 1}{t} + \dfrac{1}{t} \cdot \dfrac{\overline{KO}}{\overline{KA}}$. (3)

Từ (1), (2), (3) và biến đổi theo $a, c$ ta được:
$$\frac{\overline{SO}}{\overline{SO'}} = \frac{1 - t}{a} + \frac{t}{c}. \quad (*)$$
Tương tự trong $\triangle SBD$ và $\triangle SBO$ ta thu được:
$$\frac{\overline{SO}}{\overline{SO'}} = \frac{1 - s}{b} + \frac{s}{d}. \quad (**)$$
Từ $(*)$ và $(**)$ suy ra $\dfrac{1 - t}{a} + \dfrac{t}{c} = \dfrac{1 - s}{b} + \dfrac{s}{d}$. $\square$

### 3. Một số áp dụng cho hình chóp

**Bài toán 1.3.1.** *Cho hình chóp $S.ABCD$, $O = AC \cap BD$, $t = \dfrac{AO}{AC} = \dfrac{1}{2}$, $s = \dfrac{BO}{BD} = \dfrac{2}{3}$. Biết $a = \dfrac{1}{3}, b = -\dfrac{1}{2}, c = \dfrac{4}{3}$. Tính tỉ số $d = \dfrac{\overline{SD'}}{\overline{SD}}$.*

**Lời giải.** Thay vào công thức mở rộng: $\dfrac{1 - \frac{1}{2}}{\frac{1}{3}} + \dfrac{\frac{1}{2}}{\frac{4}{3}} = \dfrac{1 - \frac{2}{3}}{-\frac{1}{2}} + \dfrac{\frac{2}{3}}{d} \Rightarrow d = \dfrac{16}{61}$.

**Bài toán 1.3.2.** *Đáy $ABCD$ là hình bình hành tâm $O$, $(\alpha)$ cắt cạnh bên $SA, SB, SC, SD$ tại $A', B', C', D'$. Chứng minh $\dfrac{SA}{SA'} + \dfrac{SC}{SC'} = \dfrac{SB}{SB'} + \dfrac{SD}{SD'}$.*

**Lời giải.** Với $t = s = \dfrac{1}{2}$, công thức mở rộng cho ngay kết quả bài toán gốc.

**Bài toán 1.3.3.** *Cho hình chóp $S.ABCD$ có $S_{ABD} = 3S_{BCD}$, $S_{ABC} = 2S_{ACD}$. $M$ là trung điểm $SA$, $P \in SC$ với $SP = 2PC$, $N \in SB$ ($N \ne S$). Tìm điều kiện của $\dfrac{\overline{SN}}{\overline{SB}}$ để $(MNP)$ cắt cạnh $SD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-11-h2.svg' | relative_url }}" alt="Hình chóp S.ABCD và mặt phẳng (MNP) Bài toán 1.3.3">
</figure>

**Lời giải.** Ta có $t = \dfrac{AO}{AC} = \dfrac{3}{4}$, $s = \dfrac{BO}{BD} = \dfrac{2}{3}$, $a = \dfrac{1}{2}, c = \dfrac{2}{3}, b = \dfrac{\overline{SN}}{\overline{SB}}$. Gọi $d = \dfrac{\overline{SQ}}{\overline{SD}}$, công thức mở rộng cho $d = \dfrac{16b}{39b - 8}$. Điểm $Q$ thuộc cạnh $SD$ khi $0 \le d \le 1 \iff \dfrac{8}{23} \le b \le 1$.

**Bài toán 1.3.4.** *Cho hình chóp $S.ABCD$, $O = AC \cap BD$, $\overrightarrow{AD} = \dfrac{3}{2}\overrightarrow{BC}$. $M, N, P$ thỏa $\overrightarrow{SM} = 2\overrightarrow{SA}, \overrightarrow{SN} = \dfrac{1}{5}\overrightarrow{SB}, \overrightarrow{SP} = \dfrac{5}{4}\overrightarrow{SC}$. Gọi $Q = (MNP) \cap SD$. Tính $\dfrac{\overline{SQ}}{\overline{SD}}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-11-h3.svg' | relative_url }}" alt="Hình chóp S.ABCD Bài toán 1.3.4">
</figure>

**Lời giải.** Từ $\overrightarrow{AD} = \dfrac{3}{2}\overrightarrow{BC}$ suy ra $t = \dfrac{3}{5}, s = \dfrac{2}{5}$. Với $a = 2, b = \dfrac{1}{5}, c = \dfrac{5}{4}$, công thức mở rộng cho $d = -\dfrac{5}{29}$.

**Bài toán 1.3.5.** *Cho hình chóp $S.ABCD$ có $\overrightarrow{AD} = 3\overrightarrow{BC}$. $M, N, P$ thỏa $\overrightarrow{SA} = 2\overrightarrow{SM}, 2\overrightarrow{SB} = 3\overrightarrow{SN}, 5\overrightarrow{SP} = 3\overrightarrow{SC}$. Mặt phẳng $(MNP)$ chia khối chóp thành hai khối đa diện có thể tích $V_1$ (chứa đỉnh $S$) và $V_2$. Tính tỉ số $\dfrac{V_2}{V_1}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-11-h4.svg' | relative_url }}" alt="Hình chóp S.ABCD Bài toán 1.3.5">
</figure>

**Lời giải.** Ta có $t = \dfrac{3}{4}, s = \dfrac{1}{4}$, $a = \dfrac{1}{2}, b = \dfrac{2}{3}, c = \dfrac{3}{5} \Rightarrow d = \dfrac{2}{5}$. Đặt $V = V_{S.ABCD}$, khi đó $V_{S.ABC} = \dfrac{V}{4}$, $V_{S.ACD} = \dfrac{3V}{4}$. Tính được $V_{S.MNP} = \dfrac{V}{20}$, $V_{S.MPQ} = \dfrac{9V}{100} \Rightarrow V_1 = \dfrac{7V}{50}$, suy ra $\dfrac{V_2}{V_1} = \dfrac{43}{7}$.

---

### 4. Bài toán giao điểm, tính tỉ lệ thể tích với hình lăng trụ có đáy là tứ giác lồi

**Bài toán gốc 2.1.** Cho lăng trụ tam giác $ABC.A'B'C'$, $M, N, P$ thuộc các cạnh $AA', BB', CC'$. Khi đó $\dfrac{V_{ABC.MNP}}{V_{ABC.A'B'C'}} = \dfrac{AM + BN + CP}{3AA'}$.

**Bài toán gốc 2.2.** Cho hình hộp $ABCD.A'B'C'D'$, $M, N, P, Q$ đồng phẳng trên $AA', BB', CC', DD'$. Khi đó $\dfrac{V_{ABCD.MNPQ}}{V_{ABCD.A'B'C'D'}} = \dfrac{AM + BN + CP + DQ}{4AA'} = \dfrac{AM + CP}{2AA'} = \dfrac{BN + DQ}{2AA'}$.

Để tổng quát hóa, ta thiết lập hai bổ đề về hình thang:

- **Bổ đề 1.** *Cho hình thang $ABCD$ ($AD \parallel BC$), $M \in AB, N \in CD$ sao cho $MN \parallel AD$. Khi đó $\overline{MN} = \dfrac{AM}{AB}\cdot\overline{BC} + \dfrac{BM}{AB}\cdot\overline{AD}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-11-h5.svg' | relative_url }}" alt="Hình thang ABCD Bổ đề 1">
</figure>

- **Bổ đề 2.** *Cho hình thang $ABCD$ ($AD \parallel BC$), $M \in BD, N \in AC$ sao cho $MN \parallel AD$. Khi đó $\overline{MN} = \dfrac{DM}{BD}\cdot\overline{BC} + \dfrac{BM}{BD}\cdot\overline{DA}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-11-h6.svg' | relative_url }}" alt="Hình thang ABCD Bổ đề 2">
</figure>

**Bài toán mở rộng (Lăng trụ).** *Cho hình lăng trụ $ABCD.A'B'C'D'$ có đáy $ABCD$ là tứ giác lồi. Gọi $O, O'$ lần lượt là giao điểm của $AC$ và $BD$, $A'C'$ và $B'D'$. Đặt $t = \dfrac{AO}{AC}, s = \dfrac{BO}{BD}$. $M, N, P, Q$ đồng phẳng lần lượt thuộc các đường thẳng $AA', BB', CC', DD'$. Đặt $a = \dfrac{\overline{AM}}{\overline{AA'}}, b = \dfrac{\overline{BN}}{\overline{BB'}}, c = \dfrac{\overline{CP}}{\overline{CC'}}, d = \dfrac{\overline{DQ}}{\overline{DD'}}$. Khi đó:*
- i) $(1 - t)a + tc = (1 - s)b + sd$.
- ii) Nếu $0 \le a, b, c, d \le 1$ thì:
$$\frac{V_{ABCD.MNPQ}}{V_{ABCD.A'B'C'D'}} = \frac{1}{3s}\left[(1 - t + ts)a + (2s - 1)b + (s + t - ts)c\right].$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-11-h7.svg' | relative_url }}" alt="Hình lăng trụ tứ giác lồi ABCD.A'B'C'D' và thiết diện MNPQ">
</figure>

**Chứng minh.** i) Gọi $J = MP \cap NQ = MP \cap OO'$. Áp dụng Bổ đề 1 (khi $\overline{AM}\cdot\overline{CP} > 0$) hoặc Bổ đề 2 (khi $\overline{AM}\cdot\overline{CP} < 0$) cho hình thang $ACPM$ thu được $\dfrac{\overline{OJ}}{\overline{OO'}} = (1 - t)a + tc$. Tương tự $\dfrac{\overline{OJ}}{\overline{OO'}} = (1 - s)b + sd$, suy ra đpcm.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-11-h8.svg' | relative_url }}" alt="Trường hợp AM và CP ngược hướng">
</figure>

ii) Chia khối $ABCD.MNPQ$ thành $ABC.MNP$ và $ACD.MPQ$:
$$\frac{V_{ABCD.MNPQ}}{V_{ABCD.A'B'C'D'}} = \frac{(a + b + c)s}{3} + \frac{(a + c + d)(1 - s)}{3}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-11-h9.svg' | relative_url }}" alt="Phân chia thể tích khối lăng trụ cụt ABCD.MNPQ">
</figure>

Thay $d = \dfrac{(1 - t)a + tc - (1 - s)b}{s}$ từ (i) vào ta thu được công thức (ii). $\square$

### Một số áp dụng cho hình lăng trụ

**Bài toán 2.3.1.** *Hình hộp $ABCD.A'B'C'D'$ ($t = s = \dfrac{1}{2}$).* Công thức cho $AM + CP = BN + DQ$ và $\dfrac{V_{ABCD.MNPQ}}{V_{ABCD.A'B'C'D'}} = \dfrac{AM + CP}{2AA'} = \dfrac{AM + BN + CP + DQ}{4AA'}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-11-h10.svg' | relative_url }}" alt="Hình hộp ABCD.A'B'C'D' Bài toán 2.3.1">
</figure>

**Bài toán 2.3.2.** *Lăng trụ tam giác $ABC.A'B'C'$* (xem $D \equiv C$, tức $t = s = 1$): công thức cho $\dfrac{V_{ABC.MNP}}{V_{ABC.A'B'C'}} = \dfrac{AM + BN + CP}{3AA'}$.

**Bài toán 2.3.3.** *Lăng trụ $ABCD.A'B'C'D'$ có $\overrightarrow{AD} = 3\overrightarrow{BC}$; $M, P$ là trung điểm $AA', CC'$; $5\overrightarrow{BN} = 3\overrightarrow{BB'}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-11-h11.svg' | relative_url }}" alt="Lăng trụ Bài toán 2.3.3">
</figure>

*Giải:* $t = \dfrac{3}{4}, s = \dfrac{1}{4}, a = c = \dfrac{1}{2}, b = \dfrac{3}{5} \Rightarrow d = \dfrac{DQ}{DD'} = \dfrac{1}{5}$ và $\dfrac{V_{ABCD.MNPQ}}{V_{A'B'C'D'.MNPQ}} = \dfrac{13}{17}$.

**Bài toán 2.3.4.** *Lăng trụ $ABCD.A'B'C'D'$ có $OA = 4OC, OD = 2OB$; $\overrightarrow{AA'} = -3\overrightarrow{AM}, 2\overrightarrow{CC'} = 3\overrightarrow{CP}$. Tính $d = \dfrac{\overline{DQ}}{\overline{DD'}}$ với $Q = (MBP) \cap DD'$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-11-h12.svg' | relative_url }}" alt="Lăng trụ Bài toán 2.3.4">
</figure>

*Giải:* $t = \dfrac{4}{5}, s = \dfrac{1}{3}, a = -\dfrac{1}{3}, b = 0, c = \dfrac{2}{3} \Rightarrow d = \dfrac{7}{5}$.

**Bài toán 2.3.5.** *Lăng trụ $ABCD.A'B'C'D'$ có $AO = 2OC, BO = OD$; $\overrightarrow{AM} = \overrightarrow{MA'}, \overrightarrow{CP} = 2\overrightarrow{PC'}, 9\overrightarrow{BK} = 2\overrightarrow{BB'}$, $N \in KB'$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-11-h13.svg' | relative_url }}" alt="Lăng trụ Bài toán 2.3.5">
</figure>

*Giải:* $t = \dfrac{2}{3}, s = \dfrac{1}{2}, a = \dfrac{1}{2}, c = \dfrac{2}{3}, \dfrac{2}{9} \le b \le 1 \Rightarrow \dfrac{V_{ABCD.MNPQ}}{V_{ABCD.A'B'C'D'}} = \dfrac{16}{27}$ không phụ thuộc vào vị trí của $N$.

**Bài toán 2.3.6.** *Lăng trụ $ABCD.A'B'C'D'$ có $\dfrac{AO}{AC} = \dfrac{1}{2}, \dfrac{BO}{BD} = \dfrac{1}{3}$; $\overrightarrow{MA'} = 2\overrightarrow{AM}, \overrightarrow{PC'} = 2\overrightarrow{CP}, 5\overrightarrow{BK} = 3\overrightarrow{KB'}$, $N \in BK$. Tìm GTLN và GTNN của $\dfrac{V_{ABCD.MNPQ}}{V_{ABCD.A'B'C'D'}}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-11-h14.svg' | relative_url }}" alt="Lăng trụ Bài toán 2.3.6">
</figure>

*Giải:* $t = \dfrac{1}{2}, s = \dfrac{1}{3}, a = c = \dfrac{1}{3}, 0 \le b \le \dfrac{3}{8}$. Khi đó $\dfrac{V_{ABCD.MNPQ}}{V_{ABCD.A'B'C'D'}} = \dfrac{4}{9} - \dfrac{b}{3}$, đạt GTLN là $\dfrac{4}{9}$ khi $N \equiv B$ ($b = 0$) và GTNN là $\dfrac{23}{72}$ khi $N \equiv K$ ($b = \dfrac{3}{8}$).
