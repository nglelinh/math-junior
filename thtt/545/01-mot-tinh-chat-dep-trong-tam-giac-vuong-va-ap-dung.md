---
layout: thtt_article
title: "Một tính chất đẹp trong tam giác vuông và áp dụng"
slug: "01-mot-tinh-chat-dep-trong-tam-giac-vuong-va-ap-dung"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Văn Bản (GV THCS Thanh Yên, Điện Biên)"
issue: 545
month: 11
year: 2022
magazine_pages: "1–3"
lang: vi
permalink: /thtt/545/01-mot-tinh-chat-dep-trong-tam-giac-vuong-va-ap-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong tam giác vuông có biết bao điều kỳ diệu như: Định lý Pythagore, các hệ thức lượng,... Trong bài viết này, tác giả xin giới thiệu thêm "một tính chất đẹp trong tam giác vuông và áp dụng" tới bạn đọc, dưới đây là nội dung bài viết.

## I. Tính chất

*Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$. Trên $AB, AC$ lần lượt lấy $2$ điểm $M, N$ sao cho $AM = AN = AH$. Khi đó đường thẳng $MN$ đi qua tâm đường tròn nội tiếp các tam giác $ABH$ và tam giác $ACH$.*

**Chứng minh.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/figures/fig-01-tinh-chat.svg' | relative_url }}" alt="Hình vẽ chứng minh tính chất đường thẳng MN đi qua tâm nội tiếp tam giác ABH và ACH">
</figure>

Gọi $I, J$ lần lượt là tâm đường tròn nội tiếp các tam giác $ABH$ và tam giác $ACH$.

Xét tam giác $AMI$ và tam giác $AHI$ có:

$AI$ chung, $\widehat{MAI} = \widehat{HAI}$ (theo cách dựng điểm $I$), $AM = AH \Rightarrow \triangle AMI = \triangle AHI$ (c.g.c)
$$\Rightarrow \widehat{AMI} = \widehat{AHI} = 45^\circ \Rightarrow I \in MN.$$

Tương tự ta có: $\triangle ANJ = \triangle AHJ$ (c.g.c)
$$\Rightarrow \widehat{ANJ} = \widehat{AHJ} = 45^\circ \Rightarrow J \in MN.$$

Vậy $MN$ đi qua tâm đường tròn nội tiếp các tam giác $ABH$ và tam giác $ACH$ (đpcm).

*Nhận xét.* Từ chứng minh trên ta cũng thấy: *Nếu đường thẳng $IJ$ cắt $AB, AC$ lần lượt tại $M, N$ thì ta cũng có $AM = AN = AH$.*

## II. Một vài áp dụng

### Bài toán 1
*Cho tam giác $ABC$ vuông tại $A$ ($AB < AC$), đường cao $AH$. Trên $AC$ lấy điểm $K$ sao cho $CK^2 = \dfrac{BC(BC - 2AH)}{4}$. Đường thẳng qua $K$ vuông góc với $AC$ cắt đường tròn ngoại tiếp tam giác $ABC$ tại $N$ ($A$ và $N$ nằm cùng phía đối với $BC$). Gọi $E, F$ lần lượt là tâm đường tròn nội tiếp tam giác $ABH$ và tam giác $ACH$. Chứng minh $EF \parallel BN$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/figures/fig-01-bt1.svg' | relative_url }}" alt="Hình vẽ Bài toán 1: đường tròn ngoại tiếp tam giác ABC và EF song song BN">
</figure>

Gọi $I, J$ lần lượt là giao điểm của $EF$ với $AB$ và $AC$. Dễ thấy tam giác $AIJ$ vuông cân tại $A$ (theo tính chất trên).

Gọi $M$ là điểm thuộc đoạn $AC$ sao cho $AM = AB$.

Từ điều kiện $CK^2 = \dfrac{BC(BC - 2AH)}{4}$ suy ra:
$$\begin{aligned}
4CK^2 &= BC^2 - 2BC \cdot AH = AB^2 + AC^2 - 2BC \cdot AH \\
&= AB^2 + AC^2 - 2AB \cdot AC = (AC - AB)^2
\end{aligned}$$
$$\Rightarrow CK = \frac{AC - AB}{2} = \frac{AC - AM}{2} = \frac{MC}{2} \Rightarrow K \text{ là trung điểm của } MC.$$

