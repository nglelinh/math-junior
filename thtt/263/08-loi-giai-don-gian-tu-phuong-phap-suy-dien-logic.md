---
layout: thtt_article
title: "Lời giải đơn giản từ phương pháp suy diễn lôgic"
slug: "08-loi-giai-don-gian-tu-phuong-phap-suy-dien-logic"
section: "Diễn đàn dạy và học toán"
author: "Lê Quốc Hán, Hồ Quang Được"
issue: 263
month: "05"
year: 1999
magazine_pages: "16"
pages: "16"
lang: vi
permalink: /thtt/263/08-loi-giai-don-gian-tu-phuong-phap-suy-dien-logic/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/263/photos/banner-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy và học toán">
</figure>

Trong bài viết *"Bàn về lợi thế của phương pháp tọa độ"* đăng trên THTT số 260 (2/1999), tác giả Nguyễn Mộng Hy nêu bài toán:

> Cho đường tròn tâm $O$ có hai đường kính vuông góc với nhau là $AB$ và $CD$. Trên đoạn $CO$ lấy điểm $N$ và trên đoạn $OD$ lấy điểm $M$ sao cho $CN = OM$. Đường thẳng $AM$ cắt đường tròn tại $P$ ($P \ne A$). Hỏi tam giác $ANP$ có vuông góc tại $N$ không?

Bài báo trước đã dùng phương pháp tọa độ để chứng minh góc $ANP$ không vuông (khi $N \ne C, O$), và bạn Võ Trọng Trí (Khoa Toán, ĐHSP Vinh – Nghệ An) cũng giải bài này bằng phương pháp vectơ (dùng $\overrightarrow{AP} \cdot \overrightarrow{PB} = 0$ và $\overrightarrow{AM} \cdot \overrightarrow{MP} = 0$ với hai vectơ cơ sở $\overrightarrow{OB}, \overrightarrow{OC}$). Tuy nhiên cả hai cách này đều thuộc trình độ cấp 3. Dưới đây là hai lời giải thuần hình học tổng hợp phù hợp với học sinh cấp 2.

## Cách 1: Chứng minh phản chứng

*Tác giả: Lê Quốc Hán (GV Trường ĐHSP Vinh, Nghệ An).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/263/figures/fig-08-h1.svg' | relative_url }}" alt="Hình 1 — Chứng minh phản chứng của Lê Quốc Hán">
  <figcaption>Hình 1</figcaption>
</figure>

Giả sử tia $PN$ cắt $AB$ tại $F$ và cắt cung nhỏ $AC$ tại $E$ ($E \ne C$). Ta có:
$$\widehat{BAP} = \widehat{BEP} \quad \text{(cùng chắn cung } BP\text{)}. \tag{1}$$

Giả sử $\widehat{ANP} = 90^\circ$, khi đó:
$$\widehat{EAN} = \widehat{BEP} \quad \text{(hai góc có cạnh tương ứng vuông góc)}. \tag{2}$$

Từ (1) và (2) suy ra $\widehat{EAN} = \widehat{BAP}$. Kết hợp với $\widehat{ENA} = \widehat{AOM} = 90^\circ$ ta được $\triangle EAN \sim \triangle MAO$, suy ra $\dfrac{EN}{MO} = \dfrac{AN}{AO}$. Do $CN = OM$ nên:
$$\frac{EN}{CN} = \frac{AN}{AO}. \tag{3}$$

Mặt khác, vì $\widehat{ANF} = \widehat{NOF} = 90^\circ$ nên $\triangle ANO \sim \triangle NFO$, suy ra:
$$\frac{AN}{AO} = \frac{NF}{NO}. \tag{4}$$

Từ (3) và (4) rút ra $\dfrac{EN}{CN} = \dfrac{NF}{NO}$, dẫn tới $\triangle ENC \sim \triangle FNO \implies \widehat{ECN} = \widehat{NOF} = 90^\circ$. Khi đó $\triangle ECD$ có hai góc vuông (tại $E$ và $C$), mâu thuẫn. Vậy $\widehat{ANP}$ không vuông (đpcm).

## Cách 2: Chứng minh trực tiếp

*Tác giả: Hồ Quang Được (GV Trường THCS An Ninh, huyện Mỹ Tú, Sóc Trăng).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/263/figures/fig-08-h2.svg' | relative_url }}" alt="Hình 2 — Chứng minh trực tiếp của Hồ Quang Được">
  <figcaption>Hình 2</figcaption>
</figure>

Giả sử tia $PN$ cắt $AB$ tại $F$ và cắt cung nhỏ $AC$ tại $E$ ($E \ne C$). Dựng hình vuông $AOCT$. Theo giả thiết $CN = OM$ nên:
$$NM = NO + OM = NO + CN = CO = AT.$$
Mặt khác $NM \parallel AT$ nên $AMNT$ là hình bình hành. Ta có:
$$\widehat{TAE} = \widehat{APE} \text{ (cùng chắn cung } AE\text{)}, \qquad \widehat{TNE} = \widehat{APE} \text{ (đồng vị)}.$$
Suy ra $\widehat{TAE} = \widehat{TNE}$, do đó $ANET$ là tứ giác nội tiếp. Từ đây:
$$\widehat{ANP} = \widehat{ATE} < \widehat{ATC} = 90^\circ \quad \text{(đpcm)}.$$

## Mở rộng: Giá trị nhỏ nhất của góc $ANP$

Cách chứng minh trực tiếp của Hồ Quang Được còn cho phép tìm vị trí của $N$ để $\widehat{ANP}$ nhỏ nhất. Vì $\widehat{ANP} = \widehat{ATE}$ với $A, T$ cố định nên $\widehat{ATE}$ nhỏ nhất khi $E$ chạy trên cung nhỏ $CA$ gần $A$ nhất. Mặt khác $E$ nằm trên đường tròn ngoại tiếp $\triangle ATN$, nên $E$ gần $A$ nhất khi đường tròn $(ATN)$ tiếp xúc với $CO$ tại $N$, tức $N$ là trung điểm của $CO$.

Khi $N$ là trung điểm của $CO$, dùng tọa độ và hệ thức diện tích $S_{ANO} + S_{ONF} = \dfrac{1}{2} AN \cdot NF \sin\alpha$, ta tính được $\sin\alpha \approx 0{,}99948$, suy ra $\alpha_{\min} \approx 88^\circ 05'$.
