---
layout: thtt_article
title: "Vận dụng tính chất đường phân giác trong tam giác để giải toán"
slug: "02-van-dung-tinh-chat-duong-phan-giac-trong-tam-giac"
section: "Dành cho Trung học cơ sở"
author: "Phan Thế Hải (GV THCS Hồ Xuân Hương, Quỳnh Lưu, Nghệ An)"
issue: 302
month: "08"
year: 2002
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/302/02-van-dung-tinh-chat-duong-phan-giac-trong-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/302/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Tạp chí Toán học và Tuổi trẻ 3/2002 đã đăng lời giải bài T5/293 với hai cách giải, trong đó cách thứ nhất sử dụng đến tính chất đường phân giác trong tam giác để chứng minh $AB + AC > 2BC$. Ta thấy điều kiện $IG \perp AI$ trong giả thiết là để cho $AI > 2DI$ và tam giác $ABC$ không cân tại $A$. Nếu tam giác $ABC$ có thêm điều kiện $AB < AC$ thì muốn có $AI > 2DI$ ta chỉ cần cho ràng buộc: $IG$ cắt tia $MB$ là đủ. Trước hết có nhận xét sau:

**Nhận xét 1.** Cho $\triangle ABC$ với $AB < AC$. Gọi $AD$ là đường phân giác trong, $AM$ là đường trung tuyến của tam giác đó thì $M$ nằm giữa $C$ và $D$ (h.1). Thật vậy ta có:
$$\frac{BM}{CM} = 1 > \frac{AB}{AC} = \frac{BD}{CD} \implies \frac{BC}{CM} > \frac{BC}{CD} \implies CD > CM \implies M \text{ nằm giữa } C \text{ và } D.$$
Gọi $I$ là tâm đường tròn nội tiếp $\triangle ABC$ thì:
$$\frac{AI}{ID} = \frac{AB}{BD} = \frac{AC}{CD} = \frac{AB + AC}{BD + CD} = \frac{AB + AC}{BC}. \qquad (1)$$

**Bài toán 1.** *Cho $\triangle ABC$ ($AB < AC$). Gọi $G, I$ lần lượt là trọng tâm, tâm đường tròn nội tiếp tam giác và $GI$ cắt tia $MB$ tại $K$. Chứng minh rằng $AB + AC > 2BC$.*

**Lời giải.** Gọi $D, M$ là các giao điểm tương ứng của $AI$ và $AG$ với $BC$. Từ $I$ kẻ đường thẳng song song với $BC$, cắt $GM$ tại $J$, khi đó theo Nhận xét 1, $J$ nằm giữa $G$ và $M$ nên:
$$\frac{AI}{ID} = \frac{AJ}{JM} > \frac{AG}{GM} = 2. \qquad (2)$$
Từ (1), (2) suy ra $AB + AC > 2BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/302/figures/hinh-1-phan-giac.svg' | relative_url }}" alt="Hình 1: Trường hợp AB + AC > 2BC">
  <figcaption>Hình 1</figcaption>
</figure>

Từ kết quả bài toán 1 đặt ra cho chúng ta câu hỏi: Khi nào thì $AB + AC < 2BC$? Kết quả sau đây sẽ trả lời câu hỏi đó.

**Bài toán 2.** *Cho $\triangle ABC$ ($AB < AC$) gọi $I$ là tâm đường tròn nội tiếp và $G$ là trọng tâm tam giác và $GI$ cắt tia $DC$ tại $K$. Chứng minh rằng $AB + AC < 2BC$.*

**Lời giải.** Gọi giao điểm của $AI$ và $AG$ với $BC$ lần lượt là $D$ và $M$. Qua $G$ kẻ đường thẳng song song với $DM$, cắt $ID$ tại $J$ thì $J$ nằm giữa $I$ và $D$ theo Nhận xét 1 nên:
$$\frac{AI}{ID} < \frac{AJ}{JD} = \frac{AG}{GM} = 2. \qquad (3)$$
Từ (1), (3) suy ra $AB + AC < 2BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/302/figures/hinh-2-phan-giac.svg' | relative_url }}" alt="Hình 2: Trường hợp AB + AC < 2BC">
  <figcaption>Hình 2</figcaption>
