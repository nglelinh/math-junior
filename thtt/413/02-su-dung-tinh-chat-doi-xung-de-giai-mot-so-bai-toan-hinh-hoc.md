---
layout: thtt_article
title: "Sử dụng tính chất đối xứng để giải một số bài toán hình học"
slug: "02-su-dung-tinh-chat-doi-xung-de-giai-mot-so-bai-toan-hinh-hoc"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Khánh Nguyên (GV THCS Hồng Bàng, Hải Phòng)"
issue: 413
month: "11"
year: 2011
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/413/02-su-dung-tinh-chat-doi-xung-de-giai-mot-so-bai-toan-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/413/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

*Để giải tốt một bài toán nói chung và bài toán hình học nói riêng, ngoài việc nắm vững kiến thức cơ bản, kiến thức nâng cao, chúng ta cần phải biết thêm một số kĩ năng, kĩ thuật khác như vẽ thêm đường phụ, sử dụng các phép biến hình, ... Bài viết này chúng tôi muốn trao đổi cùng bạn đọc là việc sử dụng tính chất đối xứng để dự đoán vẽ thêm hình, từ đó tìm ra lời giải một số bài toán hình học.*

---

**Bài toán 1.** *Trên hai cạnh $Ox$ và $Oy$ của góc $xOy$ lần lượt lấy các điểm $A$ và $B$ sao cho $\dfrac{1}{OA} + \dfrac{1}{OB} = \dfrac{1}{m}$, với $m$ là số dương cho trước. Chứng minh rằng đường thẳng $AB$ luôn đi qua một điểm cố định.*

**Phân tích.** Nhận thấy trong hệ thức $\dfrac{1}{OA} + \dfrac{1}{OB} = \dfrac{1}{m}$, $OA$ và $OB$ có vai trò như nhau. Nếu lấy các điểm $A_1$ và $B_1$ lần lượt đối xứng với các điểm $A$ và $B$ qua tia phân giác của góc $xOy$ thì các điểm $A_1$ và $B_1$ cũng thỏa mãn đề bài. Do đó nếu $K$ là điểm cố định thì đường thẳng $A_1B_1$ cũng phải đi qua điểm cố định ấy. Vì hai đường thẳng $AB$ và $A_1B_1$ đối xứng với nhau qua tia phân giác của góc $xOy$ nên chúng phải cắt nhau trên tia phân giác đó. Từ đó ta có lời giải sau đây.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/413/figures/02-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** *(h. 1).* Vẽ tia phân giác $Oz$ của góc $xOy$ cắt đoạn $AB$ tại $K$, kẻ $KM \parallel OB$ ($M \in OA$). Ta có tam giác $MOK$ cân tại $M$ và

$$\frac{OM}{OA} + \frac{OM}{OB} = \frac{KB}{AB} + \frac{MK}{OB} = \frac{KB}{AB} + \frac{AK}{AB} = 1.$$

Suy ra $\dfrac{1}{OA} + \dfrac{1}{OB} = \dfrac{1}{OM}$, kết hợp với giả thiết ta có $OM = m$ (cho trước) nên $M$ là điểm cố định, mà $MK \parallel OB$ suy ra $K$ là điểm cố định (đpcm). $\blacksquare$

Qua bài toán trên các bạn thấy không phải ngẫu nhiên mà chúng ta lại vẽ thêm tia phân giác của góc $xOy$. Mọi đường kẻ thêm đều có lí do của nó!

---

**Bài toán 2.** *Cho đường tròn tâm $O$ và đường thẳng $d$ không có điểm chung với $(O)$. Từ điểm $M$ bất kì trên $d$ vẽ các tiếp tuyến $MA, MB$ đến đường tròn. Chứng minh rằng đường thẳng $AB$ luôn đi qua một điểm cố định.*

**Phân tích.** Hạ $OH$ vuông góc với đường thẳng $d$. Ta thấy bài toán có tính đối xứng qua đường thẳng $OH$. Do đó nếu tồn tại điểm cố định thì điểm cố định đó phải nằm trên đường thẳng $OH$. Ta có lời giải như sau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/413/figures/02-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** *(h. 2).* Hạ $OH$ vuông góc với $d$, dễ thấy $OH$ cố định. Gọi $I$ là giao của $OH$ với $AB$, nối $OM$ cắt $AB$ tại $K$. Do $OM \perp AB$ nên tứ giác $MKIH$ nội tiếp suy ra

$$OI \cdot OH = OK \cdot OM = OB^2 = R^2 \quad \text{($R$ là bán kính của đường tròn $(O)$)}$$

$$\Rightarrow OI = \frac{R^2}{OH} \Rightarrow I \text{ là điểm cố định (đpcm).} \quad \blacksquare$$

---

**Bài toán 3.** *Cho một điểm $A$ nằm ngoài đường tròn $(O)$. Từ $A$ vẽ cát tuyến $ABC$ bất kì với đường tròn ($B$ nằm giữa $A$ và $C$). Tại $B$ và $C$ vẽ các tiếp tuyến với đường tròn $(O)$, cắt nhau tại $M$. Chứng minh rằng điểm $M$ nằm trên một đường cố định.*

