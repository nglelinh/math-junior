---
layout: thtt_article
title: "Mặt cầu tiếp xúc với đường thẳng chứa các cạnh của khối tứ diện"
slug: "06-mat-cau-tiep-xuc-voi-duong-thang-chua-cac-canh-cua-khoi-tu-dien"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Hồ Quang Vinh (Hà Nội)"
issue: 310
month: "04"
year: 2003
magazine_pages: "6–7 & 2"
pages: "6–7 & 2"
lang: vi
permalink: /thtt/310/06-mat-cau-tiep-xuc-voi-duong-thang-chua-cac-canh-cua-khoi-tu-dien/
---

Các bạn đã làm quen với mặt cầu ngoại tiếp, mặt cầu nội tiếp tứ diện. Trên *Tạp chí TH&TT* số 177 (1/1991) tác giả Lê Quốc Hán đã giới thiệu về mặt cầu tiếp xúc với tất cả các cạnh của một khối đa diện và một số bài toán liên quan đến mặt cầu này. Trong bài báo này chúng tôi xin giới thiệu thêm một vài kiểu tiếp xúc của mặt cầu với đường thẳng chứa các cạnh của một khối tứ diện trong không gian.

*Lưu ý:* Trong bài này nói mặt cầu tiếp xúc với cạnh $XY$ (hoặc tia $XY$) hiểu là tiếp điểm thuộc đoạn thẳng $XY$ (hoặc tia $XY$).

## Mệnh đề 1
*Điều kiện cần và đủ để tứ diện $ABCD$ có một mặt cầu tiếp xúc với các cạnh $BC, CD, DB$ và tiếp xúc với tia đối của các tia $BA, CA, DA$ là $BC - AD = CD - AB = DB - AC$.*

**Chứng minh.**

*Điều kiện cần:* Giả sử $(S_O)$ là mặt cầu tiếp xúc với các cạnh $BC, CD, DB$ lần lượt tại $N, P, S$; đồng thời tiếp xúc với tia đối của các tia $BA, CA, DA$ lần lượt tại $M, T, Q$ (Hình 1). Khi đó ta có $BS = BN = BM = x$, $CN = CT = CP = y$, $DQ = DP = DS = z$, $AQ = AM = AT = t$. Từ đó:
$$BC - AD = (x + y) - (t - z) = x + y + z - t, \qquad DB - AC = (x + z) - (t - y) = x + y + z - t.$$
Suy ra $BC - AD = DB - AC$. Tương tự $BC - AD = CD - AB$. Vậy $BC - AD = DB - AC = CD - AB$ (đpcm).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/310/figures/fig-mat-cau-h1.svg' | relative_url }}" alt="Hình 1: Mặt cầu tiếp xúc với các cạnh BC, CD, DB và tia đối các tia BA, CA, DA">
  <figcaption>Hình 1</figcaption>
</figure>

*Điều kiện đủ:* Giả sử $BC - AD = DB - AC = CD - AB$. Đường tròn nội tiếp $\triangle BCD$ (tâm $O_1$) tiếp xúc với $BC$ tại $N$, đường tròn bàng tiếp $\triangle ABC$ (tâm $O_2$) ứng với đỉnh $A$ tiếp xúc với $BC$ tại $N_1$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/310/figures/fig-mat-cau-h2.svg' | relative_url }}" alt="Hình 2: Chứng minh điều kiện đủ của Mệnh đề 1">
  <figcaption>Hình 2</figcaption>
</figure>

Ta chứng minh $N \equiv N_1$. Thật vậy do $DB - AC = CD - AB \implies BC + BD - CD = AC + BC - AB \implies 2BN = (AB + AC + BC) - 2AB = 2(AM - AB) \implies BN = BM = BN_1$ hay $N \equiv N_1$. Xét đường tròn ngoại tiếp $\triangle O_1NO_2$ với đường kính là $NO$, lúc đó $NO_1 \perp OO_1$ và $NO_2 \perp OO_2$ $(1)$. Mặt khác $BC \perp NO_1, BC \perp NO_2 \implies BC \perp \text{mp}(NO_1O_2)$ suy ra $BC \perp OO_1$ và $BC \perp OO_2$ $(2)$. Từ $(1), (2)$ suy ra $OO_1 \perp \text{mp}(BCD)$ và $OO_2 \perp \text{mp}(ABC)$. Vậy $O$ cách đều các đường thẳng $BC, CD, DB, AC, AB$. Tương tự với tâm $O_3$ đường tròn bàng tiếp $\triangle ACD$ ứng với $A$ thì $OO_3 \perp \text{mp}(ADC)$, nên $O$ cách đều $AD, AC, CD$. Vậy $O$ là tâm mặt cầu cần tìm (đpcm).

**Hệ quả:** Với tứ diện gần đều $ABCD$ ($AB = CD, AC = BD, BC = AD$) luôn tồn tại mặt cầu tiếp xúc với các cạnh $BC, CD, DB$ và tiếp xúc với tia đối của các tia $BA, CA, DA$.

## Mệnh đề 2
*Điều kiện cần và đủ để tồn tại một mặt cầu có tâm nằm trên cạnh $AB$ của tứ diện $ABCD$ đồng thời tiếp xúc với các cạnh $AC, AD, BC, BD$ là $AC = AD$ và $BC = BD$.*

**Chứng minh.**

