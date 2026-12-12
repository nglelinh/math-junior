---
layout: thtt_article
title: "Ứng dụng của định lí Van Aubel trong tam giác"
slug: "02-ung-dung-cua-dinh-li-van-aubel-trong-tam-giac"
section: "Dành cho Trung học cơ sở"
author: "Đoàn Quốc Việt (GV THCS Hồng Bàng, Hải Phòng)"
issue: 451
month: "01"
year: 2015
magazine_pages: "2–4, 28"
pages: "2–4, 28"
lang: vi
permalink: /thtt/451/02-ung-dung-cua-dinh-li-van-aubel-trong-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/451/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

*Van Aubel là người tìm ra hệ thức rất đẹp về các đường đồng quy trong tam giác. Trong bài viết này, chúng tôi xin giới thiệu và đưa ra một vài ứng dụng của định lí Van Aubel.*

## Định lí Van Aubel

*Trên ba cạnh $BC, CA, AB$ của tam giác $ABC$ lần lượt lấy ba điểm $M, N, K$ sao cho $AM, BN, CK$ đồng quy tại $E$. Khi đó:*

$$\frac{AE}{EM} = \frac{AK}{KB} + \frac{AN}{NC}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/451/figures/fig-02-hinh-1.svg' | relative_url }}" alt="Hình 1 — Định lí Van Aubel">
  <figcaption>Hình 1</figcaption>
</figure>

**Chứng minh.** (Hình 1)

**Cách 1:** Áp dụng định lí Menelaus cho $\triangle ABM$ và ba điểm $K, E, C$ thẳng hàng, ta có:

$$\frac{AK}{KB} \cdot \frac{BC}{CM} \cdot \frac{ME}{AE} = 1 \Rightarrow \frac{AK}{KB} = \frac{CM}{BC} \cdot \frac{AE}{ME}. \tag{1}$$

Áp dụng định lí Menelaus cho $\triangle ACM$ và ba điểm $B, E, N$ thẳng hàng, ta có:

$$\frac{AN}{NC} \cdot \frac{BC}{BM} \cdot \frac{ME}{AE} = 1 \Rightarrow \frac{AN}{NC} = \frac{BM}{BC} \cdot \frac{AE}{ME}. \tag{2}$$

Từ (1) và (2) suy ra:

$$\frac{AN}{NC} + \frac{AK}{KB} = \frac{AE}{EM} \cdot \left(\frac{CM}{BC} + \frac{BM}{BC}\right) = \frac{AE}{EM}. \quad \square$$

**Cách 2:** Qua $A$ kẻ đường thẳng song song với $BC$ cắt tia $CK$ và tia $BN$ lần lượt tại $D$ và $F$. Áp dụng hệ quả của định lí Thales, ta có:

$$\frac{AE}{EM} = \frac{AD}{CM} = \frac{AF}{BM}.$$

Suy ra

$$\frac{AE}{EM} = \frac{AD + AF}{CM + BM} = \frac{AD + AF}{BC} = \frac{AD}{BC} + \frac{AF}{BC}. \tag{1}$$

Cũng theo hệ quả của định lí Thales, ta có:

$$\frac{AD}{BC} = \frac{AK}{KB} \tag{2} \quad \text{và} \quad \frac{AF}{BC} = \frac{AN}{NC}. \tag{3}$$

Thay (2) và (3) vào (1) ta được:

$$\frac{AE}{EM} = \frac{AK}{KB} + \frac{AN}{NC}. \quad \square$$

**Cách 3:** Ta có

$$\frac{AK}{KB} = \frac{S_{AKE}}{S_{BKE}} = \frac{S_{AEC}}{S_{BEC}}, \qquad \frac{AN}{NC} = \frac{S_{ANE}}{S_{CEN}} = \frac{S_{AEB}}{S_{BEC}}.$$

Suy ra

$$\frac{AK}{KB} + \frac{AN}{NC} = \frac{S_{AEC} + S_{AEB}}{S_{BEC}}. \tag{1}$$