Kéo dài $BM$ cắt đường tròn ngoại tiếp tam giác $ABC$ tại $Q$ thì $\widehat{QCA} = \widehat{ABQ} = 45^\circ$ (cùng chắn cung $AQ$), suy ra tam giác $CQM$ vuông cân tại $Q$, suy ra $QK$ vuông góc với $MC$, suy ra $Q$ trùng với $N$ hay ba điểm $B, M, Q$ thẳng hàng suy ra $BN \parallel IJ$ hay $EF \parallel BN$ (đpcm).

### Bài toán 2 (IMO 1988)
*Cho tam giác $ABC$ vuông tại $A$, $D$ là chân đường cao hạ từ $A$. Đường thẳng nối tâm các đường tròn nội tiếp các tam giác $ABD$ và tam giác $ACD$ cắt $AB, AC$ lần lượt tại $K$ và $L$. Gọi $S$ và $T$ lần lượt là diện tích các tam giác $ABC$ và tam giác $AKL$. Chứng minh $S \ge 2T$.*

**Lời giải 1.** Áp dụng tính chất ban đầu ta được $AK = AL = AD$ suy ra:
$$T = S_{\triangle AKL} = \frac{1}{2} AK \cdot AL = \frac{1}{2} AD^2$$
$$\Rightarrow \frac{1}{2T} = \frac{1}{AD^2} = \frac{1}{AB^2} + \frac{1}{AC^2} \ge \frac{2}{AB \cdot AC} = \frac{2}{2S} = \frac{1}{S} \Rightarrow S \ge 2T.$$

Dấu "$=$" xảy ra $\Leftrightarrow AB = AC$ hay tam giác $ABC$ vuông cân tại $A$.

**Lời giải 2.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/figures/fig-01-bt2.svg' | relative_url }}" alt="Hình vẽ Lời giải 2 Bài toán 2 (IMO 1988)">
</figure>

Gọi $M$ là trung điểm $BC$, dễ thấy:
$$AM = BM = MC; \quad BC = 2AM.$$

Vì $AD$ là đường cao hạ từ $A$ xuống $BC$, suy ra $AD \le AM$; $T = \dfrac{1}{2} AD^2$;
$$S = \frac{1}{2} AD \cdot BC = \frac{1}{2} AD \cdot 2AM = AD \cdot AM \Rightarrow S \ge 2T.$$

Dấu bằng xảy ra khi $AD = AM$ hay tam giác $ABC$ vuông cân tại $A$.

### Bài toán 3 *(Đề thi vào lớp 10, THPT chuyên Lê Hồng Phong, Nam Định, năm học 1998–1999, Ban A – B)*
*Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$. Gọi $I, J, K$ lần lượt là tâm đường tròn nội tiếp $\triangle ABC, \triangle ABH, \triangle ACH$.*

1. *Chứng minh $AI$ vuông góc với $JK$.*
2. *Chứng minh tứ giác $BJKC$ nội tiếp một đường tròn.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/figures/fig-01-bt3.svg' | relative_url }}" alt="Hình vẽ Bài toán 3: AI vuông góc JK và tứ giác BJKC nội tiếp">
</figure>

1) Gọi $M, N$ lần lượt là giao điểm của $JK$ với $AB, AC$. Theo tính chất ban đầu ta có tam giác $AMN$ vuông cân tại $A$, suy ra $AI$ vuông góc với $MN$ hay $AI$ vuông góc với $JK$.

*Chú ý.* Bằng phương pháp cộng góc ta có thể chứng minh được $I$ là trực tâm tam giác $AJK$.

2) Gọi $P$ là giao điểm của $CI$ với $AJ$, $Q$ là giao điểm của $AI$ với $JK$.

Đặt $x = \dfrac{\widehat{C}}{2}$; $y = \dfrac{\widehat{B}}{2}$; $\widehat{HAI} = \alpha$, ta có:
$$\widehat{BAH} = \widehat{ACB}; \quad \widehat{CAH} = \widehat{ABC}$$
$$\Rightarrow x + x + \alpha = y + y - \alpha \Rightarrow y = x + \alpha \quad (1).$$

Do $I$ là trực tâm tam giác $AJK$ nên:
$$\widehat{JKP} = \widehat{JAQ} = \widehat{JAH} + \widehat{HAQ} = x + \alpha \quad (2).$$

Từ $(1)$ và $(2)$ suy ra:
$$y = \widehat{JBC} = \widehat{JKP}.$$

