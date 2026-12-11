---
layout: thtt_article
title: "Ứng dụng của một hệ thức tỷ số thể tích"
slug: "01-ung-dung-cua-mot-he-thuc-ty-so-the-tich"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Đỗ Thanh Sơn"
issue: 140
month: "11–12"
year: 1984
magazine_pages: "1–4"
lang: vi
permalink: /thtt/140/01-ung-dung-cua-mot-he-thuc-ty-so-the-tich/
---

Trong bài này chúng ta sẽ đề cập đến ứng dụng của một hệ thức hình học không gian. Hệ thức đó được phát biểu như sau:

**Hệ thức:** *Nếu một mặt phẳng cắt ba cạnh $SA$, $SB$, $SC$ của một hình chóp tam giác $SABC$ lần lượt tại các điểm $A'$, $B'$, $C'$ thì*

$$\frac{V(SA'B'C')}{V(SABC)} = \frac{SA'}{SA} \times \frac{SB'}{SB} \times \frac{SC'}{SC} \tag{1}$$

với $V(SABC)$ là thể tích hình chóp $SABC$.

Việc chứng minh hệ thức $(1)$ khá dễ dàng và xin nhường cho bạn đọc. Dưới đây thông qua một số bài toán, tôi muốn chỉ ra rằng sử dụng hệ thức $(1)$, một số bài toán hình học có thể giải được khá gọn và hay.

## Bài toán 1

*Hình chóp $SABC$ có đáy là tam giác vuông cân $ABC$ ($AC = BC$), cạnh bên $SA \perp (ABC)$ và $SA = AB$. Mặt phẳng qua $A$ vuông góc với $SB$ cắt $SB$ tại $B'$, $SC$ tại $C'$. Tính tỷ số thể tích của hai đa diện tạo thành do thiết diện cắt hình chóp $SABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/140/figures/fig-01-bai-toan-1.svg' | relative_url }}" alt="Hình 1 — Thiết diện AB'C' cắt hình chóp SABC">
  <figcaption>Hình 1</figcaption>
</figure>

**Giải:** Đặt $AC = a$, khi đó $AB = a\sqrt{2} = SA$ và $SC = a\sqrt{3}$. Đặt $V$ là thể tích hình chóp $SABC$, $V_1$ là thể tích hình chóp $SAB'C'$, $V_2 = V - V_1 \Rightarrow \frac{V_2}{V_1} = \frac{V}{V_1} - 1$, ta tìm $\frac{V}{V_1}$. Theo $(1)$ ta có:

$$\frac{V_1}{V} = \frac{SA}{SA} \times \frac{SB'}{SB} \times \frac{SC'}{SC}. \tag{*}$$

Ta tính các tỷ số $\frac{SB'}{SB}$, $\frac{SC'}{SC}$.

Theo giả thiết $SB \perp (AB'C')$ nên $AB' \perp SB$; do $\triangle SAB$ cân nên $\frac{SB'}{SB} = \frac{1}{2}$. Mặt khác $BC \perp (SAC)$ nên $BC \perp AC'$, lại có $SB \perp AC'$. Vậy $AC' \perp (SBC) \Rightarrow AC' \perp SC$.

Xét tam giác vuông $SAC$:

$$SA^2 = SC' \cdot SC \Rightarrow \frac{SA^2}{SC^2} = \frac{SC'}{SC} \Rightarrow \frac{SC'}{SC} = \frac{2a^2}{3a^2} = \frac{2}{3}.$$

Thay các tỷ số đã tính được vào $(*)$ ta có:

$$\frac{V_1}{V} = \frac{1}{2} \times \frac{2}{3} = \frac{1}{3} \Rightarrow \frac{V}{V_1} = 3 \Rightarrow \frac{V_2}{V_1} = 2 \quad \text{(đpcm)}.$$

**Chú ý:** Hệ thức $(1)$ chỉ đúng cho hình chóp tam giác. Đối với hình chóp tứ giác, hình chóp ngũ giác, v.v..., ta phải chia ra thành các hình chóp tam giác rồi mới được áp dụng hệ thức $(1)$.

## Bài toán 2

*Hình chóp $SABCD$ có đáy là hình bình hành $ABCD$. Cắt hình chóp bằng một mặt phẳng. Mặt phẳng này cắt $SA$, $SB$, $SC$, $SD$ tại các điểm tương ứng $A'$, $B'$, $C'$, $D'$. Chứng minh rằng:*

$$\frac{SA}{SA'} + \frac{SC}{SC'} = \frac{SB}{SB'} + \frac{SD}{SD'}. \tag{**}$$

*Nếu hình chóp $SABCD$ là đều, thì $(**)$ trở thành:*

$$\frac{1}{SA'} + \frac{1}{SC'} = \frac{1}{SB'} + \frac{1}{SD'}. \tag{***}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/140/figures/fig-02-bai-toan-2.svg' | relative_url }}" alt="Hình 2 — Mặt phẳng cắt hình chóp tứ giác SABCD tại A', B', C', D'">
  <figcaption>Hình 2</figcaption>
</figure>

**Giải:** Xét hình chóp $SABC$ và $SADC$ ta có:

$$\frac{V_{SA'B'C'}}{V_{SABC}} = \frac{SA'}{SA} \cdot \frac{SB'}{SB} \cdot \frac{SC'}{SC} \tag{I}$$

$$\frac{V_{SA'D'C'}}{V_{SADC}} = \frac{SA'}{SA} \cdot \frac{SD'}{SD} \cdot \frac{SC'}{SC} \tag{II}$$

vì $V_{SABC} = V_{SADC} = \frac{V}{2}$ ($V$ là thể tích hình chóp $SABCD$). Cộng $(\text{I})$ và $(\text{II})$ ta có:

$$\frac{V_{SA'B'C'D'}}{V/2} = \frac{SA'}{SA} \cdot \frac{SB'}{SB} \cdot \frac{SC'}{SC} + \frac{SA'}{SA} \cdot \frac{SD'}{SD} \cdot \frac{SC'}{SC}. \tag{III}$$

Xét hình chóp $SABD$ và $SBCD$ ta có:

$$\frac{V_{SA'B'D'}}{V_{SABD}} = \frac{SA'}{SA} \cdot \frac{SB'}{SB} \cdot \frac{SD'}{SD} \tag{IV}$$

$$\frac{V_{SB'C'D'}}{V_{SBCD}} = \frac{SB'}{SB} \cdot \frac{SC'}{SC} \cdot \frac{SD'}{SD}. \tag{V}$$

Cộng $(\text{IV})$ và $(\text{V})$ ta được:

$$\frac{V_{SA'B'C'D'}}{V/2} = \frac{SA'}{SA} \cdot \frac{SB'}{SB} \cdot \frac{SD'}{SD} + \frac{SB'}{SB} \cdot \frac{SC'}{SC} \cdot \frac{SD'}{SD}. \tag{VI}$$

So sánh $(\text{III})$ và $(\text{VI})$ ta được:

$$\frac{SA'}{SA} \cdot \frac{SB'}{SB} \cdot \frac{SC'}{SC} + \frac{SA'}{SA} \cdot \frac{SD'}{SD} \cdot \frac{SC'}{SC} = \frac{SA'}{SA} \cdot \frac{SB'}{SB} \cdot \frac{SD'}{SD} + \frac{SB'}{SB} \cdot \frac{SC'}{SC} \cdot \frac{SD'}{SD}$$

hay:

$$\frac{SA'}{SA} \cdot \frac{SB'}{SB} \cdot \frac{SC'}{SC} \cdot \frac{SD'}{SD} \left(\frac{SD}{SD'} + \frac{SB}{SB'}\right) = \frac{SA'}{SA} \cdot \frac{SB'}{SB} \cdot \frac{SC'}{SC} \cdot \frac{SD'}{SD} \left(\frac{SC}{SC'} + \frac{SA}{SA'}\right)$$

$$\Rightarrow \frac{SD}{SD'} + \frac{SB}{SB'} = \frac{SC}{SC'} + \frac{SA}{SA'}.$$

Nếu hình chóp là đều, thì ta có $SA = SB = SC = SD$ và vì vậy:

$$\frac{1}{SD'} + \frac{1}{SB'} = \frac{1}{SC'} + \frac{1}{SA'} \quad \text{(đpcm)}.$$

## Bài toán 3

*Một mặt phẳng cắt tất cả 6 cạnh bên của một hình chóp lục giác đều tại các điểm $A$, $B$, $C$, $D$, $E$, $F$. Chứng minh rằng*

$$\frac{1}{SA} + \frac{1}{SD} = \frac{1}{SB} + \frac{1}{SE} = \frac{1}{SC} + \frac{1}{SF}$$

*(với $S$ là đỉnh hình chóp).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/140/figures/fig-03-bai-toan-3.svg' | relative_url }}" alt="Hình 3 — Thiết diện ABCDEF cắt hình chóp lục giác đều">
  <figcaption>Hình 3</figcaption>
</figure>

**Giải:** Ta hãy áp dụng kết quả của bài toán 2. Gọi hình chóp đều đã cho là $SA_1B_1C_1D_1E_1F_1$.

Xét hình chóp $SA_1B_1D_1E_1$ với đáy là hình bình hành $A_1B_1D_1E_1$, thiết diện là $ABDE$ ta có:

$$\frac{SA_1}{SA} + \frac{SD_1}{SD} = \frac{SB_1}{SB} + \frac{SE_1}{SE}.$$

Vì $SA_1 = SD_1 = SB_1 = SE_1$, nên hệ thức trên viết lại:

$$\frac{1}{SA} + \frac{1}{SD} = \frac{1}{SB} + \frac{1}{SE}.$$

Xét hình chóp $SA_1F_1D_1C_1$ ta có:

$$\frac{SA_1}{SA} + \frac{SD_1}{SD} = \frac{SF_1}{SF} + \frac{SC_1}{SC} \Rightarrow \frac{1}{SA} + \frac{1}{SD} = \frac{1}{SF} + \frac{1}{SC}.$$

Hệ thức $(1)$ có một hệ quả khá trực tiếp như sau:

## Bài toán 4 (Hệ quả của (1))

*Trên đáy $ABC$ của hình chóp $SABC$ ta lấy điểm $M$. Các đường thẳng kẻ qua $M$ song song với $SA$, $SB$, $SC$ cắt các mặt bên hình chóp lần lượt tại các điểm $A'$, $B'$, $C'$. Chứng minh rằng:*

$$\frac{V_{MA'B'C'}}{V_{SABC}} = \frac{MA'}{SA} \times \frac{MB'}{SB} \times \frac{MC'}{SC}. \tag{2}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/140/figures/fig-04-bai-toan-4.svg' | relative_url }}" alt="Hình 4 — Hình chóp SABC, điểm M trên đáy và các điểm đối xứng, tịnh tiến">
  <figcaption>Hình 4</figcaption>
</figure>

**Giải:** Gọi $A_1$, $B_1$, $C_1$ lần lượt là các điểm đối xứng với $A'$, $B'$, $C'$ qua $M$ (xem Hình 4). Khi đó:

$$V_{MA'B'C'} = V_{MA_1B_1C_1}.$$

Trên các cạnh $SA$, $SB$, $SC$ lấy các điểm $A_2$, $B_2$, $C_2$ sao cho $SA_2 = MA_1$; $SB_2 = MB_1$; $SC_2 = MC_1$.

Khi đó hình chóp $SA_2B_2C_2$ là ảnh của hình chóp $MA_1B_1C_1$ trong phép tịnh tiến theo véctơ $\overrightarrow{MS}$ nên:

$$V_{MA_1B_1C_1} = V_{SA_2B_2C_2}$$

hay

$$V_{MA'B'C'} = V_{SA_2B_2C_2}.$$

Mặt khác:

$$\frac{V_{SA_2B_2C_2}}{V_{SABC}} = \frac{SA_2}{SA} \cdot \frac{SB_2}{SB} \cdot \frac{SC_2}{SC} \Rightarrow \frac{V_{MA'B'C'}}{V_{SABC}} = \frac{MA'}{SA} \cdot \frac{MB'}{SB} \cdot \frac{MC'}{SC}.$$

Hệ thức $(2)$ giúp ta giải được bài toán cực trị sau đây:

## Bài toán 5

*Cho trước góc tam diện $Oxyz$ và điểm $M$ cố định trong góc đó. Hãy dựng một mặt phẳng qua $M$ cắt góc tam diện thành tứ diện có thể tích bé nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/140/figures/fig-05-bai-toan-5.svg' | relative_url }}" alt="Hình 5 — Góc tam diện Oxyz và mặt phẳng qua điểm M cố định">
  <figcaption>Hình 5</figcaption>
</figure>

**Giải:** Giả sử mặt phẳng qua $M$ cắt các cạnh $Ox$, $Oy$, $Oz$ của tam diện $Oxyz$ tại $A$, $B$, $C$. Kẻ qua $M$ các đường thẳng song song với các tia $Ox$, $Oy$, $Oz$ cắt các mặt $(yOz)$, $(zOx)$ và $(xOy)$ tại $A_1$, $B_1$, $C_1$.

Theo $(2)$ ta có:

$$\frac{V_{MA_1B_1C_1}}{V_{OABC}} = \frac{MA_1}{OA} \cdot \frac{MB_1}{OB} \cdot \frac{MC_1}{OC}. \tag{*}$$

Vì $V_{MA_1B_1C_1}$ không đổi, nên $V_{OABC}$ bé nhất khi $\frac{MA_1}{OA} \cdot \frac{MB_1}{OB} \cdot \frac{MC_1}{OC}$ đạt $\max$.

Gọi $A'$, $B'$, $C'$ là giao điểm của $AM$, $BM$, $CM$ với các cạnh đối diện của $\triangle ABC$ (xem Hình 5), ta có:

$$\frac{MA_1}{OA} = \frac{A'M}{A'A}; \qquad \frac{MB_1}{OB} = \frac{B'M}{B'B}; \qquad \frac{MC_1}{OC} = \frac{C'M}{C'C}.$$

Do $M$ nằm trong $\triangle ABC$, ta có:

$$\frac{MA'}{AA'} + \frac{MB'}{BB'} + \frac{MC'}{CC'} = 1$$

nên

$$\frac{MA_1}{OA} + \frac{MB_1}{OB} + \frac{MC_1}{OC} = 1.$$

Áp dụng bất đẳng thức Côsi cho 3 số dương ta có $\frac{MA_1}{OA} \cdot \frac{MB_1}{OB} \cdot \frac{MC_1}{OC}$ đạt $\max$ khi:

$$\frac{MA_1}{OA} = \frac{MB_1}{OB} = \frac{MC_1}{OC} \Leftrightarrow \frac{MA'}{AA'} = \frac{MB'}{BB'} = \frac{MC'}{CC'} \Leftrightarrow M \text{ là trọng tâm tam giác } ABC.$$

Nếu dựng mặt phẳng qua $M$ thừa nhận $M$ là trọng tâm tam giác tạo thành do mặt phẳng cắt $Ox$, $Oy$, $Oz$ thì $V_{OABC}$ bé nhất.

Việc dựng cụ thể xin nhường bạn đọc.

Bài toán sau đây lại là một ứng dụng khác của hệ thức $(2)$.

## Bài toán 6

*Cho góc tam diện $Oxyz$ và điểm $M$ bên trong nó. Một mặt phẳng qua $M$ cắt các cạnh của góc tại các điểm $A$, $B$, $C$. Chứng minh rằng:*

$$\frac{V^3_{OABC}}{V_{MOBC} \cdot V_{MOCA} \cdot V_{MOAB}}$$

*có giá trị không phụ thuộc cách chọn mặt phẳng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/140/figures/fig-06-bai-toan-6.svg' | relative_url }}" alt="Hình 6 — Góc tam diện Oxyz và các đoạn MA', MB', MC' song song với các cạnh">
  <figcaption>Hình 6</figcaption>
</figure>

**Giải:** Giả sử mặt phẳng qua $M$ cắt $Ox$, $Oy$, $Oz$ tại $A$, $B$, $C$ (xem Hình 6). Kẻ qua $M$ các đường thẳng song song với $Ox$, $Oy$, $Oz$ lần lượt cắt các mặt bên hình chóp $OABC$ tại $A'$, $B'$, $C'$.

Áp dụng $(2)$ của bài toán 4 ta có:

$$\frac{V_{OABC}}{V_{MA'B'C'}} = \frac{OA}{MA'} \times \frac{OB}{MB'} \times \frac{OC}{MC'}. \tag{*}$$

Mặt khác:

$$\frac{V_{OABC}}{V_{MOAB}} = \frac{OC}{MC'}; \qquad \frac{V_{OABC}}{V_{MOBC}} = \frac{OA}{MA'}; \qquad \frac{V_{OABC}}{V_{MOCA}} = \frac{OB}{MB'}.$$

Thay các hệ thức này vào $(*)$ ta có:

$$\frac{V_{OABC}}{V_{MA'B'C'}} = \frac{V^3_{OABC}}{V_{MOAB} \times V_{MOBC} \times V_{MOCA}} \quad \text{(đpcm)}.$$

## Một số bài toán dành cho bạn đọc

**Bài toán 7.** Hình chóp $SABCD$ có đáy là hình chữ nhật $ABCD$ cạnh $BC = AB\sqrt{2}$; $SA \perp (ABCD)$. Một mặt phẳng qua $A$ vuông góc với $SC$ cắt $SC$ tại $C'$, $SB$ tại $B'$ và $SD$ tại $D'$. Biết rằng mặt phẳng $(AB'C'D')$ hợp với $(ABCD)$ một góc nhọn $\alpha$. Tính tỷ số thể tích của hai khối đa diện tạo thành do mặt phẳng cắt hình chóp $SABCD$.

**Bài toán 8.** Cắt hình chóp ngũ giác đều bằng mặt phẳng cắt tất cả các cạnh bên hình chóp tại các điểm $A$, $B$, $C$, $D$, $E$. Gọi $S$ là đỉnh hình chóp. Hãy tìm hệ thức liên hệ cho các đoạn $SA$, $SB$, $SC$, $SD$ và $SE$.

**Bài toán 9.** $M$, $N$ lần lượt là trung điểm của hai cạnh $AB$ và $CD$ của tứ diện $ABCD$. Chứng minh rằng mặt phẳng bất kỳ đi qua $MN$ cắt tứ diện thành hai khối đa diện có thể tích bằng nhau.
