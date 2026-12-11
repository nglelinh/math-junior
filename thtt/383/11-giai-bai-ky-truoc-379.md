---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 379)"
slug: "11-giai-bai-ky-truoc-379"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 383
month: "05"
year: 2009
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/383/11-giai-bai-ky-truoc-379/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/383/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/379

*Tìm các số nguyên $a, b$ thỏa mãn $a^2 + ab + b^2 = a^2b^2$.*

**Lời giải.** Từ giả thiết ta có $a^2 + 2ab + b^2 = a^2b^2 + ab \Leftrightarrow (a + b)^2 = ab(ab + 1)$ $(1)$.

Xét hai trường hợp sau:
1) Nếu $a + b = 0$ thì $ab(ab + 1) = 0$.
   - Với $ab = 0$, kết hợp với $a + b = 0$ suy ra $a = b = 0$.
   - Với $ab + 1 = 0 \Leftrightarrow ab = -1$, kết hợp với $a + b = 0$ suy ra hoặc $a = 1, b = -1$, hoặc $a = -1, b = 1$.
2) Nếu $a + b \ne 0$. Từ $(1)$ suy ra hai số nguyên liên tiếp $ab$ và $ab + 1$ đều dương hoặc đều âm.
   - Với $ab$ và $ab + 1$ đều dương thì $|ab| < |a + b| < |ab + 1|$, mâu thuẫn.
   - Với $ab$ và $ab + 1$ đều âm thì $|ab + 1| < |a + b| < |ab|$, mâu thuẫn.

Vậy bài toán có ba nghiệm $(a; b)$ là $(0; 0)$, $(1; -1)$ và $(-1; 1)$. $\square$

*Nhận xét.* 1) Nhiều bạn không xét trường hợp 2) nêu trên, một số bạn xét trường hợp 1) chỉ rút ra một nghiệm $a = b = 0$. 2) Cách khác: Xét $|a| \ge |b|$ thì $a^2b^2 \le 3a^2$, từ đó hoặc có $a = 0$ hoặc có $a \ne 0$ thì $b^2 \le 3$, cũng suy ra kết quả. 3) Các bạn có lời giải tốt đến từ Phú Thọ, Vĩnh Phúc, Bắc Ninh, Nghệ An. *(VIỆT HẢI)*

## Bài T2/379

*Cho tam giác $ABC$ cân tại $A$ có $\widehat{BAC} \ge 90^\circ$. Lấy điểm $M$ nằm giữa $A$ và $C$, hạ $AH$ và $CK$ cùng vuông góc với $BM$ ($H, K$ thuộc $BM$) sao cho $BH = HK + KC$. Tính độ lớn của góc $BAC$.*

**Lời giải.** (Hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/383/figures/11-t2-379.svg' | relative_url }}" alt="Hình vẽ Bài T2/379">
  <figcaption>Hình vẽ Bài T2/379</figcaption>
</figure>

- Xét $\triangle ABM$ có $\widehat{BAM} \ge 90^\circ$ (gt) nên $\widehat{ABM}$ và $\widehat{AMB}$ là các góc nhọn, suy ra $H$ nằm giữa $B$ và $M$ $(1)$.
  $\widehat{BMC}$ tù (vì kề bù với $\widehat{AMB}$ nhọn) nên $K$ nằm trên tia đối của tia $MB$ $(2)$.
  Từ $(1), (2)$ suy ra $H$ nằm giữa $B$ và $K$; $M$ nằm giữa $H$ và $K$.
- Trên tia đối của tia $KH$ lấy điểm $L$ sao cho $KL = KC$. Khi đó ta có

  $$BH = HK + KC = HK + KL = HL$$

  suy ra $H$ là trung điểm của $BL$. Như vậy, $AH$ vừa là đường cao, đồng thời là đường trung tuyến của $\triangle ABL \Rightarrow \triangle ABL$ cân tại $A \Rightarrow \widehat{ABM} = \widehat{ALK}$ $(3)$ và $AB = AL = AC$.

Dễ thấy $\triangle AKC = \triangle AKL$ (c.c.c) $\Rightarrow \widehat{MCK} = \widehat{ALK}$ $(4)$.

Từ $(3), (4)$ suy ra $\widehat{ABM} = \widehat{MCK}$. Mặt khác, $\widehat{AMB} = \widehat{KMC}$ (đối đỉnh) $\Rightarrow \widehat{BAM} = \widehat{CKM} = 90^\circ$. Vậy $\widehat{BAC} = 90^\circ$. $\square$

*Nhận xét.* 1) Tất cả các bạn tham gia giải bài đều cho lời giải đúng, tuy nhiên một số bạn thiếu lập luận về vị trí sắp xếp của các điểm $B, H, M, K$. 2) Có thể lấy điểm $N$ trên tia $HB$ sao cho $HN = HK$ để lập luận tương tự. 3) Các bạn có lời giải tốt đến từ Bắc Giang, Phú Thọ, Hà Nam, Hà Nội, Hải Phòng, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi. *(NGUYỄN XUÂN BÌNH)*

## Bài T3/379

*Giải phương trình*