*Điều kiện cần:* Giả sử mặt cầu tâm $S \in AB$ tiếp xúc với các cạnh $AD, AC, BD, BC$ lần lượt tại $M, N, P, Q$ (Hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/310/figures/fig-mat-cau-h3.svg' | relative_url }}" alt="Hình 3: Mặt cầu tâm S trên cạnh AB tiếp xúc với 4 cạnh AD, AC, BD, BC">
  <figcaption>Hình 3</figcaption>
</figure>

Vì $BP = BQ, SP = SQ$ nên $\triangle SBP = \triangle SBQ \implies \widehat{SBD} = \widehat{SBC}$. Tương tự $\widehat{SAD} = \widehat{SAC}$. Vậy $\triangle ABD = \triangle ABC$, suy ra $AD = AC$ và $BD = BC$.

*Điều kiện đủ:* Giả sử $AD = AC$ và $BD = BC$ khi đó $\triangle ABD = \triangle ABC$ suy ra $\widehat{DAB} = \widehat{CAB}$ $(3)$. Đường phân giác trong của góc $\widehat{ADB}$ cắt $AB$ tại $S$ thì $\dfrac{SA}{SB} = \dfrac{AD}{BD} = \dfrac{AC}{BC} \implies CS$ là phân giác trong của góc $\widehat{ACB}$. Dựng $SM, SN, SP, SQ$ lần lượt vuông góc với $AD, AC, BD, BC$ thì từ $(3)$ có $\triangle AMS = \triangle ANS$. Từ đó $SM = SN = SP = SQ$ nên $S$ là tâm mặt cầu tiếp xúc với các cạnh $AD, AC, BD, BC$ (đpcm).

## Một số bài toán áp dụng

**Bài toán 1.** *Cho tứ diện gần đều $ABCD$ ($AB = CD, AC = BD, BC = AD$) và một mặt cầu tiếp xúc với các cạnh $BC, CD, BD$, đồng thời tiếp xúc với tia đối của các tia $BA, CA, DA$. Gọi $d_1, d_2, d_3, d_4$ lần lượt là khoảng cách từ tâm mặt cầu này đến các mặt phẳng $(ABC), (ABD), (ACD), (BCD)$; $r$ là bán kính mặt cầu nội tiếp tứ diện $ABCD$. Chứng minh $d_1 + d_2 + d_3 - d_4 = 4r$.*

**Lời giải.** (xem Hình 2) Sự tồn tại mặt cầu tâm $O$ được suy trực tiếp từ hệ quả mệnh đề 1. Do $ABCD$ là tứ diện gần đều nên $S_{ABC} = S_{ABD} = S_{ACD} = S_{BCD} = S$ và tổng diện tích toàn phần là $4S$. Ta có:
$$V_{ABCD} = V_{OABC} + V_{OABD} + V_{OACD} - V_{OBCD} = \frac{S}{3}(d_1 + d_2 + d_3 - d_4).$$
Suy ra $d_1 + d_2 + d_3 - d_4 = \dfrac{3V_{ABCD}}{S} = 4\left(\dfrac{3V_{ABCD}}{4S}\right) = 4r$ (đpcm).

**Bài toán 2.** *Giả sử mặt cầu tâm $I$ thuộc $AB$, bán kính $R$ tiếp xúc với các cạnh $AC, AD, BC, BD$; mặt cầu tâm $J$ thuộc $CD$, bán kính $r$ tiếp xúc với các cạnh $CA, CB, DA, DB$ của khối tứ diện $ABCD$. Chứng minh rằng:*
$$\frac{AB^4}{CD^4} = \frac{AB^2 - 4R^2}{CD^2 - 4r^2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/310/figures/fig-mat-cau-h4.svg' | relative_url }}" alt="Hình 4: Hai mặt cầu tâm I trên AB và tâm J trên CD">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Áp dụng mệnh đề 2 ta có $AC = AD = BC = BD = a$, từ đó $I, J$ lần lượt là trung điểm của $AB, CD$. Dựng $IE \perp AD$, $JF \perp BD$ thì $IE = R, JF = r$. Giả sử $AB = 2m, CD = 2n$, lúc đó từ $IE \cdot AD = DI \cdot AI$ có:
$$R \cdot a = m\sqrt{a^2 - m^2} \iff R^2 a^2 = m^2 a^2 - m^4. \qquad (1)$$
Tương tự $r \cdot a = n\sqrt{a^2 - n^2} \iff r^2 a^2 = n^2 a^2 - n^4$ $(2)$.

Từ $(1), (2)$ có $\dfrac{m^4}{n^4} = \dfrac{m^2 - R^2}{n^2 - r^2}$, suy ra hệ thức cần chứng minh.

## Bài tập tự luyện *(tr. 2)*

1. Cho tứ diện $ABCD$ thỏa mãn các điều kiện của mệnh đề 1. Tìm một hệ thức liên hệ giữa số đo các góc nhị diện cạnh $AB, CD, BC, AD, AC, BD$ của tứ diện đó.
2. Tìm điều kiện để tứ diện $ABCD$ có các cặp cạnh đối vuông góc với nhau từng đôi một, có một mặt cầu tiếp xúc với các cạnh $BC, CD, BD$ và tiếp xúc với tia đối của các tia $BA, CA, DA$.
3. Tồn tại hay không một mặt cầu tiếp xúc với các cạnh đáy, đồng thời tiếp xúc với tia đối của các tia $AS, BS, CS, DS$ của hình chóp tứ giác đều $SABCD$?
4. Cho tứ diện $ABCD$ có $AB = CD = a, AC = BD = b, BC = AD = c$. Tìm bán kính $R$ của mặt cầu tiếp xúc với các cạnh $BC, CD, BD$ và tiếp xúc với tia đối của các tia $BA, CA, DA$.
