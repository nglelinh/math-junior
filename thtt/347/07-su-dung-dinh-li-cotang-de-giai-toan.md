---
layout: thtt_article
title: "Sử dụng định lí cotang để giải toán"
slug: "07-su-dung-dinh-li-cotang-de-giai-toan"
section: "Phương pháp giải toán"
author: "Nguyễn Bá Đang (Sở GD–ĐT Hải Dương)"
issue: 347
month: "05"
year: 2006
magazine_pages: "12–13, tiếp tr. 10"
pages: "12–13, 10"
lang: vi
permalink: /thtt/347/07-su-dung-dinh-li-cotang-de-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/347/photos/banner-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trong sách giáo khoa Hình học 10 ta có định lí cosin cho tam giác $ABC$ bất kì ($BC = a, AC = b, AB = c$):

$$\cos A = \frac{b^2 + c^2 - a^2}{2bc}. \qquad (1)$$

Từ đây suy ra kết quả rất hữu ích sau.

### Định lí cotang

*Với mọi tam giác $ABC$ có diện tích $S_{ABC}$, ta có:*

$$\cot A = \frac{b^2 + c^2 - a^2}{4S_{ABC}}, \qquad \cot A + \cot B + \cot C = \frac{a^2 + b^2 + c^2}{4S_{ABC}}.$$

**Chứng minh.** Kết hợp $(1)$ với $S_{ABC} = \dfrac{1}{2}bc\sin A$, ta được $\cot A = \dfrac{\cos A}{\sin A} = \dfrac{b^2 + c^2 - a^2}{4S_{ABC}}$. Tương tự cho $\cot B$ và $\cot C$, cộng vế theo vế thu được $\cot A + \cot B + \cot C = \dfrac{a^2 + b^2 + c^2}{4S_{ABC}}$.

### Bổ đề 1
*Trong $\triangle ABC$ có trung tuyến $AM$, đặt $\widehat{MAB} = \alpha$, $\widehat{MAC} = \beta$. Khi đó:*

$$\cot\alpha + \cot C = \cot\beta + \cot B.$$

*(Suy trực tiếp từ định lí cotang cho ba tam giác $ABC, ABM, ACM$ với $S_{ABM} = S_{ACM} = \dfrac{1}{2}S_{ABC}$.)*

### Bổ đề 2
*Cho điểm $M$ thuộc cạnh $BC$ của $\triangle ABC$ sao cho $\dfrac{BM}{MC} = \dfrac{m}{n}$, đặt $\widehat{MAB} = \alpha$, $\widehat{AMB} = \beta$. Khi đó:*  
a) $(m + n)\cot\beta = m\cot C - n\cot B$;  
b) $m\cot\alpha = (m + n)\cot A + n\cot B$.

**Chứng minh.**  
a) Kẻ $AH \perp BC$, giả sử $H$ nằm trên đoạn $BM$. Khi đó $BM = BH + HM = AH(\cot B + \cot\beta)$ và $MC = HC - HM = AH(\cot C - \cot\beta)$. Do $\dfrac{BM}{MC} = \dfrac{m}{n}$ nên $\dfrac{\cot B + \cot\beta}{\cot C - \cot\beta} = \dfrac{m}{n}$, suy ra $(m + n)\cot\beta = m\cot C - n\cot B$.  
b) Kẻ $ME \parallel AC$ ($E \in AB$), khi đó $\widehat{MEB} = \widehat{BAC}$. Áp dụng câu a) cho $\triangle ABM$ thu được đpcm.

### Bài toán 1
*Cho $\triangle ABC$, trung tuyến $AM$ và $\widehat{AMB} = \alpha$. Chứng minh rằng:*

$$\cot\alpha = \frac{\sin(B - C)}{2\sin B\sin C}.$$

**Lời giải.** Hệ thức tương đương với $2\cot\alpha = \cot C - \cot B$, đây chính là trường hợp $m = n$ (trung điểm $M$ của $BC$) trong Bổ đề 2a.

### Bài toán 2
*Giả sử $M$ là điểm trong $\triangle ABC$ thỏa mãn $\widehat{MAB} = \widehat{MBC} = \widehat{MCA} = \alpha$ ($M, \alpha$ gọi là điểm và góc Brocard).*  
a) *Chứng minh $\cot\alpha = \cot A + \cot B + \cot C$.*  
b) *Xác định dạng $\triangle ABC$ để $\alpha$ lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/347/figures/cotang-hinh-1.svg' | relative_url }}" alt="Hình 1 — Điểm và góc Brocard trong tam giác ABC">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải** *(h. 1).*  
a) Áp dụng định lí cotang cho các tam giác $MAB, MBC, MCA$:

$$\cot\alpha = \frac{MA^2 + c^2 - MB^2}{4S_{MAB}} = \frac{MB^2 + a^2 - MC^2}{4S_{MBC}} = \frac{MC^2 + b^2 - MA^2}{4S_{MCA}} = \frac{a^2 + b^2 + c^2}{4S_{ABC}}.$$

Do đó $\cot\alpha = \cot A + \cot B + \cot C$.

b) Vì $a^2 + b^2 + c^2 \ge 4\sqrt{3}\,S_{ABC}$ (đẳng thức khi $a = b = c$), nên $\cot\alpha \ge \sqrt{3} \implies \alpha \le 30^\circ$. Góc $\alpha$ đạt lớn nhất bằng $30^\circ$ khi $\triangle ABC$ đều.