$$\sqrt{\frac{5\sqrt{2} + 7}{x + 1}} + 4x = 3\sqrt{2} - 1 \qquad (1)$$

**Lời giải.** Ta có PT $(1)$ tương đương với

$$\sqrt{\frac{5\sqrt{2} + 7}{x + 1}} + 4(x + 1) = 3(\sqrt{2} + 1) \qquad (2)$$

Điều kiện $x > -1$ $(*)$. Áp dụng bất đẳng thức Cauchy cho ba số dương và chú ý rằng $5\sqrt{2} + 7 = (\sqrt{2} + 1)^3$, ta có

$$\text{VT}(2) = \sqrt{\frac{5\sqrt{2} + 7}{4(x + 1)}} + \sqrt{\frac{5\sqrt{2} + 7}{4(x + 1)}} + 4(x + 1) \ge 3\sqrt[3]{\frac{5\sqrt{2} + 7}{4(x + 1)} \cdot 4(x + 1)} = 3\sqrt[3]{5\sqrt{2} + 7} = 3(\sqrt{2} + 1) = \text{VP}(2).$$

Đẳng thức xảy ra khi và chỉ khi

$$\sqrt{\frac{5\sqrt{2} + 7}{4(x + 1)}} = 4(x + 1) = \sqrt{2} + 1 \Leftrightarrow x = \frac{\sqrt{2} - 3}{4} \quad (\text{thỏa mãn } (*)).$$

Vậy PT $(1)$ có nghiệm $x = \dfrac{\sqrt{2} - 3}{4}$. $\square$

*Nhận xét.* Sử dụng bất đẳng thức Cauchy như trên cho lời giải gọn gàng hơn. Các bạn có lời giải tốt đến từ Vĩnh Phúc, Bắc Ninh, Nghệ An, Hà Tĩnh, Khánh Hòa. *(TRẦN HỮU NAM)*

## Bài T4/379

*Tìm $a, b$ để giá trị lớn nhất của biểu thức $\big||x + 1| - 2| - (ax + b)\big|$ với $-3 \le x \le 4$ là nhỏ nhất.*

**Lời giải.** Kí hiệu $f(x) = \big||x + 1| - 2\big| - (ax + b)$, ta có $f(-1) = 2 + a - b$; $f(1) = -a - b$; $f(4) = 3 - 4a - b$. Do đó

$$3f(-1) - 5f(1) + 2f(4) = 3(2 + a - b) - 5(-a - b) + 2(3 - 4a - b) = 12.$$

Đặt $M = \max_{-3 \le x \le 4} |f(x)|$, suy ra

$$10M \ge 3|f(-1)| + 5|f(1)| + 2|f(4)| \ge |3f(-1) - 5f(1) + 2f(4)| = 12 \Rightarrow M \ge \frac{6}{5} \qquad (1)$$

$M = \dfrac{6}{5}$ khi $f(-1) = -f(1) = f(4)$, tức là

$$\begin{cases} a + b = 2 + a - b \\ a + b = 3 - 4a - b \end{cases} \Leftrightarrow \begin{cases} a = \dfrac{1}{5} \\ b = 1. \end{cases}$$

Thử lại, với $a = \dfrac{1}{5}$, $b = 1$, thì $f(x) = \big||x + 1| - 2\big| - \left(\dfrac{1}{5}x + 1\right)$.
- Với $-3 \le x \le -1$ thì $f(x) = |-x - 1 - 2| - \dfrac{1}{5}x - 1 = \dfrac{4}{5}x + 2$ nên $-\dfrac{6}{5} \le f(x) \le \dfrac{6}{5}$ hay $|f(x)| \le \dfrac{6}{5}$ $(2)$.
- Với $-1 \le x \le 1$ thì $f(x) = |x + 1 - 2| - \dfrac{1}{5}x - 1 = -\dfrac{6}{5}x$ nên $-\dfrac{6}{5} \le f(x) \le \dfrac{6}{5}$ hay $|f(x)| \le \dfrac{6}{5}$ $(3)$.
- Với $1 \le x \le 4$ thì $f(x) = |x + 1 - 2| - \dfrac{1}{5}x - 1 = \dfrac{4}{5}x - 2$ nên $-\dfrac{6}{5} \le f(x) \le \dfrac{6}{5}$ hay $|f(x)| \le \dfrac{6}{5}$ $(4)$.

Từ $(2), (3)$ và $(4)$ suy ra $|f(x)| \le \dfrac{6}{5}$ khi $-3 \le x \le 4$, đẳng thức xảy ra khi $x = 1$ hoặc $x = -1$. Do đó $M = \max_{-3 \le x \le 4} |f(x)| = \dfrac{6}{5}$ $(5)$.

Từ $(1)$ và $(5)$ ta có $M \ge \dfrac{6}{5}$ và dấu bằng xảy ra với hàm số $f(x) = \big||x + 1| - 2\big| - \left(\dfrac{1}{5}x + 1\right)$ tại $x = 1$ hoặc $x = -1$. Vậy giá trị lớn nhất nhỏ nhất bằng $\dfrac{6}{5}$ khi $a = \dfrac{1}{5}; b = 1$. $\square$