Vậy tứ giác $BCKJ$ nội tiếp (đpcm).

*Lưu ý.* Nếu gọi $I_a$ là tâm đường tròn bàng tiếp góc $A$ thì $I_a$ thuộc đường tròn ngoại tiếp tam giác $BCI$.

### Bài toán 4
*Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$. Đường thẳng đi qua tâm đường tròn nội tiếp các tam giác $ABH$, tam giác $ACH$ cắt $AB, AC$ lần lượt tại $M, N$. Chứng minh rằng:*
$$\cot^4 B = \frac{AB^4}{AC^4} = \frac{BM(AB + AN)}{CN(AC + AM)}.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/figures/fig-01-bt4.svg' | relative_url }}" alt="Hình vẽ Bài toán 4: đường tròn tâm A bán kính AH">
</figure>

Áp dụng tính chất trên ta có: $AM = AN$, do vậy nên:
$$\frac{BM(AB + AN)}{CN(AC + AM)} = \frac{BM(AB + AM)}{CN(AC + AN)}.$$

Dựng đường tròn tâm $A$, bán kính $AH$. Áp dụng hệ thức lượng trong đường tròn $(A)$ ta được:
$$BH^2 = BM(AB + AM); \quad CH^2 = CN(AC + AN)$$
$$\Rightarrow \frac{BM(AB + AM)}{CN(AC + AN)} = \frac{BH^2}{CH^2}.$$

Lại có: $AH = AB \sin B$; $BH = AB \cos B$; $AB = BC \cos B$; $AC = BC \sin B$
$$\Rightarrow AH = BC \sin B \cos B; \quad BH = BC \cos^2 B;$$
$$CH = \frac{AH^2}{BH} = BC \sin^2 B \Rightarrow \frac{BH}{CH} = \frac{BC \cos^2 B}{BC \sin^2 B} = \cot^2 B$$
$$\Rightarrow \cot^4 B = \frac{BH^2}{CH^2} = \frac{BM(AB + AM)}{CN(AC + AN)} = \frac{AB^4}{AC^4} \quad \text{(đpcm)}.$$

### Bài toán 5
*Cho tam giác $ABC$ vuông tại $A$ ($AB < AC$), đường cao $AH$. Đường thẳng đi qua tâm đường tròn nội tiếp các tam giác $ABH$, tam giác $ACH$ cắt $AB, AC$ lần lượt tại $N, P$. Trên tia đối của tia $BC$ lấy $M$ sao cho $MC \cdot NB = MB \cdot PC$. Chứng minh rằng ba điểm $M, N, P$ thẳng hàng.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/figures/fig-01-bt5.svg' | relative_url }}" alt="Hình vẽ Bài toán 5: chứng minh ba điểm M, N, P thẳng hàng bằng Menelaus">
</figure>

Kéo dài $NP$ cắt $BC$ tại $K$. Vì $AB < AC$ nên dễ thấy $K$ thuộc tia đối của tia $BC$. Áp dụng định lý Menelaus cho $\triangle ABC$ với cát tuyến $KNP$, ta có:
$$\frac{KC}{KB} \cdot \frac{NB}{NA} \cdot \frac{PA}{PC} = 1.$$

Áp dụng tính chất trên ta có $PA = NA$, suy ra:
$$\frac{KC}{KB} \cdot \frac{NB}{PC} = 1 \Rightarrow \frac{NB}{PC} = \frac{KB}{KC}.$$

Kết hợp với giả thiết $\dfrac{NB}{PC} = \dfrac{MB}{MC}$ suy ra:
$$\frac{KB}{KC} = \frac{MB}{MC} \Rightarrow K \text{ trùng với } M \text{ chứng tỏ } 3 \text{ điểm } M, N, P \text{ thẳng hàng (đpcm)}.$$

## III. Bài tập vận dụng

**Bài toán 6.** Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$. Gọi $r, r_1, r_2$ lần lượt là bán kính đường tròn nội tiếp các tam giác $ABC, ABH, ACH$. Chứng minh rằng $r^2 = r_1^2 + r_2^2$.

**Bài toán 7.** Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$. Gọi $I, J$ lần lượt là tâm đường tròn nội tiếp tam giác $ABH$ và tam giác $ACH$. Gọi $S$ là diện tích của tam giác $ABC$ với các cạnh là $a, b, c$. Chứng minh rằng:
$$S_{\triangle IHJ} \le \frac{2S^2}{(a + b + c)^2}.$$
