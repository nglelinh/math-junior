---
layout: thtt_article
title: "Toán học muôn màu: Phân chia hình vuông thành các hình vuông — Giải đáp «Hình hoa hai màu»"
slug: "15-toan-hoc-muon-mau-phan-chia-hinh-vuong-thanh-cac-hinh-vuong"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 315
month: "09"
year: 2003
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/315/15-toan-hoc-muon-mau-phan-chia-hinh-vuong-thanh-cac-hinh-vuong/
---

## Phân chia hình vuông thành các hình vuông

Ta thử phân chia một hình vuông $ABCD$ với các đường kẻ gồm $13 \times 13$ ô vuông thành $k \ (k > 1)$ hình vuông nhưng chỉ được chia theo các đường kẻ sẵn. Dễ thấy giá trị lớn nhất của $k$ là $169$. Ở hình 1 chỉ ra một cách phân chia $ABCD$ thành $k = 13$ hình vuông, lúc đó $13^2 = 10^2 + 6 \cdot 3^2 + 3 \cdot 2^2 + 3 \cdot 1^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/315/figures/bia3-hinh-1-chia-hinh-vuong-13x13.svg' | relative_url }}" alt="Hình 1 — Phân chia hình vuông 13x13 thành 13 hình vuông">
  <figcaption>Hình 1. Cách phân chia hình vuông $13 \times 13$ thành $k = 13$ hình vuông.</figcaption>
</figure>

**Dành cho bạn đọc:**

1. Bạn có bao nhiêu cách phân chia $ABCD$ thành $k = 12$ hình vuông? (hai hình đối xứng qua trục chỉ coi là $1$ cách).
2. Bạn tìm được giá trị nhỏ nhất của $k$ là bao nhiêu?

## Giải đáp: Hình hoa hai màu

Cho hình tròn tâm $Q$ bán kính $QA = R = 50\text{ mm}$. Các hình tròn nhỏ bằng nhau đường kính $d = 2r\text{ (mm)}$. *(Nhiều bạn đã phát hiện ra đề bài in nhầm đơn vị đo.)*

a) Giả sử $4$ hình tròn nhỏ đều đi qua điểm $Q$ và lần lượt cắt đường tròn tâm $Q$ tại từng cặp điểm $A$ và $B$, $B$ và $C$, $C$ và $D$, $D$ và $A$. Vì $ABCD$ là hình vuông nên $AB = QA\sqrt{2} = R\sqrt{2} = 50\sqrt{2} \approx 70{,}71\text{ (mm)}$.

Để $4$ hình tròn nhỏ đó phủ kín hình tròn tâm $Q$ thì chúng phải có đường kính là $d = 2r = 70{,}8\text{ (mm)}$.

b) Giả sử $5$ hình tròn nhỏ đều đi qua điểm $Q$ và cắt đường tròn tâm $Q$ tại $5$ điểm $A, B, C, D, E$ (h. 2). Vì $ABCDE$ là ngũ giác đều thì $\widehat{AQF} = 36^\circ$. Từ đó
$$d = QF = \frac{QA}{\cos\widehat{AQF}} = \frac{50}{\cos 36^\circ} \approx 61{,}8034\text{ (mm)}.$$
Nếu sắp xếp $5$ hình tròn nhỏ như ở hình 2 mà muốn chúng phủ kín hình tròn tâm $Q$ thì đường kính $d$ phải lấy là $d = 61{,}9\text{ (mm)}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/315/figures/bia3-hinh-2-hinh-hoa-5-vong.svg' | relative_url }}" alt="Hình 2 — Năm hình tròn nhỏ đều đi qua tâm Q">
  <figcaption>Hình 2. Sắp xếp đối xứng $5$ hình tròn nhỏ cùng đi qua tâm $Q$.</figcaption>
</figure>

c) Tuy nhiên nếu ta sắp xếp $5$ hình tròn nhỏ đường kính $d = 61\text{ mm}$ như ở hình 3 thì chúng vẫn phủ kín hình tròn tâm $Q$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/315/figures/bia3-hinh-3-phu-kin-5-vong.svg' | relative_url }}" alt="Hình 3 — Sắp xếp 5 hình tròn đường kính 61mm phủ kín hình tròn tâm Q">
  <figcaption>Hình 3. Sắp xếp $5$ hình tròn nhỏ đường kính $d = 61\text{ mm}$ phủ kín hình tròn tâm $Q$.</figcaption>
</figure>

Đường tròn tâm $K$ cắt đường tròn tâm $Q$ tại $B, C$ với $BC = 2r = 61\text{ (mm)}$. Đường tròn tâm $N$ cắt đường tròn tâm $Q$ tại $B, A$ và cắt đường kính $AS$ tại $P$ sao cho $AP = 47{,}20$, do đó $PQ = AQ - AP = 50 - 47{,}20 = 2{,}80$;
$$\sin\widehat{KQC} = \frac{KC}{QC} = \frac{BC}{2R} = 0{,}61 \Rightarrow \widehat{KQC} \approx \alpha = 37^\circ{,}589 \qquad (1)$$
(viết trong hệ thập phân, lúc đó $2R\sin\alpha \approx 60{,}999$).

Từ $NF^2 = NA^2 - AF^2$ có $(2NF)^2 = (2r)^2 - AP^2 = 61^2 - 47{,}2^2 = 1493{,}16 \Rightarrow NF \approx 19{,}3207$; $QF = QP + AP/2 = 2{,}80 + 23{,}60 = 26{,}40$. Có
$$\tan\widehat{NQF} = \frac{NF}{QF} \approx 0{,}7318 \Rightarrow \widehat{NQF} \approx \beta = 36^\circ{,}196. \qquad (2)$$
Từ $(1)$ và $(2)$ có $\widehat{SQC} = 180^\circ - (\widehat{AQB} + \widehat{BQC}) \approx 32^\circ{,}430 \ (3)$.

Đường tròn tâm $M$ (với $M$ thuộc $QS$) đi qua $P$ cắt đường tròn tâm $Q$ tại $C'$. Ta có $QM = PM - PQ = 30{,}50 - 2{,}80 = 27{,}70$. Áp dụng định lí hàm số côsin trong $\triangle QMC'$ có:
$$\cos\widehat{MQC'} = \frac{R^2 + QM^2 - r^2}{2QC' \cdot QM} = \frac{50^2 + 27{,}70^2 - 30{,}5^2}{100 \cdot 27{,}70} \approx 0{,}8437 \Rightarrow \widehat{MQC'} \approx \gamma = 32^\circ{,}467. \qquad (4)$$
Từ $(3)$ và $(4)$ lấy sai số đến $0{,}01$ nên $\widehat{MQC'} > \widehat{MQC}$, suy ra $5$ hình tròn nhỏ phủ kín hình tròn tâm $Q$.

*Các bạn sau được nhận tặng phẩm:*
1. Nguyễn Văn Ngọc, 9C, THCS Nguyễn Cao, Quế Võ, Bắc Ninh.
2. Nguyễn Duy Huy, 11 Lý 1, THPT Nguyễn Huệ, Hà Tây.
3. Nguyễn Trung Hải, 11/1, THPT Sào Nam, Duy Xuyên, Quảng Nam.

*PHI PHI*