*Nhận xét.* Dạng bài toán hơi lạ với các bạn bậc THCS nên tòa soạn không nhận được lời giải của bạn nào. Các bạn có thể tham khảo thêm bài toán T7/368 (tháng 6-2008). *(PHẠM THỊ BẠCH NGỌC)*

## Bài T5/379

*Cho hình chữ nhật $ABCD$, $I$ là trung điểm của $CD$, $E$ thuộc cạnh $AB$. Qua $I$ kẻ $IM$ vuông góc với $DE$, cắt $AD$ ở $H$. Qua $I$ kẻ $IN$ vuông góc với $CE$, cắt $BC$ ở $K$. Gọi $G$ là giao điểm của $EI$ và $HK$. Chứng minh rằng:*
*a) Năm điểm $E, G, N, K, B$ cùng thuộc một đường tròn.*
*b) Năm điểm $E, G, M, H, A$ cùng thuộc một đường tròn.*

**Lời giải.** (Hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/383/figures/11-t5-379.svg' | relative_url }}" alt="Hình vẽ Bài T5/379">
  <figcaption>Hình vẽ Bài T5/379</figcaption>
</figure>

Áp dụng hệ thức lượng trong các tam giác vuông $IDH$ và $ICK$, ta có $IM \cdot IH = ID^2$ và $IN \cdot IK = IC^2$, mà $IC = ID$ nên $IM \cdot IH = IN \cdot IK$. Từ đó $\dfrac{IM}{IK} = \dfrac{IN}{IH}$, do đó $\triangle IMN \backsim \triangle IKH$ (c.g.c). Suy ra $\widehat{IMN} = \widehat{IKH}$ $(1)$.

Lại có tứ giác $EMIN$ nội tiếp (do $\widehat{N} = \widehat{M} = 90^\circ$) nên $\widehat{IMN} = \widehat{IEN}$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $\widehat{IEN} = \widehat{IKH}$, do đó tứ giác $EGNK$ nội tiếp. Suy ra $\widehat{EGK} = \widehat{ENK} = 90^\circ$.

Kết hợp với $\widehat{EBK} = 90^\circ$, ta suy ra $E, G, N, B, K$ cùng nằm trên đường tròn đường kính $EK$.

Từ $\widehat{EMH} = \widehat{EGH} = \widehat{EAH} = 90^\circ$, suy ra $A, E, G, M, H$ cùng nằm trên đường tròn đường kính $EH$. $\square$

*Nhận xét.* Hầu hết các bạn giải theo cách trên; một số bạn dùng "Định lí bốn điểm". Các bạn có lời giải ngắn gọn hơn cả đến từ Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hà Nội, Hải Dương, Nghệ An, Hà Tĩnh, Khánh Hòa, Quảng Ngãi, Đồng Nai, Đà Nẵng, TP. Hồ Chí Minh, Bình Định. *(PHAN THỊ MINH NGUYỆT)*

## Bài T6/379

*Cho tam giác $ABC$. Chứng minh rằng*

$$\cos A\cos B\cos C \le \frac{1}{8}\cos(B - C)\cos(C - A)\cos(A - B).$$

**Lời giải.** Ta xét các trường hợp sau:

- *Trường hợp 1.* Tam giác $ABC$ có một góc tù. Giả sử $A > 90^\circ$. BĐT cần chứng minh tương đương với

  $$\cos A(\cos(B + C) + \cos(B - C)) \le \frac{1}{8}\cos(B - C)(\cos(C - B) + \cos(C + B - 2A))$$

  $$\Leftrightarrow 8\cos A(-\cos A + \cos(B - C)) \le \cos(B - C)(\cos(B - C) - \cos 3A)$$

  $$\Leftrightarrow -8\cos^2 A + 8\cos A\cos(B - C) \le \cos^2(B - C) - \cos(B - C)(4\cos^3 A - 3\cos A)$$

  $$\Leftrightarrow \cos A\cos(B - C)(4\cos^2 A + 5) \le \cos^2(B - C) + 8\cos^2 A.$$

  BĐT đúng vì với $A > 90^\circ$ thì $\cos A < 0$; $\cos(B - C) > 0 \Rightarrow \text{VT} < 0 < \text{VP}$ (đẳng thức không xảy ra).

- *Trường hợp 2.* Tam giác $ABC$ không tù. Ta có $2\cos(B - C)\sin(B + C) = \sin 2B + \sin 2C$. Áp dụng BĐT Cauchy cho hai số không âm, ta có

  $$2\cos(B - C)\sin A = \sin 2B + \sin 2C \ge 2\sqrt{\sin 2B\sin 2C}.$$

  Vì $\sin A > 0$ nên $\cos(B - C) \ge \dfrac{\sqrt{\sin 2B\sin 2C}}{\sin A}$. Tương tự, có

  $$\cos(C - A) \ge \frac{\sqrt{\sin 2C\sin 2A}}{\sin B}, \qquad \cos(A - B) \ge \frac{\sqrt{\sin 2A\sin 2B}}{\sin C}.$$

  Nhân theo vế ba bất đẳng thức trên (các vế không âm), ta được

  $$\cos(B - C)\cos(C - A)\cos(A - B) \ge \frac{\sin 2A\sin 2B\sin 2C}{\sin A\sin B\sin C}.$$

  Mà $\dfrac{\sin 2A\sin 2B\sin 2C}{\sin A\sin B\sin C} = 8\cos A\cos B\cos C$, từ đó suy ra $\cos A\cos B\cos C \le \dfrac{1}{8}\cos(B - C)\cos(C - A)\cos(A - B)$ (đpcm).

Đẳng thức xảy ra khi và chỉ khi $\sin 2A = \sin 2B = \sin 2C \Leftrightarrow A = B = C$, hay tam giác $ABC$ đều. $\square$

*Nhận xét.* Nhiều bạn đã bỏ qua trường hợp tam giác $ABC$ tù, khi đó cả hai vế đều có thể âm. Các bạn có lời giải tốt đến từ Quảng Ninh, Phú Thọ, Thanh Hóa, Nghệ An, Quảng Trị, Đà Nẵng. *(NGUYỄN ANH DŨNG)*

## Bài T7/379

*Giải phương trình*

$$3^x(4^x + 6^x + 9^x) = 25^x + 2\cdot 16^x.$$

**Lời giải.** Giả sử $\alpha$ là một nghiệm của PT đã cho, khi đó ta có

$$(27^\alpha - 14^\alpha) + (18^\alpha - 16^\alpha) = (25^\alpha - 12^\alpha) + (16^\alpha - 14^\alpha) \Leftrightarrow f(14) = f(12) \qquad (1)$$

trong đó $f(t) = ((t + 13)^\alpha - t^\alpha) + ((t + 4)^\alpha - (t + 2)^\alpha)$, $t > 0$.

Ta có $f'(t) = \alpha\left(((t + 13)^{\alpha-1} - t^{\alpha-1}) + ((t + 4)^{\alpha-1} - (t + 2)^{\alpha-1})\right)$.
- Nếu $\alpha > 1$ hoặc $\alpha < 0$ thì $f'(t) > 0, \forall t > 0$ suy ra $f(t)$ đồng biến trên khoảng $(0; +\infty) \Rightarrow f(14) > f(12)$ (mâu thuẫn với $(1)$).
- Nếu $0 < \alpha < 1$ thì $f'(t) < 0, \forall t > 0$, suy ra $f(t)$ nghịch biến trên khoảng $(0; +\infty) \Rightarrow f(14) < f(12)$ (mâu thuẫn với $(1)$).

Suy ra $\alpha$ chỉ có thể là $0$ hoặc $1$. Thử lại dễ thấy $x = 0$ và $x = 1$ là hai nghiệm của PT đã cho. $\square$

*Nhận xét.* Mấu chốt của bài toán là sử dụng tính đồng biến nghịch biến của hàm số (hoặc định lí Lagrange). Các bạn có lời giải tốt đến từ Bình Định, Bến Tre, Phú Thọ, Quảng Nam, Đồng Tháp, Hải Dương, Vĩnh Phúc, Hà Nội, Đà Nẵng. *(NGUYỄN THANH HỒNG)*

## Bài T8/379

*Chứng minh rằng hình hợp bởi sáu hình cầu có đường kính là sáu cạnh của một tứ diện thì chứa tứ diện đó.*

**Lời giải.** *(Trước hết, xin lỗi bạn đọc về sai sót trong đề bài: thuật ngữ "nửa hình cầu" cần được thay bởi thuật ngữ "hình cầu").*

Giả sử $ABCD$ là tứ diện. Lấy $M$ bất kì trong $ABCD$. Gọi $(P)$ là mặt phẳng qua $M$, vuông góc với $AM$. Mặt phẳng $(P)$ chia không gian thành hai phần: phần chứa điểm $A$ được gọi là nửa không gian bờ $(P)$-chứa $A$; phần không chứa điểm $A$ được gọi là nửa không gian bờ $(P)$-không chứa $A$.

Vì $M$ nằm trong tứ diện $ABCD$ nên các điểm $B, C, D$ không thể cùng thuộc nửa không gian bờ $(P)$-chứa $A$. Không mất tính tổng quát giả sử $B$ thuộc nửa không gian bờ $(P)$-không chứa $A$. Đương nhiên, $\widehat{AMB} > 90^\circ$. Suy ra $M$ thuộc hình cầu đường kính $AB$. Do đó, $M$ thuộc hình hợp bởi sáu hình cầu có đường kính là sáu cạnh của tứ diện $ABCD$ (đpcm). $\square$

*Nhận xét.* Rất ít bạn tham gia giải, nhiều bạn giải sai. Một vài bạn giải đúng nhờ $\widehat{AMB} + \widehat{AMC} + \widehat{AMD} + \widehat{BMC} + \widehat{BMD} + \widehat{CMD} > 540^\circ$ hoặc hệ thức $V_{MBCD}\overrightarrow{MA} + V_{MCDA}\overrightarrow{MB} + V_{MDAB}\overrightarrow{MC} + V_{MABC}\overrightarrow{MD} = \vec{0}$. Bạn Lê Văn Huỳnh (Hải Dương) đề xuất kết quả tổng quát với 4 hình cầu đường kính $AB, BC, CD, DA$; lời giải trên còn chứng minh được kết quả mạnh hơn với 3 hình cầu đường kính $AB, AC, AD$. Các bạn có lời giải tốt đến từ Hà Nội, Thanh Hóa, Phú Yên, Quảng Nam. *(NGUYỄN MINH HÀ)*

## Bài T9/379

*Cho tam giác $ABC$. Lấy các cặp điểm $A_1, A_2; B_1, B_2; C_1, C_2$ theo thứ tự thuộc các cạnh $BC, CA, AB$ sao cho lục giác $A_1A_2B_1B_2C_1C_2$ lồi, có các cặp cạnh đối diện bằng nhau và diện tích của các tam giác $AA_1A_2, BB_1B_2, CC_1C_2$ bằng nhau. Chứng minh rằng các đường thẳng $A_1B_2, B_1C_2, C_1A_2$ đồng quy.*

**Lời giải.** (Hình vẽ). Dựng các hình bình hành $A_1A_2MC_2$, $B_1B_2NA_2$ và $C_1C_2PB_2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/383/figures/11-t9-379.svg' | relative_url }}" alt="Hình vẽ Bài T9/379">
  <figcaption>Hình vẽ Bài T9/379</figcaption>
</figure>

Từ giả thiết đề ra ta có

$$\frac{S_{AA_1A_2}}{S_{ABC}} = \frac{S_{BB_1B_2}}{S_{BAC}} = \frac{S_{CC_1C_2}}{S_{CAB}} \Rightarrow \frac{A_1A_2}{BC} = \frac{B_1B_2}{CA} = \frac{C_1C_2}{AB} \qquad (*)$$

Lại vì $A_1A_2 = C_2M$ và $\widehat{C_1C_2M} = \widehat{ABC}$, nên từ $(*)$ ta thấy $\triangle C_1C_2M \backsim \triangle ABC$. Từ đó $\widehat{C_2C_1M} = \widehat{BAC}$ và $\dfrac{C_1M}{AC} = \dfrac{C_1C_2}{AB} = \dfrac{B_1B_2}{AC}$. Dẫn đến $C_1M \parallel AC$ và $C_1M = B_1B_2$. Vậy tứ giác $B_1B_2C_1M$ là hình bình hành. Hoàn toàn tương tự ta cũng thấy các tứ giác $A_1A_2B_1P$, $C_1C_2A_1N$ là hình bình hành.

Do đó $PB_2 = C_1C_2$; $B_2N = A_2B_1$; $A_1P = A_2B_1$; $A_1N = C_1C_2$. Kết hợp với $C_1C_2 = A_2B_1$, ta thu được $PB_2 = B_2N = A_1P = A_1N$, nghĩa là tứ giác $A_1PB_2N$ là hình thoi. Ta thấy $A_1B_2$ là đường trung trực của đoạn $NP$. Tương tự ta cũng chứng minh được $B_1C_2$ là đường trung trực của đoạn $MP$, $C_1A_2$ là đường trung trực của đoạn $MN$. Do vậy $A_1B_2, B_1C_2$ và $C_1A_2$ đồng quy tại tâm đường tròn ngoại tiếp tam giác $MNP$. $\square$

*Nhận xét.* Bài T9/379 là bài toán khái quát hóa của bài toán 1 trong IMO 2005 tại Mexico. Các bạn có lời giải gọn hơn cả đến từ Hà Nội, Phú Thọ, Bắc Ninh, Nam Định, Thái Bình, Thanh Hóa, Hà Tĩnh, Đà Nẵng, Quảng Nam, Phú Yên. *(HỒ QUANG VINH)*

## Bài T10/379

*Cho $a, b, c$ là các số thực dương thỏa mãn $\sqrt[3]{a^3 + b^3} + \sqrt[3]{b^3 + c^3} + \sqrt[3]{c^3 + a^3} + abc = 3$. Chứng minh rằng giá trị nhỏ nhất của biểu thức*

$$P = \frac{a^3}{b^2 + c^2} + \frac{b^3}{c^2 + a^2} + \frac{c^3}{a^2 + b^2}$$

*bằng $\dfrac{m}{2\sqrt[3]{2}}$, trong đó $m$ là nghiệm của phương trình $t^3 + 54t - 162 = 0$.*

**Lời giải.** Đặt $k = \sqrt[3]{a^3 + b^3} + \sqrt[3]{b^3 + c^3} + \sqrt[3]{c^3 + a^3}$. Áp dụng BĐT Cauchy cho hai số dương, ba số dương ta có

$$k \ge \sqrt[3]{2\sqrt{a^3b^3}} + \sqrt[3]{2\sqrt{b^3c^3}} + \sqrt[3]{2\sqrt{c^3a^3}} = \sqrt[3]{2}(\sqrt{ab} + \sqrt{bc} + \sqrt{ca}) \ge 3\sqrt[3]{2}\sqrt[3]{abc}.$$

Do đó $k^3 \ge 54abc = 54(3 - k)$. Suy ra

$$k^3 + 54k - 162 \ge 0 \qquad (1)$$

Do vai trò của $a, b, c$ là như nhau trong bài toán, không giảm tính tổng quát giả sử $a \ge b \ge c$. Khi đó ta có $a^3 \ge b^3 \ge c^3$ và $\dfrac{1}{b^2 + c^2} \ge \dfrac{1}{c^2 + a^2} \ge \dfrac{1}{a^2 + b^2}$. Bởi vậy theo BĐT hoán vị ta nhận được

$$2P = \frac{2a^3}{b^2 + c^2} + \frac{2b^3}{c^2 + a^2} + \frac{2c^3}{a^2 + b^2} \ge \frac{b^3 + c^3}{b^2 + c^2} + \frac{c^3 + a^3}{c^2 + a^2} + \frac{a^3 + b^3}{a^2 + b^2} \qquad (2)$$

Với các số thực dương bất kì $u, v$, từ BĐT Bunyakovski ta có

$$(u^2 + v^2)^2 \le (u^3 + v^3)(u + v) \le (u^3 + v^3)\sqrt{2(u^2 + v^2)} \Rightarrow (u^2 + v^2)^3 \le 2(u^3 + v^3)^2$$

$$\Rightarrow u^2 + v^2 \le \sqrt[3]{2}\sqrt[3]{(u^3 + v^3)^2} \Rightarrow \frac{u^3 + v^3}{u^2 + v^2} \ge \frac{\sqrt[3]{u^3 + v^3}}{\sqrt[3]{2}}.$$

Do đó, kết hợp với $(2)$, ta nhận được

$$2P \ge \frac{k}{\sqrt[3]{2}} \Leftrightarrow P \ge \frac{k}{2\sqrt[3]{2}} \qquad (3)$$

Ta thấy hàm $t^3 + 54t - 162$, $t \in \mathbb{R}_+$ là hàm số đồng biến suy ra phương trình $t^3 + 54t - 162 = 0$ có duy nhất một nghiệm dương $m$ và do $k$ thỏa mãn $(1)$ nên $k \ge m$. Kết hợp với $(3)$ suy ra $P \ge \dfrac{m}{2\sqrt[3]{2}}$.

Đẳng thức xảy ra khi và chỉ khi $\begin{cases} a = b = c \\ a^3 + 3\sqrt[3]{2}\,a - 3 = 0 \end{cases} \Leftrightarrow a = b = c = \alpha$, trong đó $\alpha$ là nghiệm dương của PT $X^3 + 3\sqrt[3]{2}\,X - 3 = 0$. Bất đẳng thức đã được chứng minh. $\square$

*Nhận xét.* Do sơ suất, đề bài đã in nhầm $\dfrac{m}{2\sqrt[3]{2}}$ thành $\sqrt[3]{32}m$, thành thật xin lỗi bạn đọc. Các bạn có lời giải tốt đến từ Hà Nội, Vĩnh Phúc, Nam Định, Nghệ An, Hà Tĩnh, Phú Yên. *(NGUYỄN MINH ĐỨC)*

## Bài T11/379

*Cho hàm số $f: \mathbb{N} \to \mathbb{R}$ được xác định bởi $f(0) = 0, f(1) = 1$ và $f(n + 2) - 2011f(n + 1) + f(n) = 0$. Lấy ngẫu nhiên $n$ từ tập các số tự nhiên $\{0, 1, 2, \dots, 2008\}$. Tính xác suất sao cho $f(n)$ là một số nguyên tố.*

**Lời giải.** *(Theo bạn Nguyễn Đổng Tiến, 10T, THPT chuyên Lê Quý Đôn, Bình Định).*

Bằng quy nạp ta chứng minh được $f(n) \in \mathbb{N}^*$ và $f(n + 1) \ge 2010f(n)$, $\forall n \in \mathbb{N}^*$. Tiếp theo ta có

$$2011 = \frac{f(n + 2) + f(n)}{f(n + 1)} = \frac{f(n + 1) + f(n - 1)}{f(n)} = \dots = \frac{f(2) + f(0)}{f(1)}.$$

Suy ra $f(n + 2)f(n) - f^2(n + 1) = f(n + 1)f(n - 1) - f^2(n) = \dots = f(0)f(2) - f^2(1) = -1$. Vậy

$$f(n + 2)f(n) = (f(n + 1) - 1)(f(n + 1) + 1) \qquad (1)$$

- Với $n = 2$ thì $f(2) = 2011$ là số nguyên tố.
- Ta chứng minh với mọi $n \ge 3$ thì $f(n)$ là hợp số. Thật vậy, giả sử $f(n)$ là số nguyên tố ($n \ge 3$). Vì $f(n - 1) + 1 < f(n - 1)\cdot 2010 \le f(n)$ nên $f(n - 1) + 1$ không chia hết cho $f(n)$. Từ $(1)$ ta có $f(n)f(n - 2) = (f(n - 1) - 1)(f(n - 1) + 1)$, do đó $f(n - 1) - 1$ chia hết cho $f(n)$. Với $n \ge 3$ thì $f(n - 1) - 1 > 0$ nên $f(n - 1) - 1 \ge f(n) > f(n - 1) + 1$. Mâu thuẫn.

Vậy với mọi $n \in \{0, 1, 2, \dots, 2008\}$ thì $f(n)$ là số nguyên tố khi và chỉ khi $n = 2$. Do đó xác suất để $f(n)$ là số nguyên tố là $\dfrac{1}{2009}$. $\square$

*Nhận xét.* Tất cả các bạn tham gia đều có lời giải đúng. Các bạn có lời giải tốt đến từ Hà Nam, Hà Nội, Nghệ An, Bình Thuận, Đà Nẵng, Vĩnh Long. *(ĐẶNG HÙNG THẮNG)*

## Bài T12/379

*Tìm tất cả các hàm số $f(x)$ xác định và liên tục trên $[0; 1]$, có đạo hàm trong $(0; 1)$ và thỏa mãn hai điều kiện sau:*
*a) $20f'(x) + 11f(x) + 2009 \le 0, \forall x \in (0; 1)$;*
*b) $f(0) = f(1) = -\dfrac{2009}{11}$.*

