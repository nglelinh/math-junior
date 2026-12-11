---
layout: thtt_article
title: "Giải được bài toán chưa hẳn là kết thúc"
slug: "02-giai-duoc-bai-toan-chua-han-la-ket-thuc"
section: "Dành cho Trung học cơ sở"
author: "Đặng Văn Biểu (GV THCS Đông Dư, Gia Lâm, Hà Nội)"
issue: 307
month: "01"
year: 2003
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/307/02-giai-duoc-bai-toan-chua-han-la-ket-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/307/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Tìm được lời giải một bài toán thì thật sung sướng nhưng nếu quá vui mà dừng lại để tọa hưởng thì thật là đáng tiếc vì còn biết bao điều mới lạ vẫn còn ẩn dấu trong đó. Nếu ta biết khai thác bài toán vừa giải bằng cách xét các trường hợp tương tự, khái quát hóa thì chắc chắn sẽ khám phá được những bài toán mới thú vị. Xin bắt đầu từ bài toán đơn giản dưới đây.

**Bài toán 1.** *Cho tam giác $ABC$. Gọi $M$ là một điểm nào đó thuộc cạnh $BC$. Lấy các điểm $D$ trên $AC$ và $E$ trên $AB$ sao cho $MD \parallel AB$ và $ME \parallel AC$ (nếu $M$ trùng $B$ thì lấy $D$ trùng $A$, nếu $M$ trùng $C$ thì lấy $E$ trùng $A$). Giả sử diện tích các tam giác $MBE$ và $MCD$ là $S(MBE) = c^2$, $S(MCD) = b^2$. Chứng minh rằng*
$$S(ABC) = (b + c)^2. \qquad (1)$$

**Lời giải.** Đặt $S(ABC) = x^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/307/figures/thcs-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1 và Bài toán 2">
  <figcaption>Hình 1</figcaption>
</figure>

Trên hình 1 dễ thấy $\triangle MBE \backsim \triangle CBA$ nên $\dfrac{c}{x} = \dfrac{MB}{BC}$.

$\triangle MCD \backsim \triangle BCA$ nên $\dfrac{b}{x} = \dfrac{MC}{BC}$.

Từ đó
$$\frac{b + c}{x} = \frac{MB + MC}{BC} = 1 \implies x = b + c \implies S(ABC) = x^2 = (b + c)^2$$
hay $\sqrt{S(ABC)} = \sqrt{S(MCD)} + \sqrt{S(MBE)}$.

Từ kết quả bài toán 1 suy ra ngay $S(ADME) = 2bc$. Dễ thấy kết quả trên vẫn đúng khi $M$ trùng với $B$ ($c = 0$) hoặc $M$ trùng với $C$ ($b = 0$).

Bài toán đã giải xong. Nhưng nếu suy nghĩ thêm sẽ xuất hiện câu hỏi: Nếu $M'$ nằm trên đường thẳng $BC$ nhưng không thuộc đoạn $BC$, chẳng hạn $M'$ thuộc tia đối của tia $BC$ thì diện tích các tam giác $ABC$, $M'BE'$, $M'CD'$ liên hệ với nhau theo hệ thức nào?

