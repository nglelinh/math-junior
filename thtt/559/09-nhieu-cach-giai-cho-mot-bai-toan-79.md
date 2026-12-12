---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 79 & Bài toán 81)"
slug: "09-nhieu-cach-giai-cho-mot-bai-toan-79"
section: "Nhiều cách giải cho một bài toán"
author: "Lê Quốc Hán – Lê Mai – Trần Đức Phương"
issue: 559
month: 1
year: 2024
magazine_pages: "40–43"
pages: "40–43"
lang: vi
permalink: /thtt/559/09-nhieu-cach-giai-cho-mot-bai-toan-79/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải bài toán 79

**Bài toán 79.** *Cho hình chóp tứ giác đều $S.ABCD$ và một điểm $I$ cố định trên đường cao $SO$ của hình chóp. Mặt phẳng qua $I$ cắt các cạnh bên $SA, SB, SC, SD$ của hình chóp lần lượt tại các điểm $M, N, P, Q$. Chứng minh hệ thức*
$$\frac{1}{SM} + \frac{1}{SP} = \frac{1}{SN} + \frac{1}{SQ}.$$
- a) *Hãy tìm các cách giải của Bài toán.*
- b) *Tổng quát hóa.*
- c) *Nêu và giải bài toán tương tự.*

### Lời giải 1 (Dựa vào bổ đề sau)

**Bổ đề 1.** *Trên đường phân giác $OI$ của góc $\widehat{xOy} = 2\alpha$ lấy một điểm $I$. Đường thẳng qua $I$ cắt $Ox$ và $Oy$ tại $A$ và $B$. Thế thì $\dfrac{1}{OA} + \dfrac{1}{OB} = \dfrac{2\cos\alpha}{OI}$.*

*Chứng minh Bổ đề 1.*

- **Cách 1 (Hình 1).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-09-1.svg' | relative_url }}" alt="Hình 1: Chứng minh Bổ đề 1 theo cách 1">
  <figcaption>Hình 1</figcaption>
</figure>

Đường thẳng kẻ từ $I$, song song với $Ox$ cắt $Oy$ tại $M$. Vì tam giác $OIM$ cân tại $M$ và $\widehat{xOy} = 2\alpha$ nên $IM = OM = \dfrac{OI}{2\cos\alpha}$. Theo định lý Thales có:
$$\frac{IM}{OA} = \frac{OM}{OA} = \frac{BM}{OB} = \frac{OB - OM}{OB} = 1 - \frac{OM}{OB} \Rightarrow \frac{OM}{OA} + \frac{OM}{OB} = 1 \Rightarrow \frac{1}{OA} + \frac{1}{OB} = \frac{1}{OM}.$$
Từ đó: $\dfrac{1}{OA} + \dfrac{1}{OB} = \dfrac{2\cos\alpha}{OI}$.

- **Cách 2 (Hình 2).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-09-2.svg' | relative_url }}" alt="Hình 2: Chứng minh Bổ đề 1 theo cách 2">
  <figcaption>Hình 2</figcaption>
</figure>

Đường thẳng đi qua $I$, vuông góc với $OI$ cắt $Ox, Oy$ lần lượt tại $C$ và $D$. Gọi $E$ là điểm đối xứng của $B$ qua đường phân giác $OI$. Khi đó $IC$ và $IO$ là các phân giác trong và ngoài của tam giác $AIE$. Từ đó $(IA, IE, IC, IO)$ là chùm điều hòa. Theo hệ thức Descartes, ta có:
$$\frac{1}{OA} + \frac{1}{OE} = \frac{2}{OC} \Rightarrow \frac{1}{OA} + \frac{1}{OB} = \frac{2\cos\alpha}{OI}.$$

Ta sẽ sử dụng Bổ đề 1 để chứng minh Bài toán tổng quát hơn.

**Bài toán 79.1.** *Cho hình chóp $S.ABCD$, đáy $ABCD$ là hình bình hành. Một mặt phẳng tùy ý cắt $SA, SB, SC, SD$ lần lượt tại $M, N, P, Q$. Chứng minh hệ thức*
$$\frac{SA}{SM} + \frac{SC}{SP} = \frac{SB}{SN} + \frac{SD}{SQ}.$$

**Lời giải.** Gọi $O$ là giao điểm của $AC$ và $BD$. Khi đó $ABCD$ là hình bình hành nên $AO = OC,\ BO = OD$. Gọi $I$ là giao điểm của $SO$ với mặt phẳng $(MNPQ)$. Khi đó $M, I, P$ thẳng hàng vì cùng nằm trên giao tuyến của hai mặt phẳng $(SAC)$ và $(MNPQ)$. Tương tự có $N, I, Q$ thẳng hàng.