**Lời giải.** *(Theo đa số các bạn).* Giả sử tồn tại hàm số $f(x)$ thỏa mãn các điều kiện bài ra. Xét hàm số

$$g(x) = e^{\frac{11}{20}x}\left(f(x) + \frac{2009}{11}\right) \quad \text{trên } [0; 1].$$

Vì $f(x)$ liên tục trên $[0; 1]$ và có đạo hàm trong $(0; 1)$, suy ra $g(x)$ là hàm số liên tục trên $[0; 1]$, có đạo hàm trong $(0; 1)$. Ta có

$$g'(x) = \frac{11}{20}e^{\frac{11}{20}x}\left(f(x) + \frac{2009}{11}\right) + e^{\frac{11}{20}x}f'(x) = \frac{1}{20}e^{\frac{11}{20}x}\left(20f'(x) + 11f(x) + 2009\right).$$

Từ điều kiện a) suy ra $g'(x) \le 0, \forall x \in (0; 1)$. Vậy $g(x)$ là hàm đơn điệu giảm trong khoảng $(0; 1)$. Mặt khác, ta có $f(0) = f(1) = -\dfrac{2009}{11}$, nên $g(0) = g(1) = 0$.

Suy ra $g(x) \equiv 0$ trên $[0; 1]$ và $f(x) \equiv -\dfrac{2009}{11}$. Thử lại, ta thấy hàm này thỏa mãn các điều kiện bài ra. $\square$