### Bài toán 3
*Cho $\triangle ABC$ có $\widehat{B} = 2\widehat{C}$. Trên cạnh $BC$ lấy điểm $D$ sao cho $BD = 2DC$; kéo dài $AD$ về phía $D$ sao cho $AD = DE$. Chứng minh rằng $2\widehat{BCE} - \widehat{CBE} = 180^\circ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/347/figures/cotang-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tam giác ABC với BD = 2DC và AD = DE">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải** *(h. 2).* Vì $BD = 2DC$ nên theo Bổ đề 2:

$$3\cot D_1 = 2\cot C - \cot B = 3\cot D_2. \qquad (1)$$

Trong $\triangle ABE$ có $BD$ là trung tuyến, áp dụng các bổ đề trên:

$$\cot B_1 = \cot B + \cot E_1 - \cot A_1 \quad (2), \qquad 2\cot D_1 = \cot E_1 - \cot A_1 \quad (3).$$

Tương tự trong $\triangle ACE$:

$$\cot C_1 = \cot C + \cot E_2 - \cot A_2 \quad (4), \qquad 2\cot D_2 = \cot A_2 - \cot E_2 \quad (5).$$

Thay $(1)$ và $(3)$ vào $(2)$ ta được $\cot B_1 = \cot B + \dfrac{2}{3}(2\cot C - \cot B) = \dfrac{\cot B + 4\cot C}{3}$. Do $\widehat{B} = 2\widehat{C}$ nên $\cot B = \dfrac{\cot^2 C - 1}{2\cot C}$, suy ra:

$$\cot B_1 = \frac{9\cot^2 C - 1}{6\cot C}. \qquad (6)$$

Thay $(1)$ và $(5)$ vào $(4)$ ta được:

$$\cot C_1 = \cot C - \frac{2}{3}(2\cot C - \cot B) = -\frac{1}{3\cot C}. \qquad (7)$$

Để chứng minh $2\widehat{BCE} - \widehat{CBE} = 180^\circ$, ta kiểm tra $\cot 2C_1 = \cot B_1$. Thật vậy:

$$\cot 2C_1 = \frac{\cot^2 C_1 - 1}{2\cot C_1} \qquad (8).$$

Thay $(7)$ vào $(8)$ ta nhận được:

$$\cot 2C_1 = \frac{9\cot^2 C - 1}{6\cot C}. \qquad (9)$$

Từ $(6)$ và $(9)$ suy ra điều phải chứng minh.

### Bài toán 4
*Tiếp tuyến với đường tròn ngoại tiếp $\triangle ABC$ tại $B$ và $C$ cắt tiếp tuyến tại $A$ theo thứ tự ở $D$ và $K$. Đường thẳng $BK$ cắt $AC$ tại $M$, đường thẳng $CD$ cắt cạnh $AB$ tại $N$; gọi $Q$ là trung điểm của $BM$, $P$ là trung điểm của $CN$; đường thẳng $BP$ cắt $CQ$ tại $I$. Chứng minh rằng $\triangle BIC$ cân.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/347/figures/cotang-hinh-3.svg' | relative_url }}" alt="Hình 3 — Tiếp tuyến tại A, B, C của đường tròn ngoại tiếp tam giác ABC">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải** *(h. 3).* Đặt $BC = a, AC = b, AB = c$. Ta có:

$$\frac{CM}{AM} = \frac{S_{CBK}}{S_{ABK}} = \frac{BC\sin\widehat{BCK}}{AB\sin\widehat{BAK}} = \frac{BC\sin C}{AB\sin A} = \frac{a^2}{c^2}.$$

Theo Bổ đề 2b suy ra $a^2\cot\widehat{CBM} = (a^2 + c^2)\cot B + c^2\cot C$.

Trong $\triangle BCM$ có trung tuyến $CQ$:

$$\begin{aligned}
\cot\widehat{BCQ} &= 2\cot C + \cot\widehat{CBM} = 2\cot C + \frac{a^2 + c^2}{a^2}\cot B + \frac{c^2}{a^2}\cot C \\
&= 2\cot C + \cot B + \frac{c^2}{a^2}(\cot B + \cot C) = 2(\cot B + \cot C) + \cot A.
\end{aligned}$$

Tương tự ta cũng có $\cot\widehat{CBP} = 2(\cot B + \cot C) + \cot A$, suy ra $\widehat{IBC} = \widehat{ICB}$, hay $\triangle BIC$ cân tại $I$.

### Bài tập

1. Cho $\triangle ABC$, $M$ là trung điểm $BC$ và $AB = AM$. Chứng minh:
   a) $3\cot B = \cot C$;
   b) $\sin A = 2\sin(B - C)$.
2. Chứng minh hai trung tuyến $BM$ và $CN$ của $\triangle ABC$ vuông góc với nhau khi và chỉ khi $\cot A = 2(\cot B + \cot C)$.
3. Tiếp tuyến với đường tròn ngoại tiếp $\triangle ABC$ tại $A$ và $B$ cắt nhau tại $D$, đường thẳng $DC$ cắt cạnh $AB$ tại $E$, gọi $I$ là trung điểm $CE$. Xác định dạng $\triangle ABC$ để góc $\widehat{IBC}$ lớn nhất.
