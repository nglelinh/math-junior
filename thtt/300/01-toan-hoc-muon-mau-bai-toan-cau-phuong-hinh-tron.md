---
layout: thtt_article
title: "Bài toán cầu phương hình tròn & Giải đáp: Gấp giấy để tạo đa giác đều"
slug: "01-toan-hoc-muon-mau-bai-toan-cau-phuong-hinh-tron"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 300
month: "06"
year: 2002
magazine_pages: "Bìa 2, Bìa 3"
pages: "Bìa 2, Bìa 3"
lang: vi
permalink: /thtt/300/01-toan-hoc-muon-mau-bai-toan-cau-phuong-hinh-tron/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/300/photos/banner-toan-hoc-muon-mau.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

## Bài toán cầu phương hình tròn

Phép cầu phương hình tròn là dựng một hình vuông có diện tích bằng diện tích hình tròn đã cho (h. 1). Từ $S_t = \pi r^2$ và $S_v = x^2$ suy ra $x = \sqrt{\pi} r \approx 1{,}772454r$ và $r = \dfrac{x}{\sqrt{\pi}} \approx 0{,}564190x$. Bằng thước và compa thì không thể dựng hình như thế vì $\pi$ là số siêu việt.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/300/figures/thmm-hinh-1.svg' | relative_url }}" alt="Hình 1: Bài toán cầu phương hình tròn với tam giác vuông ABC và hình vuông diện tích tương đương">
  <figcaption>Hình 1 — Cầu phương hình tròn ($S_t = S_v$)</figcaption>
</figure>

Có thể giải gần đúng như sau. Từ thời cổ Hy Lạp đã biết $x \approx 16r/9 \approx 1{,}777r$ với sai số $\Delta x = 0{,}006r$.

Kĩ sư người Nga Bing năm 1836 đã làm thước tam giác vuông $ABC$ (h. 1) có $\operatorname{tg}\alpha = BC/AC = 23/44 \implies \alpha \approx 27^\circ 36' \implies AC = AB\cos\alpha \approx 1{,}772451r$ với sai số $\Delta x = 0{,}000004r$.

**Dành cho bạn đọc.** Sử dụng thước và compa hãy dựng:
- Hình vuông có $S_v \approx S_t$ với $r$ cho trước.
- Hình tròn có $S_t \approx S_v$ với $x$ cho trước.

Tặng phẩm đang chờ bạn nào có cách dựng ít thao tác với sai số nhỏ.

## Giải đáp: Gấp giấy để tạo đa giác đều

Mỗi thao tác gấp giấy được kí hiệu $AB \xrightarrow{d} A'B'$, nghĩa là gấp giấy theo đường thẳng $d$ để $A$ trùng với $A'$ và $B$ trùng với $B'$.

**Các quy tắc gấp giấy:**
1. Biết $AB$ và $d$ thì xác định được $A'B'$.
2. Biết $A$ và $A'$ (phân biệt) thì xác định được $d$.
3. Biết $A$, biết $D$ (sẽ thuộc $d$) và đường thẳng $a'$ (sẽ chứa $A'$) thì xác định được $A'$ và $d$ khi $a'$ có điểm chung $A'$ với đường tròn tâm $D$ bán kính $DA$ và $d \perp AA'$.

### Gấp giấy tạo lục giác đều có 4 đỉnh thuộc các cạnh hình vuông $ABCD$

**Trường hợp 1.**

*Cách 1 (h. 2).*
(1) $AB \xrightarrow{EF} DC$ có $EF$; (2) $AB \xrightarrow{HK} EF$ có $HK$; (3) $DC \xrightarrow{GJ} EF$ có $GJ$; (4) $HG \xrightarrow{HP} HM$ có $M, P$; (5) $GH \xrightarrow{GN} GQ$ có $Q, N$.

Ta có $HM = HG = 2AH \implies \widehat{AHM} = \widehat{DGQ} = 60^\circ = \widehat{MHP} = \widehat{PHG}$ suy ra $HMNPQG$ là lục giác đều.

*Cách 2 (h. 2).* Thực hiện (1), (2), (3) như cách 1, sau đó:
(4') $AB \to AS$ có $S \in EF$; (5') $B \xrightarrow{NS} B'$ có $N, S, P$; (6') $NP \xrightarrow{MQ} HG$ có $M, Q$.

Ta có $AB = AS = 2AT = AD = SD$ suy ra $HMNPQG$ là lục giác đều.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/300/figures/thmm-hinh-2.svg' | relative_url }}" alt="Hình 2: Gấp giấy tạo lục giác đều Trường hợp 1">
  <figcaption>Hình 2 — Lục giác đều $HMNPQG$ (Trường hợp 1)</figcaption>
</figure>

**Trường hợp 2 (h. 3).**
(1) $A \xrightarrow{BD} C$ có $BD$; (2) $AB \xrightarrow{EF} DC$ có $EF$ và $O$; (3) $DC \xrightarrow{GJ} EF$ có $GJ$; (4) $OF \xrightarrow{QM} OS$ có $QM$ với $S \in GJ$; (5) $QM \xrightarrow{BD} NR$ có $N, R$; (6) $RN \xrightarrow{QM} PT$ có $P, T$.