Vì $AO = OC$ nên $S_{\triangle SAO} = S_{\triangle SCO} = \dfrac{1}{2}S_{\triangle SAC}$. Ta lại có:
$$\frac{S_{\triangle SMI} }{S_{\triangle SAO} } + \frac{S_{\triangle SIP} }{S_{\triangle SOC} } = \frac{S_{\triangle SMP} }{\dfrac{1}{2}S_{\triangle SAC} } \quad \text{nên} \quad \frac{SM \cdot SI}{SA \cdot SO} + \frac{SI \cdot SP}{SO \cdot SC} = 2\frac{SM \cdot SP}{SA \cdot SC}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-09-3.svg' | relative_url }}" alt="Hình 3: Hình chóp S.ABCD và thiết diện MNPQ">
  <figcaption>Hình 3</figcaption>
</figure>

Do đó $\dfrac{SA}{SM} + \dfrac{SC}{SP} = 2\dfrac{SO}{SI}$. Tương tự có $\dfrac{SB}{SN} + \dfrac{SD}{SQ} = 2\dfrac{SO}{SI}$. Từ đó:
$$\frac{SA}{SM} + \frac{SC}{SP} = \frac{SB}{SN} + \frac{SD}{SQ}.$$
Áp dụng kết quả Bài toán 79.1 với chú ý $S.ABCD$ là hình chóp tứ giác đều nên $SA = SB = SC = SD$, ta nhận được lời giải bài toán 79.

### Lời giải 2 (Dựa vào bổ đề sau)

**Bổ đề 2.** *Cho góc $\widehat{xOy} = \alpha$. Trên $Ox$ và $Oy$ lấy lần lượt hai cặp điểm $A, A'$ và $B, B'$. Thế thì $\dfrac{S_{\triangle OAB} }{S_{\triangle OA'B'} } = \dfrac{OA}{OA'} \cdot \dfrac{OB}{OB'}$.*

*Chứng minh.* Từ $S_{\triangle OAB} = \dfrac{1}{2}OA \cdot OB \cdot \sin\alpha$, $S_{\triangle OA'B'} = \dfrac{1}{2}OA' \cdot OB' \cdot \sin\alpha$ nên $\dfrac{S_{\triangle OAB} }{S_{\triangle OA'B'} } = \dfrac{OA}{OA'} \cdot \dfrac{OB}{OB'}$.

Trở về bài toán 79 (Hình 3), vì $S.ABCD$ là hình chóp tứ giác đều nên $SA = SB = SC = SD\ (= a)$, ta lại có:
$$\frac{S_{\triangle SMI} }{S_{\triangle SAO} } + \frac{S_{\triangle SIP} }{S_{\triangle SOC} } = \frac{SM}{SA} \cdot \frac{SP}{SC} \Rightarrow \frac{SI \cdot SM}{SO \cdot SA} + \frac{SI \cdot SP}{SO \cdot SC} = \frac{SM \cdot SP}{SA \cdot SC} \Rightarrow \frac{SI(SM + SP)}{a \cdot SO} = \frac{SM \cdot SP}{SA \cdot SC} \quad (1).$$
Tương tự: $\dfrac{SI(SN + SQ)}{a \cdot SO} = \dfrac{SN \cdot SQ}{SB \cdot SD}$ $(2)$. Từ $(1)$ và $(2)$ suy ra:
$$\frac{SM + SP}{SM \cdot SP} = \frac{SN + SQ}{SN \cdot SQ} \Rightarrow \frac{1}{SM} + \frac{1}{SP} = \frac{1}{SN} + \frac{1}{SQ}.$$