**Phân tích.** Ta thấy bài toán có tính chất đối xứng qua đường thẳng $AO$. Mặt khác, khi cát tuyến $ABC$ trùng với đường thẳng $AO$ thì các tiếp tuyến tại $B$ và $C$ song song với nhau, khi đó ta coi điểm $M$ ở xa vô tận. Vì vậy nếu điểm $M$ nằm trên một đường cố định thì đó phải là đường thẳng nhận $AO$ làm trục đối xứng. Do đó ta có lời giải sau đây.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/413/figures/02-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bài toán 3">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** *(h. 3).* Hạ $MH$ vuông góc với $AO$, nối $MO$ cắt $BC$ tại $K$. Ta có tứ giác $AMKH$ nội tiếp nên

$$OH \cdot OA = OK \cdot OM = OC^2 = R^2 \quad \text{($R$ là bán kính của đường tròn $(O)$).}$$

Suy ra $OH = \dfrac{R^2}{OA}$ (không đổi). Do $A, O$ cố định nên $H$ cố định.

Vậy $M$ chạy trên đường thẳng cố định vuông góc với $AO$ tại $H$ với $OH = \dfrac{R^2}{OA}$. $\blacksquare$

---

**Bài toán 4.** *Gọi $A$ là một điểm di động trên cung tròn $\widehat{BC}$ cho trước. Đường tròn nội tiếp tam giác $ABC$ tiếp xúc với các cạnh $AB$ và $AC$ lần lượt tại $K$ và $M$. Chứng minh rằng đường thẳng $KM$ luôn tiếp xúc với một đường tròn cố định.*

**Phân tích.** Vì điểm $A$ di động trên cung tròn $\widehat{BC}$ nên hình 4 có tính đối xứng qua đường trung trực của đoạn $BC$. Do đó nếu tồn tại đường tròn cố định thì tâm của nó phải nằm trên đường trung trực của đoạn thẳng $BC$. Ta dự đoán đó là trung điểm $I$ của đoạn thẳng $BC$. Từ đó, ta có lời giải sau đây.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/413/figures/02-hinh-4.svg' | relative_url }}" alt="Hình 4 — Bài toán 4">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** *(h. 4).* Gọi $I$ là trung điểm của đoạn thẳng $BC$. Từ $B, I, C$ lần lượt hạ các đường vuông góc $BD, IJ, CE$ xuống đường thẳng $KM$. Khi đó $IJ$ là đường trung bình của hình thang vuông $BDEC$, nên ta có

$$IJ = \frac{BD + CE}{2}. \tag{1}$$

Mặt khác, dễ thấy $\widehat{DBK} = \widehat{ECM} = \dfrac{\widehat{BAC}}{2}$ không đổi, mà

$$BD + CE = BK \cdot \cos \widehat{DBK} + CM \cdot \cos \widehat{ECM} = (BK + CM) \cos \frac{\widehat{BAC}}{2} = BC \cos \frac{\widehat{BAC}}{2}. \tag{2}$$

Từ (1) và (2) suy ra $IJ = \dfrac{1}{2} BC \cos \dfrac{\widehat{BAC}}{2}$ là một đại lượng không đổi, mà $I$ là điểm cố định nên đường thẳng $KM$ luôn tiếp xúc với đường tròn cố định tâm $I$, bán kính $IJ$ không đổi. $\blacksquare$

---

*Các bạn thân mến! Trên đây là một số bài toán hình học được định hướng giải nhờ sử dụng tính chất đối xứng. Rất mong các bạn vận dụng thành công phương pháp này trong việc giải một số dạng bài tập hình học khác. Sau đây là một số bài tập áp dụng.*

### Bài tập áp dụng

**1.** Cho trước góc $xOy$, hai điểm $A$ và $B$ lần lượt chuyển động trên $Ox$ và $Oy$ sao cho $OA + OB = k$ cho trước. Chứng minh rằng:
a) Trung trực của đoạn thẳng $AB$ luôn đi qua một điểm cố định.
b) Đường tròn ngoại tiếp tam giác $OAB$ luôn đi qua một điểm cố định.

**2.** Cho hai đường tròn $(O; R)$ và $(O'; R')$ tiếp xúc ngoài tại $A$ ($R > R'$). Các điểm $M$ và $N$ lần lượt di động trên $(O)$ và $(O')$ sao cho $\widehat{MAN} = 90^\circ$. Chứng minh rằng đường thẳng $MN$ luôn đi qua một điểm cố định.

**3.** Cho đường tròn $(O; R)$ và điểm $A$ cố định ở trên đó. $M$ là điểm chuyển động trên đường tròn $(O)$. Các tiếp tuyến tại $A$ và $M$ cắt nhau ở $P$. Một đường tròn $(O_1; R_1)$ biến thiên đi qua $M$ và tiếp xúc với $AP$ tại $P$. Chứng minh rằng đường tròn $(O_1; R_1)$ luôn tiếp xúc với một đường tròn cố định.