Từ $OMN$ là tam giác đều suy ra $MNPQRT$ là lục giác đều.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/300/figures/thmm-hinh-3.svg' | relative_url }}" alt="Hình 3: Gấp giấy tạo lục giác đều Trường hợp 2">
  <figcaption>Hình 3 — Lục giác đều $MNPQRT$ (Trường hợp 2)</figcaption>
</figure>

### Gấp giấy tạo ngũ giác đều có 4 đỉnh thuộc các cạnh hình vuông $ABCD$

**Trường hợp 1 (h. 4).**
(1) $AB \xrightarrow{EF} DC$ có $EF$; (2) $AD \xrightarrow{HK} BC$ có $HK$ và $O$; (3) $DC \xrightarrow{GJ} EF$ có $GJ$; (4) $GO \to GM$ có $M \in AD$; (5) $M \xrightarrow{EF} N$ có $N \in AD$; (6) $MN \to MS$ có $S \in AB$; (7) $NMS \to NPQ$ có $P \in CD, Q \in EF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/300/figures/thmm-hinh-4.svg' | relative_url }}" alt="Hình 4: Gấp giấy tạo ngũ giác đều Trường hợp 1">
  <figcaption>Hình 4 — Ngũ giác đều $MNPQS$ (Trường hợp 1)</figcaption>
</figure>

Đặt $AB = AD = a$ thì $GM = GO = a\sqrt{5}/4 \implies MS = MN = 2ME = a(\sqrt{5} - 1)/2 \approx 0{,}6180a \implies AM = AE - ME = a(3 - \sqrt{5})/4$.

Tính $\sin\widehat{ASM} = \dfrac{AM}{SM} = \dfrac{\sqrt{5} - 1}{4}$ mà $\sin 18^\circ = \dfrac{\sqrt{5} - 1}{4}$ (xét $\triangle ABC$ có $\widehat{B} = \widehat{C} = 72^\circ$ và phân giác $BE$) nên $\widehat{ASM} = 18^\circ \implies \widehat{AMS} = 72^\circ, \widehat{SMN} = 108^\circ$, suy ra $MNPQS$ là ngũ giác đều. Có các cách gấp khác nhưng nhiều thao tác hơn.

**Trường hợp 2 (h. 5).** Giả sử hình vuông $ABCD$ với $AB = a$ có ngũ giác đều "nội tiếp" $MNPQR$ với $MN = b$. Từ tính chất ngũ giác đều có:
$$\frac{YJ}{RJ} = \frac{XN}{RN} = \frac{\sqrt{5} - 1}{2} \implies YJ = \frac{(\sqrt{5} - 1)RJ}{2} = \frac{\sqrt{5} - 1}{2}\sqrt{RN^2 - NJ^2} = \frac{b}{4}(\sqrt{5} - 1)\sqrt{(\sqrt{5} + 1)^2 - 1} = \frac{b}{4}\sqrt{10 + 2\sqrt{5}}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/300/figures/thmm-hinh-5.svg' | relative_url }}" alt="Hình 5: Gấp giấy tạo ngũ giác đều Trường hợp 2">
  <figcaption>Hình 5 — Ngũ giác đều $MNPQR$ (Trường hợp 2)</figcaption>
</figure>

Từ đó:
$$a\sqrt{2} = BD = BJ + DY + YJ = \frac{b}{2} + \frac{b(\sqrt{5} + 1)}{4} + \frac{b}{4}\sqrt{10 + 2\sqrt{5}} \implies 4\sqrt{2}a = \left(3 + \sqrt{5} + \sqrt{10 + 2\sqrt{5}}\right)b. \qquad (*)$$
Từ $(*)$ có $b \approx 0{,}6257a$, $AN = a - NB \approx 0{,}5575a$, $AM = a - MD \approx 0{,}2840a$.

Cách dựng chính xác khá phức tạp nên ta có thể gấp giấy tạo hình gần đúng $MNPQR$ như sau:
(1) $AB \xrightarrow{EF} DC$ có $EF$; (2) $AD \xrightarrow{HK} BC$ có $HK$ và $O$; (3) $AB \xrightarrow{AC} AD$ có $AC$; (4) $AB \to AS$ có $S \in EF$ và $G$; (5) $AB \xrightarrow{AV} AU$ có $AV$; (6) $AV \xrightarrow{AT} AS$ có $AT$; (7) $AT \to AN$ có $N \in AB$; (8) $HG \to AM$ có $M \in AD$; (9) $BNM \xrightarrow{BD} BPQ$ có $P, Q$; (10) $MNP \to MRQ$ có $R \in BD$.

Theo cách dựng ta có:
$$AM = HG = \frac{a\operatorname{tg} 30^\circ}{2} \approx 0{,}2886a \; (\text{sai số } 0{,}005a); \qquad AN = AT = \frac{a}{2\cos 26^\circ 15'} \approx 0{,}5575a \; (\text{sai số } 0{,}0001a).$$

*Các bạn sau có lời giải tốt được nhận tặng phẩm:* 1) Bùi Văn Đại, 11T, PTCTT ĐH KHTN – ĐHQG Hà Nội; 2) Phan Đức Thiện, 11T, THPT NK Hà Tĩnh. — *PHI PHI*