Dựng hình bình hành $M'E'BF$ (h. 1) thì $S(M'BF) = S(M'BE') = c^2$. Đặt $S(M'CD') = b^2$.

Áp dụng kết quả BT 1 coi điểm $B$ thuộc cạnh $M'C$ của $\triangle D'M'C$ thì $b = x + c \implies S(ABC) = x^2 = (b - c)^2$.

Tương tự khi $M$ thuộc tia đối của tia $CB$ thì $S(ABC) = (c - b)^2$. Ta có:

**Bài toán 2.** *Với giả thiết như bài toán 1, chỉ khác là điểm $M$ nằm trên đường thẳng $BC$ nhưng không thuộc đoạn $BC$ thì:*
$$S(ABC) = (b - c)^2. \qquad (2)$$

Ta lại xét nếu điểm $M$ nằm bên trong $\triangle ABC$ thì sẽ có hệ thức gì giữa diện tích các tam giác tạo thành bởi các đường thẳng qua $M$ mà song song với các cạnh của $\triangle ABC$?

**Bài toán 3.** *Qua điểm $M$ nằm trong $\triangle ABC$ kẻ các đường thẳng $DK \parallel AB$, $EF \parallel AC$, $PQ \parallel BC$ ($D$ và $Q$ thuộc $AC$, $E$ và $P$ thuộc $AB$, $K$ và $F$ thuộc $BC$). Giả sử $S(MPE) = c^2$, $S(MQD) = b^2$, $S(MKF) = a^2$. Tính $S(ABC)$ theo $a, b, c$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/307/figures/thcs-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán 3">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** (h. 2)

*Cách 1.* Áp dụng kết quả BT 1 ta có:
$$S(APQ) = (b + c)^2, \quad S(BEF) = (c + a)^2, \quad S(DKC) = (a + b)^2.$$

Dễ thấy
$$\begin{aligned}
S(ABC) &= S(APQ) + S(BEF) + S(DKC) - S(MPE) - S(MQD) - S(MKF) \\
&= (b + c)^2 + (c + a)^2 + (a + b)^2 - c^2 - b^2 - a^2 = (a + b + c)^2.
\end{aligned}$$

Ngoài ra có $S(AEMD) = 2bc$, $S(BKMP) = 2ca$, $S(CQMF) = 2ab$.

Hệ thức $S(ABC) = (a + b + c)^2 \quad (3)$ thật đẹp, phải không các bạn!

Khi $M$ thuộc cạnh $BC$ thì $a = 0$, và ta thấy lại kết quả bài toán 1.

*Cách 2.* Chứng minh trực tiếp *(của Nguyễn Đức Vũ, 9A, THCS Đông Dư, Gia Lâm, Hà Nội)*. Đặt $S(ABC) = x^2$.

Từ $\triangle MKF \backsim \triangle ABC$ có $\dfrac{KF}{BC} = \dfrac{a}{x}$;

$\triangle DMQ \backsim \triangle ABC$ có $\dfrac{MQ}{BC} = \dfrac{b}{x}$;

$\triangle EPM \backsim \triangle ABC$ có $\dfrac{MP}{BC} = \dfrac{c}{x}$.

Từ các đẳng thức trên ta có:
$$\frac{a + b + c}{x} = \frac{KF + MQ + MP}{BC} = \frac{KF + FC + BK}{BC} = 1 \implies x = a + b + c$$
hay $S(ABC) = (a + b + c)^2$.

Còn $M$ nằm ngoài $\triangle ABC$ như ở hình 3 thì sao?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/307/figures/thcs-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bài toán 4">
  <figcaption>Hình 3</figcaption>
</figure>

*Trường hợp $M$ thuộc góc $xAy$:*

Sử dụng kí hiệu và lập luận tương tự cách 2 lời giải BT 3 ta thấy các tam giác $MKF$, $EPM$, $DMQ$ đều đồng dạng với $\triangle ABC$ nên có $\dfrac{a}{x} = \dfrac{KF}{BC}$, $\dfrac{c}{x} = \dfrac{MP}{BC}$, $\dfrac{b}{x} = \dfrac{MQ}{BC}$, từ đó
$$\frac{a - b - c}{x} = \frac{KF - MQ - MP}{BC} = \frac{KF - CF - KB}{BC} = 1 \implies x = a - b - c.$$

Vậy $S(ABC) = (a - b - c)^2$. Khi $M$ thuộc $Ax$ hoặc thuộc $Ay$ thì $b = 0$ hoặc $c = 0$ ta thấy lại kết quả bài toán 2.

*Trường hợp $M'$ thuộc góc $BAC$ nhưng nằm ngoài $\triangle ABC$:*

Lập luận tương tự như trên ta có:
$$S(ABC) = x^2 = (b' + c' - a')^2.$$

Khi $M$ thuộc cạnh $BC$ thì $a' = 0$, ta thấy lại kết quả bài toán 1.

Khi $M$ nằm ngoài $\triangle ABC$ mà ở các miền khác hai trường hợp trên ta cũng có các hệ thức tương tự. Ta đã chứng minh được:

**Bài toán 4.** *Cho điểm $M$ nằm ngoài $\triangle ABC$, $M$ thuộc góc $BAC$ hoặc góc đối đỉnh của góc $BAC$. Qua $M$ kẻ các đường thẳng $DK \parallel AB$, $EF \parallel AC$, $PQ \parallel BC$ ($D$ và $Q$ thuộc đường thẳng $AC$, $E$ và $P$ thuộc đường thẳng $AB$, $K$ và $F$ thuộc đường thẳng $BC$). Giả sử $S(MPE) = c^2$, $S(MQD) = b^2$, $S(MKF) = a^2$, thì $S(ABC) = (b + c - a)^2$.*

Tóm lại từ bài toán 1 khá đơn giản ta dẫn đến xét các bài toán 3 và 4 tổng quát hơn, xét đủ các vị trí tương đối của $M$ đối với tam giác $ABC$. Các bạn hãy thử giải bài toán dưới đây rồi tìm ra những bài toán mới tổng quát hơn:

**Bài toán.** *Cho tam giác $ABC$. Gọi $M$ là một điểm nào đó thuộc cạnh $BC$. Lấy các điểm $D$ trên $AC$ và $E$ trên $AB$ sao cho $MD \parallel AB$ và $ME \parallel AC$. Chứng minh rằng*
$$S(ABC) = \frac{BA}{BE} \cdot S(MBE) + \frac{CA}{CD} \cdot S(MCD).$$