*Nhận xét.* Do sơ suất nên đề bài đã in nhầm $20f'(x)$ thành $20f(x)$. Thành thật xin lỗi bạn đọc. Các bạn có lời giải tốt đến từ Hà Nam, Hải Dương, Hà Nội, Đà Nẵng. *(NGUYỄN VĂN MẬU)*

## Bài L1/379

*Một thấu kính hội tụ $\mathbf{H}$, tiêu cự $f_1 = 10\,\text{cm}$ đặt trước và đồng trục với một thấu kính phân kì $\mathbf{P}$, tiêu cự $f_2 = -5\,\text{cm}$. Hai thấu kính đặt cách nhau một khoảng $O_1O_2 = a = 15\,\text{cm}$ (hình vẽ). Một vật sáng $AB$ đặt trước $\mathbf{H}$, qua hệ $\mathbf{H} + \mathbf{P}$ cho ảnh ảo $A_2B_2$ lớn gấp đôi vật. Hãy xác định vị trí của vật $AB$ (tức là tính $O_1A = d_1$).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/383/figures/11-l1-379.svg' | relative_url }}" alt="Sơ đồ hệ hai thấu kính Bài L1/379">
  <figcaption>Hình vẽ Bài L1/379</figcaption>
</figure>

**Lời giải.** Sơ đồ tạo ảnh qua hệ hai thấu kính $\mathbf{H}$ và $\mathbf{P}$:

$$AB \xrightarrow{\mathbf{H}} A_1B_1 \xrightarrow{\mathbf{P}} A_2B_2.$$

Gọi $k_1, k_2, k$ là độ phóng đại tương ứng của các thấu kính $\mathbf{H}, \mathbf{P}$ và của hệ thấu kính $(\mathbf{H} + \mathbf{P})$. Dễ dàng chứng minh được: $k = -\dfrac{d'}{d} = \dfrac{f - d'}{f} = \dfrac{f}{f - d}$. Suy ra

$$k = k_1\cdot k_2 = \frac{f_1 - d_1'}{f_1}\cdot\frac{f_2}{f_2 - d_2} = \frac{f_1 - d_1'}{f_1}\cdot\frac{f_2}{f_2 - (a - d_1')} \qquad (\text{vì } a = d_1' + d_2).$$

Thay số ta có

$$\pm 2 = \frac{10 - d_1'}{10}\cdot\frac{-5}{-5 - 15 + d_1'} = \frac{0{,}5(d_1' - 10)}{d_1' - 20} \qquad (1)$$

Xét hai trường hợp:
1) $k = 2 > 0$, ảnh $A_2B_2$ cùng chiều với vật $AB$. Trong trường hợp này phương trình $(1)$ trở thành

   $$2 = \frac{0{,}5(d_1' - 10)}{d_1' - 20} \qquad (2)$$

   Giải phương trình $(2)$ ta được $d_1' = \dfrac{70}{3}\,\text{cm}$ và $d_2 = a - d_1' = 15 - \dfrac{70}{3} = -\dfrac{25}{3}\,\text{cm} < f_2$; nghĩa là $\dfrac{25}{3} > |f_2| \Rightarrow O_2A_1 > O_2F_2$. Như vậy, qua thấu kính $\mathbf{P}$ vật ảo $A_1B_1$ cho ảnh ảo $A_2B_2$. Trường hợp $k = 2$ thỏa mãn các điều kiện của bài ra. Vị trí của vật $AB$ là

   $$d_1 = \frac{d_1'f_1}{d_1' - f_1} = \frac{\dfrac{70}{3}\cdot 10}{\dfrac{70}{3} - 10} = 17{,}5\,\text{cm}.$$

2) $k = -2$, ảnh $A_2B_2$ ngược chiều với vật $AB$. Trong trường hợp này phương trình $(1)$ trở thành

   $$-2 = \frac{0{,}5(d_1' - 10)}{d_1' - 20} \qquad (3)$$

   Giải phương trình $(3)$ ta được $d_1' = 18\,\text{cm}$ và $d_2 = a - d_1' = 15 - 18 = -3\,\text{cm}$. Như vậy $d_2 > f_2$ vì ($-3\,\text{cm} > -5\,\text{cm}$), do đó $O_2A_1 < O_2F_2$, qua thấu kính $\mathbf{P}$ vật ảo $A_1B_1$ cho ảnh thật $A_2B_2$ (loại). $\square$

*Nhận xét.* Các bạn có lời giải tốt đến từ Bắc Kạn, Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hà Nội, Hà Nam, Hải Dương, Thái Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Trị, Long An, Quảng Ngãi. *(NGUYỄN VĂN THUẬN)*

## Bài L2/379

*Cho mạch điện xoay chiều gồm điện trở $R$, cuộn dây có độ tự cảm $L$, tụ điện có điện dung $C$ mắc nối tiếp (hình vẽ). Điện áp tức thời giữa hai đầu đoạn mạch $AB$ là $u = 175\sqrt{2}\cos 100\pi t\,(\text{V})$, các điện áp hiệu dụng $U_{AM} = 25\,\text{V}$; $U_{MN} = 25\,\text{V}$; $U_{NB} = 175\,\text{V}$.*
*a) Xác định hệ số công suất của đoạn mạch $AB$.*
*b) Cho $R = 25\,\Omega$, tính công suất tiêu thụ trung bình của đoạn mạch $AB$ trong khoảng thời gian từ $t_1 = \dfrac{T}{8}$ đến $t_2 = \dfrac{T}{4}$ (với $T$ là chu kì của dòng điện trong mạch).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/383/figures/11-l2-379.svg' | relative_url }}" alt="Mạch điện RLC Bài L2/379">
  <figcaption>Hình vẽ Bài L2/379</figcaption>