Lại có

$$\frac{AE}{ME} = \frac{S_{AEB}}{S_{BEM}} = \frac{S_{AEC}}{S_{CEM}} = \frac{S_{AEB} + S_{AEC}}{S_{BEM} + S_{CEM}} = \frac{S_{AEB} + S_{AEC}}{S_{BEC}}. \tag{2}$$

Từ (1) và (2) suy ra $\dfrac{AE}{ME} = \dfrac{AK}{KB} + \dfrac{AN}{NC}$. $\square$

### Mở rộng

*Định lí Van Aubel vẫn còn đúng trong trường hợp điểm $M$ nằm trên cạnh $BC$ còn hai điểm $K, N$ lần lượt nằm trên tia đối của hai tia $BA, CA$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/451/figures/fig-02-hinh-2.svg' | relative_url }}" alt="Hình 2 — Mở rộng định lí Van Aubel">
  <figcaption>Hình 2</figcaption>
</figure>

Thật vậy, ta có (Hình 2):

$$\frac{AE}{EM} = \frac{S_{ABE}}{S_{BEM}} = \frac{S_{ACE}}{S_{CEM}} = \frac{S_{ABE} + S_{ACE}}{S_{BEM} + S_{CEM}} = \frac{S_{ABEC}}{S_{BEC}}.$$

Ta có

$$\frac{AK}{KB} = \frac{S_{AKC}}{S_{BKC}} = \frac{S_{AKE}}{S_{BKE}} = \frac{S_{AKC} - S_{AKE}}{S_{BKC} - S_{BKE}} = \frac{S_{AEC}}{S_{BEC}}; \qquad \text{tương tự: } \frac{AN}{NC} = \frac{S_{AEB}}{S_{BEC}}.$$

Suy ra

$$\frac{AK}{KB} + \frac{AN}{NC} = \frac{S_{AEC}}{S_{BEC}} + \frac{S_{AEB}}{S_{BEC}} = \frac{S_{ABEC}}{S_{BEC}}, \quad \text{do đó } \frac{AE}{ME} = \frac{AK}{KB} + \frac{AN}{NC}. \quad \square$$

## Một số ứng dụng

**Thí dụ 1 (Tính chất trọng tâm của tam giác).** *Cho tam giác $ABC$ có ba đường trung tuyến $AM, BN, CK$ cắt nhau tại $E$. Chứng minh rằng $\dfrac{AE}{AM} = \dfrac{2}{3}$.*

*Lời giải.* (Bạn đọc tự vẽ hình) Áp dụng định lí Van Aubel ta có:

$$\frac{AE}{EM} = \frac{AK}{KB} + \frac{AN}{NC} = 1 + 1 = 2 \Rightarrow AE = 2EM \Rightarrow \frac{AE}{AM} = \frac{2}{3}. \quad \square$$

*Nhận xét:* Bài này có thể chứng minh bằng cách sử dụng tính chất đường trung bình trong tam giác.

**Thí dụ 2.** *Cho tam giác $ABC$ có $BC = a, CA = b, AB = c$. Gọi $I$ là tâm đường tròn nội tiếp tam giác $ABC$, tia $AI$ cắt $BC$ tại $A'$. Tính $\dfrac{AI}{IA'}$ theo $a, b, c$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/451/figures/fig-02-hinh-3.svg' | relative_url }}" alt="Hình 3 — Thí dụ 2">
  <figcaption>Hình 3</figcaption>
</figure>

*Lời giải.* (Hình 3) Gọi $B', C'$ lần lượt là giao điểm của $BI$ và $AC$, $CI$ và $AB$. Áp dụng định lí Van Aubel ta có:

$$\frac{AI}{IA'} = \frac{AB'}{B'C} + \frac{AC'}{C'B}.$$

Theo tính chất đường phân giác trong tam giác thì $\dfrac{AB'}{B'C} = \dfrac{c}{a}; \dfrac{AC'}{C'B} = \dfrac{b}{a}$. Suy ra $\dfrac{AI}{IA'} = \dfrac{c + b}{a}$. $\square$

**Thí dụ 3.** *Trên ba cạnh $BC, CA, AB$ của tam giác $ABC$ lần lượt lấy ba điểm $H, M, N$ sao cho $AH, BM, CN$ đồng quy tại $G$. Gọi $P, Q$ lần lượt là giao điểm của $HN$ và $BM$, $HM$ và $CN$. Tia $AP$ và tia $AQ$ cắt cạnh $BC$ lần lượt tại $E$ và $F$. Chứng minh rằng:*

$$\frac{AP}{PE} + \frac{AQ}{QF} = 3\left(\frac{AN}{NB} + \frac{AM}{MC}\right).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/451/figures/fig-02-hinh-4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 3">
  <figcaption>Hình 4</figcaption>
</figure>

*Lời giải.* (Hình 4) Áp dụng định lí Van Aubel cho $\triangle ABH$ với $AE, BG, HN$ đồng quy tại $P$, ta có:

$$\frac{AP}{PE} = \frac{AN}{NB} + \frac{AG}{GH}. \tag{1}$$

Áp dụng định lí Van Aubel cho $\triangle ACH$ với $AF, CG, HM$ đồng quy tại $Q$, ta có:

$$\frac{AQ}{QF} = \frac{AM}{MC} + \frac{AG}{GH}. \tag{2}$$

Áp dụng định lí Van Aubel cho $\triangle ABC$ với $AH, BM, CN$ đồng quy tại $G$, ta có:

$$\frac{AG}{GH} = \frac{AN}{NB} + \frac{AM}{MC}. \tag{3}$$

Từ (1), (2), (3) suy ra:

$$\frac{AP}{PE} + \frac{AQ}{QF} = 3\left(\frac{AN}{NB} + \frac{AM}{MC}\right). \quad \square$$

*Nhận xét:*
- Trường hợp $H$ là trung điểm $BC$ thì $MN \parallel BC$ hay $\dfrac{AN}{NB} = \dfrac{AM}{MC} \Rightarrow \dfrac{AP}{PE} + \dfrac{AQ}{QF} = 6 \cdot \dfrac{AN}{NB}$.
- Trường hợp $G$ là trung điểm $AH$ thì $\dfrac{AN}{NB} + \dfrac{AM}{MC} = 1 \Rightarrow \dfrac{AP}{PE} + \dfrac{AQ}{QF} = 3$.

**Thí dụ 4.** *Cho tam giác $ABC$, trên ba cạnh $BC, CA, AB$ lần lượt lấy ba điểm $A', B', C'$ sao cho $AA', BB', CC'$ đồng quy tại $K$. Gọi $N, M$ lần lượt là giao điểm của $A'B'$ và $CC'$, $A'C'$ và $BB'$. Tia $AM$, tia $AN$ lần lượt cắt $BC$ tại $E, F$. Chứng minh rằng:*
a) $EN, FM, AA'$ đồng quy tại $I$.
b) $IA \cdot KA' = 3 \cdot IA' \cdot KA$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/451/figures/fig-02-hinh-5.svg' | relative_url }}" alt="Hình 5 — Thí dụ 4">
  <figcaption>Hình 5</figcaption>
</figure>

*Lời giải.* (Hình 5)

a) Áp dụng định lí Menelaus cho $\triangle ABE$ với ba điểm thẳng hàng $A', M, C'$, ta có:

$$\frac{AM}{ME} \cdot \frac{EA'}{A'B} \cdot \frac{BC'}{C'A} = 1 \Rightarrow \frac{AM}{ME} = \frac{C'A}{BC'} \cdot \frac{A'B}{EA'}.$$

Áp dụng định lí Menelaus cho $\triangle AFC$ với ba điểm thẳng hàng $A', N, B'$, ta có:

$$\frac{FN}{NA} \cdot \frac{AB'}{B'C} \cdot \frac{CA'}{A'F} = 1 \Rightarrow \frac{FN}{NA} = \frac{A'F}{CA'} \cdot \frac{B'C}{AB'}.$$

Suy ra

$$\frac{AM}{ME} \cdot \frac{EA'}{A'F} \cdot \frac{FN}{NA} = \left(\frac{C'A}{BC'} \cdot \frac{A'B}{EA'}\right) \cdot \frac{EA'}{A'F} \cdot \left(\frac{A'F}{CA'} \cdot \frac{B'C}{AB'}\right) = \frac{C'A}{BC'} \cdot \frac{A'B}{CA'} \cdot \frac{B'C}{AB'} = 1$$

(do $AA', BB'$ và $CC'$ đồng quy tại $K$ — định lí Ceva). Cũng theo định lí Ceva ta có $AA', EN$ và $FM$ đồng quy tại $I$.

b) Áp dụng định lí Van Aubel cho $\triangle ABA', \triangle ACA', \triangle AEF$ ta có:

$$\frac{AM}{ME} = \frac{AK}{KA'} + \frac{AC'}{C'B} \tag{1}; \qquad \frac{AN}{NF} = \frac{AK}{KA'} + \frac{AB'}{B'C} \tag{2}; \qquad \frac{AM}{ME} + \frac{AN}{NF} = \frac{AI}{IA'}. \tag{3}$$

Thay (1) và (2) vào (3) ta được:

$$2 \cdot \frac{AK}{KA'} + \frac{AC'}{C'B} + \frac{AB'}{B'C} = \frac{AI}{IA'}. \tag{4}$$

Áp dụng định lí Van Aubel cho $\triangle ABC$ ta có $\dfrac{AC'}{C'B} + \dfrac{AB'}{B'C} = \dfrac{AK}{KA'}$. Thay vào (4) ta được:

$$3 \cdot \frac{AK}{KA'} = \frac{AI}{IA'} \Rightarrow 3 \cdot IA' \cdot AK = KA' \cdot AI. \quad \square$$

**Thí dụ 5.** *Cho $K$ là điểm nằm trong tam giác $ABC$. Gọi $D, E, F$ lần lượt là giao điểm của $AK$ và $BC$, $BK$ và $AC$, $CK$ và $AB$. Chứng minh rằng:*

$$\frac{AK}{KD} + \frac{BK}{KE} + \frac{CK}{KF} \ge 6.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/451/figures/fig-02-hinh-6.svg' | relative_url }}" alt="Hình 6 — Thí dụ 5">
  <figcaption>Hình 6</figcaption>
</figure>

*Lời giải.* (Hình 6) Áp dụng định lí Van Aubel cho $\triangle ABC$:

$$\frac{AK}{KD} = \frac{AE}{EC} + \frac{AF}{FB}; \qquad \frac{BK}{KE} = \frac{FB}{AF} + \frac{BD}{DC}; \qquad \frac{KC}{FK} = \frac{EC}{AE} + \frac{DC}{BD}.$$

Cộng theo từng vế của các đẳng thức trên ta được:

$$\frac{AK}{KD} + \frac{BK}{KE} + \frac{KC}{FK} = \left(\frac{AE}{EC} + \frac{EC}{AE}\right) + \left(\frac{AF}{FB} + \frac{FB}{AF}\right) + \left(\frac{BD}{DC} + \frac{DC}{BD}\right) \ge 6$$

(theo bất đẳng thức Cauchy). Đẳng thức xảy ra $\Leftrightarrow E, F, D$ lần lượt là trung điểm của các cạnh $CA, AB, BC$. Khi đó $K$ là trọng tâm của $\triangle ABC$. $\square$

*Nhận xét:* Lời giải sử dụng định lí Van Aubel rất tự nhiên và đơn giản hơn phương pháp sử dụng diện tích để chứng minh bài toán này.

**Thí dụ 6.** *Cho tam giác $ABC$ có đường trung tuyến $AD$. Gọi $M$ là trung điểm $AD$; $E, F$ lần lượt là giao điểm của $BM$ và $AC$, $CM$ và $AB$. Chứng minh rằng:*

$$\frac{MF}{CM - MF} + \frac{ME}{BM - ME} = 1.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/451/figures/fig-02-hinh-7.svg' | relative_url }}" alt="Hình 7 — Thí dụ 6">
  <figcaption>Hình 7</figcaption>
</figure>

*Lời giải.* (Hình 7) Áp dụng định lí Van Aubel cho $\triangle ABC$ với $D$ là trung điểm của $BC$ và $M$ là trung điểm của $AD$ ta có:

$$\frac{BM}{ME} = \frac{BF}{AF} + \frac{BD}{DC} \Rightarrow \frac{BF}{AF} = \frac{BM}{ME} - 1 = \frac{BM - ME}{ME}. \tag{1}$$

Tương tự:

$$\frac{CM}{MF} = \frac{CE}{AE} + \frac{CD}{BD} \Rightarrow \frac{CE}{AE} = \frac{CM}{MF} - 1 = \frac{CM - MF}{MF}. \tag{2}$$

Lại có

$$\frac{AE}{CE} + \frac{AF}{BF} = \frac{AM}{MD} = 1. \tag{3}$$

Từ (1), (2) và (3) ta có:

$$\frac{MF}{CM - MF} + \frac{ME}{BM - ME} = 1. \quad \square$$

## Bài tập

1. Cho tam giác nhọn $ABC$ nội tiếp $(O)$. Gọi $D, E, F$ lần lượt là giao điểm của $AO$ và $BC$, $BO$ và $AC$, $CO$ và $AB$; $h_a, h_b, h_c$ lần lượt là các chiều cao ứng với các đỉnh $A, B, C$; $R$ và $r$ lần lượt là bán kính đường tròn ngoại tiếp và nội tiếp. Đặt $\dfrac{BD}{DC} = x; \dfrac{CE}{EA} = y; \dfrac{AF}{FB} = z$. Chứng minh rằng:

$$\frac{h_a}{xz + z + 1} + \frac{h_b}{yx + x + 1} + \frac{h_c}{zy + y + 1} = R + r.$$

2. Cho tam giác $ABC$ có $BC = a, CA = b, AB = c$. Điểm $P$ nằm trong tam giác thỏa mãn $\dfrac{S_{PBC}}{a} = \dfrac{S_{PAC}}{b} = \dfrac{S_{PBA}}{c}$. Gọi $D, E, F$ lần lượt là giao điểm của $AP$ và $BC$, $BP$ và $AC$, $CP$ và $AB$. Tính giá trị biểu thức $\dfrac{AP}{PD} + \dfrac{BP}{PE} + \dfrac{CP}{PF}$ theo $a, b, c$.

3. Cho tam giác $ABC$, trên ba cạnh $BC, CA, AB$ lần lượt lấy ba điểm $D, E, F$ sao cho $AD, BE, CF$ đồng quy tại $P$. Chứng minh rằng:

$$\frac{AP}{PD} \cdot \frac{BP}{PE} \cdot \frac{CP}{PF} = \frac{AP}{PD} + \frac{BP}{PE} + \frac{CP}{PF} + 2.$$

4. Cho tam giác $ABC$ có $AB = c, BC = a, CA = b$ và $I$ là tâm đường tròn nội tiếp. Các tia $AI, BI, CI$ lần lượt cắt $BC, CA, AB$ tại $A', B', C'$. Chứng minh rằng:

$$\frac{AI}{AA'} \cdot \frac{BI}{BB'} \cdot \frac{CI}{CC'} \le \frac{8}{27}.$$

**Lời kết.** Khi tìm tòi sâu một bài toán nào đó chúng ta cũng sẽ tìm được nhiều kết quả đẹp, định lí Van Aubel chắc chắn còn ứng dụng cho nhiều bài toán đẹp khác. Rất mong được trao đổi bài viết này với tất cả bạn đọc.
