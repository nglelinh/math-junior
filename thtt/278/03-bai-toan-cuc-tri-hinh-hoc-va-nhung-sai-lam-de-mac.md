---
layout: thtt_article
title: "Bài toán cực trị hình học và những sai lầm dễ mắc"
slug: "03-bai-toan-cuc-tri-hinh-hoc-va-nhung-sai-lam-de-mac"
section: "Dành cho Trung học cơ sở"
author: "Vũ Hữu Bình (GV Trường THCS Trưng Vương, Hà Nội)"
issue: 278
month: "08"
year: 2000
magazine_pages: "3–4"
pages: "3–4"
lang: vi
permalink: /thtt/278/03-bai-toan-cuc-tri-hinh-hoc-va-nhung-sai-lam-de-mac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/278/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Trong các bài toán Hình học, ta gặp các bài toán có nội dung như sau: Trong tất cả các hình có chung một tính chất, tìm những hình mà một đại lượng nào đó (như độ dài đoạn thẳng, số đo góc, số đo diện tích...) có giá trị lớn nhất hoặc giá trị nhỏ nhất. Đó là các bài toán cực trị hình học. Bài toán cực trị hình học hấp dẫn học sinh bởi vấn đề nó đặt ra mang tính thực tiễn: đi tìm cái lớn nhất, nhỏ nhất, nhiều nhất, ít nhất..., chính là những cái tối ưu thường gặp trong đời sống và kĩ thuật.

Bài viết này đề cập đến những sai lầm phổ biến thông qua một bài toán cực trị hình học. Trước hết ta nhắc lại đường lối tổng quát giải bài toán cực trị hình học: Để tìm vị trí của hình $H$ trên miền $D$ sao cho biểu thức $f$ có giá trị lớn nhất (hoặc giá trị nhỏ nhất), ta phải thực hiện hai bước:

- *Bước 1:* Chứng tỏ rằng với mọi vị trí của hình $H$ trên miền $D$ thì $f \le m$ (hoặc $f \ge m$) với $m$ là hằng số.
- *Bước 2:* Xác định vị trí của hình $H$ trên miền $D$ sao cho $f = m$.

**Bài toán:** *Cho nửa đường tròn tâm $O$ đường kính $AB = 2R$. Điểm $M$ di chuyển trên nửa đường tròn. Tiếp tuyến tại $M$ cắt các tiếp tuyến tại $A$ và tại $B$ theo thứ tự ở $C$ và $D$.*

a) *Chứng minh rằng $\triangle COD$ và $\triangle AMB$ đồng dạng.*

b) *Khi điểm $M$ di chuyển trên nửa đường tròn tâm $O$ thì $\triangle COD$ có diện tích nhỏ nhất không?*

c) *Tìm vị trí của điểm $M$ trên nửa đường tròn tâm $O$ sao cho $\triangle COD$ có chu vi nhỏ nhất.*

d) *Gọi $E$ là giao điểm của $OC$ và $AM$, gọi $F$ là giao điểm của $OD$ và $BM$. Chứng minh rằng tứ giác $CEFD$ nội tiếp được trong một đường tròn tâm $K$ và tìm giá trị nhỏ nhất của bán kính $KC$ của đường tròn đó.*

## Lời giải của một học sinh

a) $OMDB$ là tứ giác nội tiếp $\Rightarrow \angle ODM = \angle OBM$. Tương tự $\angle OCM = \angle OAM$. Do đó $\triangle COD$ và $\triangle AMB$ đồng dạng (g.g.) (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/278/figures/cuc-tri-hinh-1.svg' | relative_url }}" alt="Hình 1: Bài toán cực trị hình học với nửa đường tròn đường kính AB">
  <figcaption>Hình 1</figcaption>
</figure>

b) Kẻ $MH \perp AB$, ta có $OM \ge MH$ nên $\dfrac{S_{COD}}{S_{AMB}} = \left(\dfrac{OM}{MH}\right)^2 \ge 1$.

Như vậy $S_{COD} \ge S_{AMB}$, do đó $S_{COD}$ nhỏ nhất khi diện tích $AMB$ nhỏ nhất. Dễ thấy $\triangle AMB$ không có diện tích nhỏ nhất (vì đáy $AB$ cố định, còn đường cao $MH$ có thể nhỏ tùy ý), do đó $\triangle COD$ cũng không có diện tích nhỏ nhất.

c) Ta có $\dfrac{\text{chu vi } COD}{\text{chu vi } AMB} = \dfrac{OM}{MH} \ge 1$. Như vậy $\text{chu vi } COD \ge \text{chu vi } AMB$, do đó: $\text{chu vi } COD$ nhỏ nhất $\Leftrightarrow \text{chu vi } COD = \text{chu vi } AMB \Leftrightarrow OM = MH \Leftrightarrow H \equiv O \Leftrightarrow M$ là điểm chính giữa của nửa đường tròn.

d) Ta có $\angle ODM = \angle OBM = \angle EFM = \angle OEF$ nên $CEFD$ là tứ giác nội tiếp trong một đường tròn tâm $K$. Do $CD$ là dây của đường tròn $(K)$ nên $KC \ge \dfrac{CD}{2} \ge \dfrac{AB}{2} = R$. Do đó $\min KC = R \Leftrightarrow CD = AB \Leftrightarrow M$ là điểm chính giữa của nửa đường tròn.

## Nhận xét lời giải trên

**Câu a.** Lời giải ở câu a là đúng.

