---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài 40 & Bài 42)"
slug: 14-du-lich-the-gioi-qua-cac-bai-toan-hay
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Hoàng Chi (Hà Nội)"
issue: 511
month: "01"
year: 2020
magazine_pages: "46"
pages: [48]
lang: vi
permalink: /thtt/511/14-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Mục Du lịch thế giới qua các bài toán hay">
</figure>

## Bài 40 (IMO Shortlist 1997)

*Cho lục giác lồi $ABCDEF$ sao cho $AB = BC, CD = DE, EF = FA$. Chứng minh rằng:*

$$\frac{BC}{BE} + \frac{DE}{DA} + \frac{FA}{FC} \ge \frac{3}{2}.$$

*Khi nào đẳng thức xảy ra?*

**Lời giải** *(Theo lời giải của bạn Nguyễn Xuân Tiến, 10 Toán, THPT chuyên Lê Quý Đôn, Quảng Trị)*.

*Bổ đề (BĐT Ptolemy):* Cho tứ giác lồi $ABCD$. Chứng minh rằng $AB \cdot CD + BC \cdot DA \ge AC \cdot BD$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-42-ptolemy.svg' | relative_url }}" alt="Hình vẽ chứng minh bất đẳng thức Ptolemy">
<figcaption>Hình vẽ Bổ đề Ptolemy.</figcaption>
</figure>

*Chứng minh.* Dựng điểm $E$ sao cho $\triangle BCD \backsim \triangle BEA \Rightarrow \dfrac{BA}{EA} = \dfrac{BD}{CD} \Rightarrow BA \cdot CD = EA \cdot BD$ (1).

Do $\triangle BCD \backsim \triangle BEA$ nên $\dfrac{BA}{BD} = \dfrac{BE}{BC}, \widehat{ABD} = \widehat{EBC} \Rightarrow \triangle EBC \backsim \triangle ABD$ (c.g.c) $\Rightarrow \dfrac{EC}{BC} = \dfrac{AD}{BD} \Rightarrow AD \cdot BC = EC \cdot BD$ (2).

Từ (1) và (2) suy ra $BA \cdot CD + AD \cdot BC = (EA + EC)BD \ge AC \cdot BD$. Dấu "$=$" xảy ra $\Leftrightarrow E, A, C$ thẳng hàng $\Leftrightarrow$ tứ giác $ABCD$ nội tiếp.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-43-luc-giac-imo97.svg' | relative_url }}" alt="Lục giác lồi ABCDEF cho Bài 40 IMO Shortlist 1997">
<figcaption>Hình vẽ Bài 40.</figcaption>
</figure>

*Quay lại bài toán.* Đặt $AC = x, CE = y, EA = z$ ($x, y, z > 0$). Áp dụng BĐT Ptolemy cho tứ giác $ACEF$, ta có $AC \cdot EF + CE \cdot AF \ge AE \cdot CF \Leftrightarrow (x + y)FA \ge FC \cdot z$ (do $EF = FA$) $\Leftrightarrow \dfrac{FA}{FC} \ge \dfrac{z}{x + y}$.

Tương tự ta có $\dfrac{DE}{DA} \ge \dfrac{y}{z + x}$ và $\dfrac{BC}{BE} \ge \dfrac{x}{y + z}$. Do đó:

$$\frac{FA}{FC} + \frac{DE}{DA} + \frac{BC}{BE} \ge \frac{z}{x + y} + \frac{y}{z + x} + \frac{x}{y + z}.$$

Theo BĐT Nesbitt (chứng minh bằng Cauchy–Schwarz):

$$A = \frac{z^2}{xz + yz} + \frac{y^2}{yz + yx} + \frac{x^2}{xy + xz} \ge \frac{(x + y + z)^2}{2(xz + yz + zx)} \ge \frac{(x + y + z)^2}{2 \cdot \dfrac{(x + y + z)^2}{3}} = \frac{3}{2}.$$

Dấu "$=$" xảy ra khi và chỉ khi $x = y = z$, $AB = BC, CD = DE, EF = FA$ và $ACEF, ABCE, DCAE$ nội tiếp $\Leftrightarrow ABCDEF$ là lục giác đều.

*Nhận xét:* Các bạn có lời giải tốt đến từ Hà Nam, Quảng Bình, Quảng Ngãi. — *Như Hoàng (Hà Nội)*

## Bài tập đề nghị — Bài 42

*Gọi $A$ là tập hợp khác rỗng các số nguyên dương sao cho nếu $a \in A$ thì $4a \in A$ và $[\sqrt{a}] \in A$ (ở đây $[a]$ là kí hiệu số nguyên lớn nhất không vượt quá $a$). Chứng minh rằng $A$ là tập hợp tất cả các số nguyên dương.*

— *Hoàng Chi (Hà Nội)*