</figure>

**Lời giải.**

a) Giả sử cuộn dây không có điện trở thuần. Khi đó ta có $U^2 = U_R^2 + (U_L - U_C)^2 \Leftrightarrow 175^2 = 25^2 + (25 - 175)^2$ vô lí. Vậy cuộn dây phải có điện trở thuần $r$. Theo bài ra ta có

$$U^2 = (U_R + U_r)^2 + (U_L - U_C)^2 \qquad (1)$$

$$U_{MN}^2 = U_d^2 = U_r^2 + U_L^2 \qquad (2)$$

Thay số vào hai biểu thức trên rồi giải hệ phương trình ta tìm được $U_L = 7\,\text{V}$; $U_r = 24\,\text{V}$. Hệ số công suất của đoạn mạch $AB$ là

$$\cos\varphi = \frac{U_R + U_r}{U} = \frac{7}{25}.$$

b) Do $U_L < U_C$ nên dòng điện sớm pha hơn điện áp giữa hai đầu đoạn mạch. Do $R = 25\,\Omega$ nên $I_0 = \sqrt{2}\,\text{A}$, $r = 24\,\Omega$. Biểu thức cường độ dòng điện trong mạch là: $i = \sqrt{2}\cos(100\pi t + \varphi)$.

Công suất tiêu thụ trung bình của đoạn mạch $AB$ trong khoảng thời gian từ $t_1 = \dfrac{T}{8}$ đến $t_2 = \dfrac{T}{4}$ là:

$$\bar{P} = \frac{1}{t_2 - t_1}\int_{t_1}^{t_2} i^2(R + r)\,\mathrm{d}t.$$

Thay biểu thức của $i$ vào rồi lấy tích phân ta được kết quả $\bar{P} \approx 58{,}5\,\text{W}$. $\square$

*Nhận xét.* Các bạn có lời giải đúng: Phạm Đình Tuân (Hải Dương), Nguyễn Tấn Đăng (Quảng Ngãi). *(NGUYỄN XUÂN QUANG)*