**Câu b.** Lời giải ở câu b là sai. Tuy $\triangle AMB$ không có diện tích nhỏ nhất, nhưng từ đó không suy ra được $\triangle COD$ không có diện tích nhỏ nhất. Sai lầm của lời giải do không thỏa mãn $m$ là hằng số khi thực hiện bước 1 của đường lối giải tổng quát nêu trên.

*Lời giải đúng cho câu b:*

$$S_{COD} = \frac{1}{2}CD \cdot OM \ge \frac{1}{2}AB \cdot OM = \frac{1}{2} \cdot 2R \cdot R = R^2.$$

$\min S_{COD} = R^2 \Leftrightarrow CD = AB \Leftrightarrow M$ là điểm chính giữa $P$ của nửa đường tròn.

Ta chú ý thêm rằng khi $M$ trùng với $P$ thì $\triangle COD$ có diện tích nhỏ nhất, khi đó $\triangle AMB$ lại có diện tích *lớn nhất*.

**Câu c.** Lời giải ở câu c là sai mặc dù tìm đúng vị trí của điểm $M$. Nguyên nhân sai lầm giống như trên: Ta có $\text{chu vi } COD \ge \text{chu vi } AMB$ nhưng $\text{chu vi } AMB$ không là hằng số nên không thể suy ra rằng $\text{chu vi } COD$ nhỏ nhất khi $\text{chu vi } COD = \text{chu vi } AMB$.

Sai lầm kiểu này cũng hay xảy ra khi xét cực trị đại số: Ta có $x^2 + 1 \ge 2x$ (xảy ra dấu "=" khi và chỉ khi $x = 1$) nhưng không thể suy ra rằng $x^2 + 1$ có giá trị nhỏ nhất khi $x^2 + 1 = 2x$. Thật vậy khi $x^2 + 1 = 2x$ thì giá trị của $x^2 + 1$ bằng $2$, không phải là giá trị nhỏ nhất (giá trị nhỏ nhất của $x^2 + 1$ là $1$ với $x = 0$).

*Lời giải đúng cho câu c:*

$\text{Chu vi } COD = OC + OD + CD$. Gọi $I$ là trung điểm của $CD$, ta có:

$$CD = 2OI \ge 2OM = 2R \qquad (1)$$
$$OC + OD \ge 2\sqrt{OC \cdot OD} = 2\sqrt{CD \cdot OM} \ge 2\sqrt{2R \cdot R} = 2R\sqrt{2} \qquad (2)$$

Từ (1) và (2) có: $\text{Chu vi } COD \ge 2R + 2R\sqrt{2} = 2R(1 + \sqrt{2})$ (hằng số).

$\text{Chu vi } COD$ bằng $2R(1 + \sqrt{2}) \Leftrightarrow$ Đẳng thức xảy ra ở cả (1) và (2) $\Leftrightarrow M \equiv I \equiv P$. Như vậy khi $M$ trùng với $P$ thì $\triangle COD$ có chu vi nhỏ nhất.

**Câu d.** Lời giải ở câu d là sai. Sai lầm do khi thực hiện bước 2 của đường lối giải tổng quát từ $KC \ge \dfrac{CD}{2} \ge \dfrac{AB}{2} = R$ suy ra $\min KC = R$ với $CD = AB$ nhưng không xét xem có xảy ra $KC = \dfrac{CD}{2}$? Khi $KC = \dfrac{CD}{2}$, thì $K \equiv I$, nhưng điều này không xảy ra.

*Lời giải đúng cho câu d:*

Ta có $KC^2 = CI^2 + KI^2$ (định lí Pitago) và $CI \ge R$ (h. 1). Ta sẽ chứng tỏ rằng $KI = \dfrac{R}{2}$. Thật vậy nếu điểm $I$ không trùng với điểm $P$, gọi $N$ là giao điểm của $OM$ và $EF$, ta có $KN \parallel IO$ (vì $KN \perp EF$, $IO \perp AB$ mà $EF \parallel AB$). Ta lại có $KI \parallel ON$ (cùng vuông góc với $CD$). Do đó $KION$ là hình bình hành, suy ra $KI = ON = \dfrac{R}{2}$. Nếu $I$ trùng với điểm $P$, gọi $Q$ là chân đường vuông góc kẻ từ $K$ tới $CO$ (h. 2) thì $KQ \parallel PE$, do đó:

$$\frac{KP}{PO} = \frac{QE}{EO} \Rightarrow KI = KP = \frac{PO}{2} = \frac{R}{2}.$$

Trong cả 2 trường hợp đều có:

$$KC^2 \ge R^2 + \left(\frac{R}{2}\right)^2 = \frac{5R^2}{4}.$$

Từ đó: $\min KC = \dfrac{R\sqrt{5}}{2} \Leftrightarrow CI = R \Leftrightarrow M$ là điểm chính giữa $P$ của nửa đường tròn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/278/figures/cuc-tri-hinh-2.svg' | relative_url }}" alt="Hình 2: Trường hợp M trùng với điểm chính giữa P của nửa đường tròn">
  <figcaption>Hình 2</figcaption>
</figure>

**Kết luận:** Những sai lầm khi giải toán cực trị hình học cho thấy: sự linh hoạt trong giải toán tuy cần thiết nhưng không thể tùy tiện, vẫn phải đảm bảo những nguyên tắc nhất định. Toán học đòi hỏi một tư duy rành mạch; chỉ mập mờ đôi chút là đã có thể dẫn đến sai lầm.