**Bổ đề 3.** *Cho góc tam diện $S.xyz$. Trên $Sx, Sy, Sz$ lần lượt lấy các cặp điểm $A, A'$; $B, B'$ và $C, C'$. Thế thì $\dfrac{V_{S.ABC} }{V_{S.A'B'C'} } = \dfrac{SA}{SA'} \cdot \dfrac{SB}{SB'} \cdot \dfrac{SC}{SC'}$.*

*Chứng minh (Hình 4).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-09-4.svg' | relative_url }}" alt="Hình 4: Chứng minh Bổ đề 3 về tỉ số thể tích khối chóp tam giác">
  <figcaption>Hình 4</figcaption>
</figure>

Kẻ $AH \perp \text{mp}(Syz),\ A'H' \perp \text{mp}(Syz)$. Khi đó $S, H, H'$ thẳng hàng và $AH \parallel A'H' \Rightarrow \dfrac{AH}{A'H'} = \dfrac{SA}{SA'}$. Do đó:
$$\frac{V_{S.ABC} }{V_{S.A'B'C'} } = \frac{V_{A.SBC} }{V_{A'.S'B'C'} } = \frac{\dfrac{1}{3}S_{\triangle SBC} \cdot AH}{\dfrac{1}{3}S_{\triangle SB'C'} \cdot A'H'} = \frac{SA}{SA'} \cdot \frac{SB}{SB'} \cdot \frac{SC}{SC'}.$$

### Các bài toán mở rộng và tương tự

**Bài toán 79.2.** *Cho hình chóp $S.ABC$ và $G$ là trọng tâm tam giác $ABC$. Một mặt phẳng cắt $SA, SB, SC, SG$ lần lượt tại $A', B', C'$ và $G'$. Chứng minh hệ thức*
$$\frac{SA}{SA'} + \frac{SB}{SB'} + \frac{SC}{SC'} = 3\frac{SG}{SG'}.$$

**Lời giải (Hình 5).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-09-5.svg' | relative_url }}" alt="Hình 5: Hình chóp S.ABC với trọng tâm G và thiết diện A'B'C'">
  <figcaption>Hình 5</figcaption>
</figure>

Gọi $M$ là giao điểm của $AG$ và $BC$, $M'$ là giao điểm của $A'G'$ và $B'C'$. Khi đó $S, M', M \in \text{mp}(SAM) \cap \text{mp}(SBC)$ nên $S, M', M$ thẳng hàng. Ta có $S_{SBM} = S_{SCM} = \dfrac{1}{2}S_{SBC}$, $S_{SB'M'} + S_{SM'C'} = S_{SB'C'}$ nên:
$$2\frac{S_{SB'M'} }{S_{SBC} } = \frac{S_{SB'M'} }{S_{SBM} } = \frac{SB'}{SB} \cdot \frac{SM'}{SM}.$$
Tương tự: $2\dfrac{S_{SC'M'} }{S_{SBC} } = \dfrac{SC'}{SC} \cdot \dfrac{SM'}{SM}$. Từ đó:
$$2\frac{S_{SB'C'} }{S_{SBC} } = \frac{SM'}{SM}\left(\frac{SB'}{SB} + \frac{SC'}{SC}\right) \Rightarrow 2\frac{SB'}{SB} \cdot \frac{SC'}{SC} = \frac{SM'}{SM}\left(\frac{SB'}{SB} + \frac{SC'}{SC}\right) \Rightarrow 2\frac{SM}{SM'} = \frac{SB}{SB'} + \frac{SC}{SC'} \quad (*).$$
Lập luận tương tự với chú ý $S_{SAG} = \dfrac{2}{3}S_{SAM},\ S_{SGM} = \dfrac{1}{3}S_{SAM},\ S_{SA'G'} + S_{SG'M'} = S_{SA'M'}$ ta nhận được:
$$3\frac{SG}{SG'} = 2\frac{SM}{SM'} + \frac{SA}{SA'} \quad (**).$$
Thay $(*)$ vào $(**)$ và biến đổi, ta có hệ thức cần chứng minh.

**Bài toán 79.3.** *Cho tứ diện đều $ABCD$ cạnh bằng $a$, $AH$ là đường cao của tứ diện và $O$ là trung điểm của $AH$. Một mặt phẳng đi qua $O$ cắt $AB, AC, AD$ lần lượt tại $M, N, P$. Chứng minh hệ thức*
$$\frac{1}{AM} + \frac{1}{AN} + \frac{1}{AP} = \frac{6}{a}.$$

**Lời giải.** Áp dụng kết quả Bài toán 79.2, với chú ý $AB = AC = AD = a,\ \dfrac{AH}{AO} = 2$.

**Bài toán 79.4.** *Cho hình chóp $S.ABCD$, đáy $ABCD$ là hình vuông cạnh bằng $a$ và $SA$ là đường cao. Góc tạo bởi $SC$ và mặt phẳng $(SAB)$ bằng $\alpha$. Một mặt phẳng đi qua $A$, vuông góc với $SC$ cắt $SB, SC, SD$ lần lượt tại $M, N, P$. Chứng minh hệ thức*
$$\frac{V_{S.AMNP} }{V_{S.ABCD} } = \left(\frac{\cos 2\alpha}{\cos\alpha}\right)^2.$$

**Lời giải (Hình 6).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-09-6.svg' | relative_url }}" alt="Hình 6: Hình chóp S.ABCD có SA vuông góc đáy và thiết diện AMNP">
  <figcaption>Hình 6</figcaption>
</figure>

Dễ thấy $\widehat{BSC} = \alpha,\ SB \perp BC,\ SC \perp AN$ và:
$$\frac{V_{S.AMNP} }{V_{S.ABCD} } = \frac{2V_{S.AMN} }{2V_{S.ABC} } = \frac{SA}{SA} \cdot \frac{SM}{SB} \cdot \frac{SN}{SC} = \frac{SM}{SB} \cdot \frac{SN}{SC}.$$
Trong tam giác vuông $SAB$ có $SM \cdot SB = SA^2 \Rightarrow \dfrac{SM}{SB} = \dfrac{SA^2}{SB^2}$. Trong tam giác vuông $SAC$ có $SN \cdot SC = SA^2 \Rightarrow \dfrac{SN}{SC} = \dfrac{SA^2}{SC^2}$.
Mặt khác $SB = a\cot\alpha,\ SC = \dfrac{a}{\sin\alpha}$ nên $SA^2 = SB^2 - AB^2 = a^2\cot^2\alpha - a^2 = a^2\left(\dfrac{\cos^2\alpha}{\sin^2\alpha} - 1\right) = \dfrac{a^2\cos 2\alpha}{\sin^2\alpha}$. Do đó:
$$\frac{SM}{SB} = \frac{SA^2}{SB^2} = \frac{a^2\cos 2\alpha}{\sin^2\alpha} \cdot \frac{\sin^2\alpha}{a^2\cos^2\alpha} = \frac{\cos 2\alpha}{\cos^2\alpha}; \qquad \frac{SN}{SC} = \frac{SA^2}{SC^2} = \frac{a^2\cos 2\alpha}{\sin^2\alpha} \cdot \frac{\sin^2\alpha}{a^2} = \cos 2\alpha.$$
Suy ra: $\dfrac{V_{S.AMNP} }{V_{S.ABCD} } = \dfrac{\cos 2\alpha}{\cos^2\alpha} \cdot \cos 2\alpha = \left(\dfrac{\cos 2\alpha}{\cos\alpha}\right)^2$.

### Bài tập tương tự

1. Cho hình chóp $S.ABCD$ đáy $ABCD$ là hình bình hành. Gọi $K$ là trung điểm của $SC$. Mặt phẳng qua $AK$ cắt các cạnh $SB, SD$ lần lượt tại $M, N$. Chứng minh hệ thức $\dfrac{SB}{SM} + \dfrac{SD}{SN} = 3$.
2. Cho một hình hộp $ABCD.A'B'C'D'$ có tất cả các cạnh bằng nhau và bằng $AC'$, góc tam diện đỉnh $A$ là đều.
   - a) Tính số đo góc các mặt của tam diện đỉnh $A$.
   - b) Một mặt phẳng cắt các cạnh $AB, AD, AA'$ tương ứng tại $M, N, P$ và cắt $AC'$ tại $Q$. Chứng minh hệ thức $\dfrac{1}{AQ} = \dfrac{1}{AM} + \dfrac{1}{AN} + \dfrac{1}{AP}$.
3. Một mặt phẳng cắt tất cả các cạnh bên của một hình chóp lục giác đều (đỉnh $S$) tại các điểm $A, B, C, D, E, F$. Chứng minh hệ thức
   $$\frac{1}{SA} + \frac{1}{SD} = \frac{1}{SB} + \frac{1}{SE} = \frac{1}{SC} + \frac{1}{SF}.$$

*Lê Quốc Hán (Trường Đại Học Vinh, Nghệ An)*

*Nhận xét (Lê Mai, Hà Nội):* Kỳ này bạn Nguyễn Hùng Cường (xã Nhơn Mỹ, TX. An Nhơn, Bình Định) đã nêu được bài toán 79.1 và giải bài toán này bằng $2$ cách (dùng bổ đề 3 và dùng phương pháp biểu diễn vectơ). Xin hoan nghênh bạn.

## Đề bài toán 81

*Mời các bạn gửi lời giải bài toán 81 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 29.2.2024.*

**Bài toán 81.** *Tìm giá trị nhỏ nhất và lớn nhất của hàm số $y = x^2\sqrt{2 - |x|}$.*

*Trần Đức Phương (GV THPT Giao Thủy, Nam Định)*