</figure>

Ta xét xem khi nào $AB + AC = 2BC$.

**Bài toán 3.** *Cho $\triangle ABC$ ($AB < AC$). $I, G$ lần lượt là tâm đường tròn nội tiếp, trọng tâm tam giác đó. Khi đó $IG \parallel BC$ nếu và chỉ nếu $AB + AC = 2BC$.*

**Lời giải.** $IG \parallel BC \iff \dfrac{AI}{ID} = \dfrac{AG}{GM} = 2$ (h.3). Theo (1) điều này xảy ra $\iff AB + AC = 2BC$.

Phần tiếp theo ta sẽ khai thác bài toán 3 để có thêm các kết quả khác.

**Nhận xét 2.** Đặt $BC = a,\; AC = b,\; AB = c$; $c < b,\; c + b = 2a$. Khi đó $IG \parallel BC$, theo Nhận xét 1 thì $\dfrac{b}{CD} = \dfrac{c}{BD} = \dfrac{b + c}{a} = 2$ và $DM = DC - MC = \dfrac{b - a}{2}$. Suy ra $IG = \dfrac{2}{3}DM = \dfrac{b - a}{3}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/302/figures/hinh-3-phan-giac.svg' | relative_url }}" alt="Hình 3: Trường hợp IG song song BC khi AB + AC = 2BC">
  <figcaption>Hình 3</figcaption>
</figure>

Nếu lấy $a = 3,\; b = 4,\; c = 2$ thì $IG = 1/3$ và đây chính là nội dung bài toán T4/227 trong THTT 9/1996. Nếu lấy $a = 6,\; b = 7,\; c = 5$ thì $IG = 1/3$ và đó là nội dung bài T4/229 trong THTT 11/1996.

Bây giờ gọi $N$ là trung điểm của $AC$, $P$ là trung điểm của $AB$. Khi đó $\triangle IDC = \triangle INC$ ($IC$ chung, $\widehat{NCI} = \widehat{DCI}$ và $DC = \dfrac{b}{2} = NC$). Do đó $\widehat{N_1} = \widehat{D_1} \implies \widehat{N_2} = \widehat{D_2} \implies \widehat{AIN} = \widehat{ABC}$ (do $AI$ là phân giác của $\widehat{BAC}$). Tương tự $\widehat{AIP} = \widehat{ACB}$. $\qquad (4)$

Giả sử $K$ là giao điểm của $CI$ và $AB$ thì $K$ nằm giữa $B$ và $P$ (vì theo Nhận xét 1 và $a = \dfrac{b + c}{2} < \dfrac{b + b}{2} = b$). Vậy $\widehat{AIP} < \widehat{CID} \implies \widehat{ACB} < \widehat{CID}$ (theo (4)), suy ra $\widehat{ACB} < \widehat{CIN}$ ($\widehat{CIN} = \widehat{CID}$). Từ đó $\widehat{GIC} < \widehat{GIN}$ ($IG \parallel BC$) và chúng ta có kết quả:

**Bài toán 4.** *Cho $\triangle ABC$ ($AB < AC$). Gọi $G, I$ lần lượt là trọng tâm và tâm đường tròn nội tiếp tam giác đó, $N$ là trung điểm $AC$. Chứng minh rằng nếu $AB + AC = 2BC$ thì $\widehat{GIC} < \widehat{GIN}$.*

**Nhận xét 3.** Nếu $\triangle ABC$ có $\widehat{B} = 90^\circ,\; AB = 6$ và $BC = 8$ thì lúc đó $AC = 10$. Tam giác này thỏa mãn điều kiện $b + c = 2a$. Trở lại phần phân tích để dẫn đến bài toán 4 (hình 3), ta có $\widehat{AIN} = \widehat{ABC} = 90^\circ$. Đây chính là nội dung của bài toán T4/205 trong THTT 7/1994.

Hi vọng rằng các bạn có thể tìm được nhiều kết quả thú vị trong các bài toán khác nữa.
