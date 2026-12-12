---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán"
slug: 12-nhieu-cach-giai-cho-mot-bai-toan
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh) – Lê Mai"
issue: 490
month: "04"
year: 2018
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/490/12-nhieu-cach-giai-cho-mot-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Nhiều cách giải cho một bài toán">
</figure>

**Bài toán.** *Cho đường tròn $(O)$, hai đường kính $AB$ và $CD$ vuông góc với nhau. Trên các đoạn thẳng $OD, OC$ lần lượt lấy $M, N$ sao cho $CN = OM$. Đường thẳng $AM$ cắt đường tròn $(O)$ tại $P$. Chứng minh rằng $\widehat{ANP} \ne 90^\circ$.*

**Cách giải 1.** Gọi $I, K$ lần lượt là giao điểm của $NP$ với $(O)$ ($I \ne P$) và $AB$. Giả sử $\widehat{ANP} = 90^\circ$. Do $\widehat{AIB} = 90^\circ \Rightarrow \widehat{IAN} = \widehat{NIB} = \widehat{OAM} \Rightarrow \triangle NIA \sim \triangle OMA \Rightarrow \dfrac{IN}{OM} = \dfrac{AN}{OA}$. Mà $CN = OM$ nên $\dfrac{IN}{CN} = \dfrac{AN}{OA}$. Lại có $\triangle ONA \sim \triangle OKN \Rightarrow \dfrac{AN}{NK} = \dfrac{OA}{ON}$, suy ra $\dfrac{IN}{CN} = \dfrac{NK}{ON} \Rightarrow \triangle CNI \sim \triangle ONK \Rightarrow \widehat{NCI} = \widehat{NOK} = 90^\circ$. Tam giác $CDI$ có hai góc vuông (vô lí). Vậy $\widehat{ANP} \ne 90^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-12-01.svg' | relative_url }}" alt="Hình minh họa Cách giải 1">
</figure>

**Cách giải 2.** Từ $CN = OM$ có $ON = MD, MN = R$. Giả sử $\widehat{ANP} = 90^\circ$. Qua $M$ vẽ đường thẳng vuông góc với $CD$ cắt $PN$ tại $S$. Ta có $\triangle OAN = \triangle MNS$ (g.c.g) $\Rightarrow ON = MS = MD$, nên $\triangle MDS$ vuông cân tại $M \Rightarrow \widehat{MSD} = 45^\circ = \widehat{MPD} \Rightarrow MSPD$ nội tiếp $\Rightarrow \widehat{SPD} = \widehat{SMN} = 90^\circ$, tức $SP \perp DP$ và $CP \perp DP$ (vô lí). Vậy $\widehat{ANP} \ne 90^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-12-02.svg' | relative_url }}" alt="Hình minh họa Cách giải 2">
</figure>

**Cách giải 3.** Vẽ $NH \perp AP$ tại $H$, $OI \perp AP$ tại $I$ ($I$ là trung điểm $AP$). Giả sử $\widehat{ANP} = 90^\circ$, khi đó $NI = \dfrac{1}{2}AP$ (1). Mặt khác $\triangle HMN \sim \triangle PBA$ (g.g) $\Rightarrow \dfrac{HN}{AP} = \dfrac{MN}{AB} = \dfrac{1}{2} \Rightarrow HN = \dfrac{1}{2}AP$ (2). Từ (1), (2) $\Rightarrow H \equiv I \Rightarrow N \equiv O$ (vô lí). Vậy $\widehat{ANP} \ne 90^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-12-03.svg' | relative_url }}" alt="Hình minh họa Cách giải 3">
</figure>

**Cách giải 4.** Gọi $I$ là giao điểm của $NP$ với $(O)$ ($I \ne P$). Các tiếp tuyến tại $C, A$ của $(O)$ cắt nhau ở $E$; tứ giác $AECO$ là hình vuông. Vì $MN = AE, MN \parallel AE$ nên $EAMN$ là hình bình hành $\Rightarrow EN \parallel AM \Rightarrow \widehat{ENI} = \widehat{API} = \widehat{EAI} \Rightarrow EINA$ nội tiếp $\Rightarrow \widehat{ANP} = \widehat{AEI} < \widehat{AEC} = 90^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-12-04.svg' | relative_url }}" alt="Hình minh họa Cách giải 4">
</figure>

**Cách giải 5.** Vẽ đường thẳng vuông góc với $CD$ tại $M$, cắt $CP$ tại $S$. Do $S \notin NP$ nên $\widehat{ANP} \ne \widehat{ANS}$. Tứ giác $MDPS$ nội tiếp ($\widehat{DPS} + \widehat{DMS} = 180^\circ$) nên $\widehat{MDS} = \widehat{MPS} = 45^\circ \Rightarrow MS = MD = ON$. Suy ra $\triangle ONA = \triangle MSN$ (c.g.c) $\Rightarrow \widehat{OAN} = \widehat{MNS}$, do đó $\widehat{ANS} = \widehat{AND} + \widehat{OAN} = 90^\circ$. Vậy $\widehat{ANP} \ne 90^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-12-05.svg' | relative_url }}" alt="Hình minh họa Cách giải 5">
</figure>

**Cách giải 6 (Tọa độ).** Chọn $Oxy$ với $Ox \equiv OB, Oy \equiv OC$, bán kính $a$. Đặt $CN = OM = l$ ($0 < l < a$). Ta có $A(-a; 0), M(0; -l), N(0; a - l)$. Hệ số góc $AN$ là $m = \dfrac{a - l}{a}$. Đường thẳng $AM: lx + ay + al = 0$ cắt $x^2 + y^2 = a^2$ tại $P\left(\dfrac{a(a^2 - l^2)}{a^2 + l^2}; -\dfrac{2a^2 l}{a^2 + l^2}\right)$. Hệ số góc $NP$ là $k = \dfrac{(a - l)(a^2 + l^2) + 2a^2 l}{a(l^2 - a^2)}$. Điều kiện $AN \perp NP \Leftrightarrow km = -1 \Leftrightarrow (a - l)l^2 = 0 \Leftrightarrow l = 0$ hoặc $l = a$ (loại). Vậy $\triangle ANP$ không vuông tại $N$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-12-06.svg' | relative_url }}" alt="Hình minh họa Cách giải 6">
</figure>

## Bài toán 13 (Mời bạn đọc tham gia)

*Chứng minh rằng tập hợp các số nguyên dương chứa vô hạn số nguyên tố.*
*(Nguyễn Việt Hải, Hà Nội — hạn gửi bài trước ngày 31/5/2018)*
