---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/413 và các bài của số 414)"
slug: "10-giai-bai-ky-truoc-414"
section: "Giải bài kì trước"
author: "Tòa soạn THTT"
issue: 418
month: "04"
year: 2012
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/418/10-giai-bai-ky-truoc-414/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/418/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/413

*Có tồn tại hay không hai số tự nhiên $a, b$ để có*

$$(3a + 2b)(7a + 3b) - 4 = \overline{22*12*2011}?$$

**Lời giải.** Giả sử tồn tại hai số tự nhiên $a, b$ để có

$$(3a + 2b)(7a + 3b) = \overline{22*12*2015}. \tag{1}$$

Vế phải của (1) chia hết cho $5$ nhưng không chia hết cho $25$ (vì số chia hết cho $25$ phải có hai chữ số tận cùng là một trong bốn số dạng $00, 25, 50, 75$) (2).

Từ (1) ta thấy tích $(3a + 2b)(7a + 3b)$ phải chia hết cho $5$ nên ít nhất một thừa số của tích chia hết cho $5$. Mặt khác lại có

$$(3a + 2b) + (7a + 3b) = 10a + 5b = 5(2a + b).$$

Suy ra cả hai thừa số của tích $(3a + 2b)(7a + 3b)$ đều chia hết cho $5$, dẫn đến tích đó chia hết cho $25$. Điều này mâu thuẫn với (2). Vậy không tồn tại hai số tự nhiên $a, b$ nào thỏa mãn (1). $\square$

*Nhận xét.* Nhiều bạn xét các số $a, b$ khi chia cho $5$ thiếu số dư $0$, hoặc lập luận dài dòng. *(Tuyên dương các bạn có lời giải đúng ở Vĩnh Phúc, Thanh Hóa, Hà Tĩnh.)* — **VIỆT HẢI**

## Bài T2/414

*Về phía ngoài của tam giác $ABC$, ta dựng các tam giác đều $ABE$ và $BCF$. Gọi $G$ là trọng tâm tam giác $ABE$ và $I$ là trung điểm của $AC$. Tính số đo góc $\widehat{GIF}$.*

**Lời giải.**

- **Trường hợp $\widehat{ABC} = 90^\circ$ (h. 1).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/418/figures/10-t2-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài T2/414">
  <figcaption>Hình 1</figcaption>
</figure>

Ta thấy $G, B, F$ thẳng hàng; $E, G, I$ thẳng hàng và $EI \parallel BC$ đồng thời $IF \parallel AB$. Do đó $EI \perp IF$ suy ra $\widehat{GIF} = 90^\circ$.

- **Trường hợp $\widehat{ABC} < 90^\circ$ (h. 2).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/418/figures/10-t2-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài T2/414">
  <figcaption>Hình 2</figcaption>
</figure>

Dựng điểm $H$ sao cho $I$ là trung điểm của $HF$ thì $\triangle AIH = \triangle CIF$ (c.g.c) $\Rightarrow AH = CF = BF$ (1).

Vì $G$ là trọng tâm của tam giác đều $ABE$ nên $AG = BG$ (2).

Lại có

$$\widehat{GAH} = 360^\circ - \widehat{GAB} - \widehat{BAC} - \widehat{IAH} = 360^\circ - 30^\circ - \widehat{BAC} - (\widehat{ACB} + 60^\circ) = 270^\circ - (\widehat{BAC} + \widehat{ACB}) = 90^\circ + \widehat{ABC} = \widehat{GBF}. \tag{3}$$

Từ (1), (2), (3) suy ra $\triangle AGH = \triangle BGF$ (c.g.c) $\Rightarrow GH = GF$. Tam giác $GHF$ cân tại $G$, có $GI$ là trung tuyến đồng thời là đường cao nên $GI \perp HF$. Vậy $\widehat{GIF} = 90^\circ$.

- **Trường hợp $\widehat{ABC} > 90^\circ$** được xét tương tự như trường hợp $\widehat{ABC} < 90^\circ$. $\square$

*Nhận xét.* Một số bạn đưa ra thêm kết quả: Tam giác $GIF$ vuông tại $I$ có $\widehat{IGF} = 60^\circ,\, \widehat{IFG} = 30^\circ$. *(Tuyên dương các bạn có lời giải tốt ở Phú Thọ, Nam Định, Thanh Hóa, Quảng Ngãi, Trà Vinh.)* — **NGUYỄN XUÂN BÌNH**

## Bài T3/414

*Tìm số nguyên dương $n$ nhỏ nhất sao cho $2^n - 1$ chia hết cho $2011$.*

**Lời giải.** *(Theo bạn Lê Thị Hải Linh, $9^0$, THCS Yên Phong, Bắc Ninh).*

Trong bài này ta dùng kí hiệu $a \equiv b \pmod m$ nghĩa là $(a - b) \vdots m$.

Vì $2011$ là số nguyên tố và $(2, 2011) = 1$ nên theo định lí Fermat nhỏ, ta có $2^{2010} \equiv 1 \pmod{2011}$ hay $(2^{2010} - 1) \vdots 2011$.

Giả sử $n$ là số nguyên dương nhỏ nhất thỏa mãn $(2^n - 1) \vdots 2011$ (1). Suy ra $n \le 2010$.

Giả sử $2010 = nq + r$ với $q, r \in \mathbb{N},\, 0 \le r < n$.

Ta có $2^n \equiv 1 \pmod{2011} \Rightarrow 2^{nq} \equiv 1 \pmod{2011}$. Mà $2^{2010} = 2^{nq + r} \equiv 1 \pmod{2011}$. Do đó $2^{nq}(2^r - 1) \vdots 2011 \Rightarrow (2^r - 1) \vdots 2011$ (vì dễ thấy $(2^{nq}, 2011) = 1$).

Mà $r < n$ và $n$ là số nguyên dương nhỏ nhất thỏa mãn (1) nên $r = 0$. Vậy $n \in \text{Ư}(2010)$. Do $2^{10} - 1 = 1023 < 2011$ nên $n > 10$.

Do $2010 = 2 \cdot 3 \cdot 5 \cdot 67$ nên $n \in \{15, 30, 67, 134, 201, 335, 402, 670, 1005, 2010\}$.

Ta có:
- $2^{15} = 32768 \equiv 592 \pmod{2011}$;
- $2^{30} \equiv 592^2 \pmod{2011} \Rightarrow 2^{30} \equiv 550 \pmod{2011}$;
- $2^{60} \equiv 550^2 \pmod{2011} \Rightarrow 2^{60} \equiv 850 \pmod{2011} \Rightarrow 2^{60}\cdot 2^7 \equiv 850\cdot 2^7 \pmod{2011} \Rightarrow 2^{67} \equiv 206 \pmod{2011}$;
- $2^{134} \equiv 206^2 \pmod{2011} \Rightarrow 2^{134} \equiv 205 \pmod{2011}$;
- $2^{201} \equiv 206^3 \pmod{2011} \Rightarrow 2^{201} \equiv 2010 \pmod{2011}$;
- $2^{335} \equiv 205 \cdot 2010 \pmod{2011} \Rightarrow 2^{335} \equiv 1806 \pmod{2011}$;
- $2^{402} \equiv 2010^2 \pmod{2011} \Rightarrow 2^{402} \equiv 1 \pmod{2011} \Rightarrow (2^{402} - 1) \vdots 2011$.

Vậy $n = 402$ là giá trị cần tìm. $\square$

*Nhận xét.* Duy nhất bạn Hải Linh làm đúng bài này, các bạn còn lại hoặc lập luận không chặt chẽ, hoặc giải sai. Sai lầm của đa số các bạn: (1) Cho rằng từ $2^{2010} \equiv 1 \pmod{2011}$ và $2^n \equiv 1 \pmod{2011}$ suy ra $n = 2010k$ ($n$ có thể là ước của $2010$); (2) Từ $ab \vdots n$, $b$ là số nguyên tố không suy ra được $a \vdots n$ hoặc $b \vdots n$ (ví dụ $a = 8, b = 3, n = 6$). — **TRẦN HỮU NAM**

## Bài T4/414

*Chứng minh rằng với mọi số nguyên $k$ thì phương trình*

$$x^4 - 2010x^3 + (2009 + k)x^2 - 2007x + k = 0$$

*không thể có hai nghiệm nguyên phân biệt.*

**Lời giải.** Đặt $f(x) = x^4 - 2010x^3 + (2009 + k)x^2 - 2007x + k$.

*Nhận xét.* Nếu $a$ là nghiệm nguyên của PT $f(x) = 0$ (1) thì $a$ là số chẵn.

Thật vậy, ta có $f(1) = 2k - 2007$ là số lẻ với $\forall k \in \mathbb{Z}$ nên $x = 1$ không là nghiệm của (1). Do $a$ là nghiệm nên $a \ne 1$ và $f(a) = 0$ và

$$f(a) - f(1) = (a^4 - 2010a^3 + (2009 + k)a^2 - 2007a + k) - (2k - 2007)$$

$$= (a^4 - a^3) - 2009(a^3 - a^2) + k(a^2 - 1) - 2007(a - 1).$$

Mỗi số hạng của tổng trên đều chia hết cho $a - 1$ nên $f(a) - f(1)$ chia hết cho $a - 1$, mà $f(a) - f(1)$ là số lẻ nên $a - 1$ phải là số lẻ, suy ra $a$ là số chẵn (đpcm).

Giả sử $x_1, x_2$ là hai nghiệm nguyên phân biệt của PT (1), theo nhận xét trên suy ra $x_1, x_2$ là hai số chẵn, $x_1 - x_2 \ne 0,\, f(x_1) = f(x_2) = 0$.

Ta có

$$0 = \dfrac{f(x_1) - f(x_2)}{x_1 - x_2} = \dfrac{(x_1^4 - x_2^4) - 2010(x_1^3 - x_2^3) + (2009 + k)(x_1^2 - x_2^2) - 2007(x_1 - x_2)}{x_1 - x_2}$$

$$\Leftrightarrow (x_1^3 + x_1^2 x_2 + x_1 x_2^2 + x_2^3) - 2010(x_1^2 + x_1 x_2 + x_2^2) + (2009 + k)(x_1 + x_2) - 2007 = 0. \tag{2}$$

Do $x_1, x_2$ chẵn nên vế trái của (2) là một số lẻ, vế phải của (2) là số chẵn nên đẳng thức (2) không xảy ra. Điều này chứng tỏ giả sử sai. Vì vậy PT (1) không thể có hai nghiệm nguyên phân biệt. $\square$

*Nhận xét.* Một số bạn rút $k$ đưa về điều kiện $\dfrac{2008 - 3x}{x^2 + 1}$ nguyên rồi giải PT bậc 4 dài dòng và thiếu chính xác. *(Tuyên dương các bạn có lời giải tốt ở Vĩnh Phúc, Bắc Ninh, TP. Hồ Chí Minh.)* — **PHẠM THỊ BẠCH NGỌC**

## Bài T5/414

*Từ điểm $M$ ngoài đường tròn $(O)$ vẽ các tiếp tuyến $MA, MB$ và cát tuyến $MCD$ đến $(O)$, $C$ nằm giữa $M$ và $D$. $AB$ cắt $CD$ tại $N$. Chứng minh rằng*

$$\dfrac{1}{MD} + \dfrac{1}{ND} = \dfrac{2}{CD}.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/418/figures/10-t5-hinh-1.svg' | relative_url }}" alt="Hình vẽ — Bài T5/414">
</figure>

Vì $\widehat{MAC} = \widehat{MDA}$ nên $\triangle MAC \sim \triangle MDA$ (g.g), suy ra $\dfrac{MC}{MA} = \dfrac{AC}{AD}$ (1).

Tương tự, $\triangle MBC \sim \triangle MDB$ (g.g) suy ra $\dfrac{MB}{MD} = \dfrac{BC}{DB}$ (2).

Kết hợp (1) và (2) với lưu ý $MA = MB$ ta có

$$\dfrac{MC}{MD} = \dfrac{AC}{AD}\cdot\dfrac{BC}{DB}. \tag{3}$$

Lại có $\triangle ANC \sim \triangle DNB$ (g.g), $\triangle AND \sim \triangle CNB$ (g.g) suy ra

$$\dfrac{AN}{DN} = \dfrac{AC}{DB},\quad \dfrac{AN}{CN} = \dfrac{AD}{CB} \Rightarrow \dfrac{NC}{ND} = \dfrac{AC}{DB}\cdot\dfrac{CB}{AD}. \tag{4}$$

Từ (3) và (4) suy ra

$$\dfrac{MC}{MD} = \dfrac{NC}{ND} \Rightarrow 1 - \dfrac{CD}{MD} = \dfrac{CD}{ND} - 1.$$

Suy ra $\dfrac{2}{CD} = \dfrac{1}{MD} + \dfrac{1}{ND}$. $\square$

*Nhận xét.* Các bạn tham gia đều cho lời giải đúng. *(Tuyên dương các bạn có lời giải tốt hơn cả ở Vĩnh Phúc, Bắc Ninh, Thanh Hóa, Hà Nội, Hà Nam, Hà Tĩnh, TP. Hồ Chí Minh.)* — **PHAN THỊ MINH NGUYỆT**

## Bài T6/414

*Cho tam giác $ABC$ vuông tại $A$ và thỏa mãn $AB + \sqrt{3}AC = 2BC$. Xác định vị trí điểm $M$ sao cho $4\sqrt{3}\cdot MA + 3\sqrt{7}\cdot MB + \sqrt{39}\cdot MC$ đạt giá trị nhỏ nhất.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/418/figures/10-t6-hinh-1.svg' | relative_url }}" alt="Hình vẽ — Bài T6/414">
</figure>

**Bổ đề.** *Cho tam giác $ABC$ vuông tại $A$ ($BC = a;\, AC = b;\, AB = c$). Kẻ $AH$ vuông góc với $BC$ ($H \in BC$). Gọi $I$ là trung điểm của đoạn $AH$. Khi đó ta có hệ thức*

$$a^2\overrightarrow{IA} + b^2\overrightarrow{IB} + c^2\overrightarrow{IC} = \vec{0}.$$

*Chứng minh.* Kẻ $IE \perp AB$ ($E \in AB$); $IF \perp AC$ ($F \in AC$). Lúc đó tứ giác $AEIF$ là hình chữ nhật. Suy ra

$$\overrightarrow{AI} = \overrightarrow{AE} + \overrightarrow{AF} = \dfrac{AE}{AB}\overrightarrow{AB} + \dfrac{AF}{AC}\overrightarrow{AC}. \tag{1}$$

Mặt khác, $\triangle AIE \sim \triangle ABH$ (g.g) $\Rightarrow \dfrac{AI}{AB} = \dfrac{AE}{AH}$. Từ đó

$$\dfrac{AE}{AB} = \dfrac{AI \cdot AH}{AB^2} = \dfrac{AH^2}{2AB^2} = \dfrac{AB^2 \cdot AC^2}{(AB^2 + AC^2)\cdot 2AB^2} = \dfrac{b^2}{2(b^2 + c^2)} = \dfrac{b^2}{a^2 + b^2 + c^2}.$$

Tương tự có $\dfrac{AF}{AC} = \dfrac{c^2}{a^2 + b^2 + c^2}$. Từ (1) suy ra

$$\overrightarrow{AI} = \dfrac{b^2}{a^2 + b^2 + c^2}\overrightarrow{AB} + \dfrac{c^2}{a^2 + b^2 + c^2}\overrightarrow{AC} = \dfrac{b^2}{a^2 + b^2 + c^2}(\overrightarrow{IB} - \overrightarrow{IA}) + \dfrac{c^2}{a^2 + b^2 + c^2}(\overrightarrow{IC} - \overrightarrow{IA})$$

$$\Leftrightarrow a^2\overrightarrow{IA} + b^2\overrightarrow{IB} + c^2\overrightarrow{IC} = \vec{0} \quad (\text{đpcm}).$$

Từ Bổ đề trên, lưu ý rằng với mọi điểm $M$, ta có

$$a^2\cdot MA\cdot IA + b^2\cdot MB\cdot IB + c^2\cdot MC\cdot IC \ge a^2\overrightarrow{MA}\cdot\overrightarrow{IA} + b^2\overrightarrow{MB}\cdot\overrightarrow{IB} + c^2\overrightarrow{MC}\cdot\overrightarrow{IC}$$

$$= a^2(\overrightarrow{IA} - \overrightarrow{IM})\overrightarrow{IA} + b^2(\overrightarrow{IB} - \overrightarrow{IM})\overrightarrow{IB} + c^2(\overrightarrow{IC} - \overrightarrow{IM})\overrightarrow{IC}$$

$$= a^2 IA^2 + b^2 IB^2 + c^2 IC^2 - \overrightarrow{IM}(a^2\overrightarrow{IA} + b^2\overrightarrow{IB} + c^2\overrightarrow{IC}) = a^2 IA^2 + b^2 IB^2 + c^2 IC^2. \tag{2}$$

Trở lại bài T6/414. Sử dụng bất đẳng thức Bunyakovsky ta thấy

$$AB + \sqrt{3}AC \le \sqrt{(1 + 3)(AB^2 + AC^2)} = 2BC.$$

Đẳng thức xảy ra khi và chỉ khi $AC = \sqrt{3}AB$. Đặt $AB = c$ thì $AC = c\sqrt{3};\, BC = 2c$. Từ $AH \cdot BC = AB \cdot AC \Rightarrow AH = \dfrac{c\sqrt{3}}{2} \Rightarrow IA = \dfrac{c\sqrt{3}}{4}$.

Lại có $BA^2 = BH \cdot BC$ nên $BH = \dfrac{c}{2};\, CH = \dfrac{3c}{2}$. Từ định lí Pythagore ta có

$$IB = \sqrt{IH^2 + HB^2} = \dfrac{c\sqrt{7}}{4};\qquad IC = \sqrt{IH^2 + HC^2} = \dfrac{c\sqrt{39}}{4}.$$

Từ bất đẳng thức (2) ta nhận được

$$4c^2\cdot\dfrac{c\sqrt{3}}{4}MA + 3c^2\cdot\dfrac{c\sqrt{7}}{4}MB + c^2\cdot\dfrac{c\sqrt{39}}{4}MC \ge 4c^2\left(\dfrac{3c^2}{16}\right) + 3c^2\left(\dfrac{7c^2}{16}\right) + c^2\left(\dfrac{39c^2}{16}\right).$$

Hay $4\sqrt{3}\cdot MA + 3\sqrt{7}\cdot MB + \sqrt{39}\cdot MC \ge 18c$. Đẳng thức xảy ra khi và chỉ khi $M \equiv I$.

Tóm lại, khi $M$ là trung điểm của đường cao $AH$ của tam giác vuông $ABC$ ($\widehat{BAC} = 90^\circ$) thỏa mãn $AB + \sqrt{3}AC = 2BC$ thì biểu thức $4\sqrt{3}MA + 3\sqrt{7}MB + \sqrt{39}MC$ đạt giá trị nhỏ nhất. $\square$

*Nhận xét.* Thực chất tam giác vuông $ABC$ là tam giác nửa đều ($\widehat{BAC} = 90^\circ;\, \widehat{ABC} = 60^\circ;\, \widehat{ACB} = 30^\circ$). Bài toán tổng quát là bài toán Toricelli mở rộng (xem Tuyển tập 5 năm Tạp chí Toán học và Tuổi trẻ, trang 126). *(Tuyên dương các bạn có lời giải tương đối tốt ở Nghệ An, Quảng Nam, Đồng Tháp.)* — **HỒ QUANG VINH**

## Bài T7/414

*Giải phương trình $\log_3(7^x + 2) = \log_5(6^x + 19)$.*

**Lời giải.**

- Nếu $x \le 0$ thì ta có $7^x \le 1$, suy ra $\log_3(7^x + 2) \le \log_3 3 = 1$. Mặt khác $\log_5(6^x + 19) > \log_5 19 > 1$. Vậy phương trình đã cho không có nghiệm trong khoảng $(-\infty; 0]$.
- Nếu $x > 0$, PT đã cho tương đương với $\log_3(7^x + 2) - \log_5(6^x + 19) = 0$.

Xét hàm số $f(x) = \log_3(7^x + 2) - \log_5(6^x + 19)$ trên $(0; +\infty)$, ta có

$$f'(x) = \dfrac{1}{\ln 3}\cdot\dfrac{7^x \ln 7}{7^x + 2} - \dfrac{1}{\ln 5}\cdot\dfrac{6^x \ln 6}{6^x + 19} > \dfrac{\ln 6}{\ln 5}\cdot\dfrac{7^x}{7^x + 2} - \dfrac{\ln 6}{\ln 5}\cdot\dfrac{6^x}{6^x + 19}$$

$$= \dfrac{\ln 6}{\ln 5}\cdot\dfrac{19\cdot 7^x - 2\cdot 6^x}{(7^x + 2)(6^x + 19)} > 0, \quad \forall x > 0.$$

Vậy hàm số $f(x)$ đồng biến trên $(0; +\infty)$, do đó phương trình đã cho có nhiều nhất một nghiệm trên $(0; +\infty)$. Dễ thấy $x = 1$ là một nghiệm của PT đã cho.

*Kết luận.* Phương trình đã cho có nghiệm duy nhất là $x = 1$. $\square$

*Nhận xét.* Có ít bạn tham gia giải bài toán này. *(Tuyên dương các bạn có lời giải tốt ở Bắc Ninh, Hải Dương, Nam Định, Quảng Ngãi, Hà Nam.)* — **NGUYỄN THANH HỒNG**

## Bài T8/414

*Cho tam giác $ABC$ thỏa mãn $\tan\dfrac{A}{2}\tan\dfrac{B}{2} = \dfrac{1}{2}$. Chứng minh rằng điều kiện cần và đủ để tam giác $ABC$ vuông là*

$$\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} = \dfrac{1}{10}.$$

**Lời giải.** Ta có $\tan\dfrac{A}{2}\tan\dfrac{B}{2} = \dfrac{1}{2}$

$$\Leftrightarrow 2\sin\dfrac{A}{2}\sin\dfrac{B}{2} = \cos\dfrac{A}{2}\cos\dfrac{B}{2} \tag{1}$$

$$\Leftrightarrow \sin\dfrac{A}{2}\sin\dfrac{B}{2} = \cos\dfrac{A}{2}\cos\dfrac{B}{2} - \sin\dfrac{A}{2}\sin\dfrac{B}{2} \Leftrightarrow \sin\dfrac{A}{2}\sin\dfrac{B}{2} = \sin\dfrac{C}{2}. \tag{2}$$

Từ (1) và (2) suy ra

$$\sin A \sin B = 4\sin\dfrac{A}{2}\sin\dfrac{B}{2}\cdot\cos\dfrac{A}{2}\cos\dfrac{B}{2} = 8\sin^2\dfrac{C}{2}.$$

Lại có $\cos(A + B) = -\cos C = 2\sin^2\dfrac{C}{2} - 1$, nên $\cos A \cos B = 10\sin^2\dfrac{C}{2} - 1$ (3).

Với các kết quả (2) và (3), ta có hệ thức

$$\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} = \dfrac{1}{10} \Leftrightarrow \sin^2\dfrac{C}{2} = \dfrac{1}{10} \Leftrightarrow \cos A \cos B = 0,$$

hay tam giác $ABC$ vuông ở $A$ hoặc $B$. $\square$

*Nhận xét.* Có thể giải bài toán bằng công thức Héron và $\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} = \dfrac{r}{4R}$ nhưng dài và phức tạp hơn. *(Tuyên dương các bạn có lời giải tốt ở Lào Cai, Thanh Hóa, Nghệ An, Gia Lai, Quảng Ngãi, Cần Thơ, Đồng Tháp, Bến Tre, Cà Mau.)* — **NGUYỄN ANH DŨNG**

## Bài T9/414

*Cho tam giác $ABC$ nội tiếp đường tròn $(O; R)$. $M$ là một điểm không nằm trên đường tròn. $MA, MB, MC$ lần lượt cắt đường tròn tại $A_1, B_1, C_1$. Gọi $r, r_1$ lần lượt là bán kính đường tròn nội tiếp tam giác $ABC$ và $A_1 B_1 C_1$. Chứng minh rằng $|R^2 - OM^2| \ge 4r\cdot r_1$.*

**Lời giải.** Trước hết, ta cần có năm bổ đề.

**Bổ đề 1.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O; R)$ và điểm $M$ không nằm trên $(O; R)$. $AM, BM, CM$ theo thứ tự lại cắt $(O; R)$ tại $A_1, B_1, C_1$. Khi đó*

$$\dfrac{MA \cdot BC}{B_1 C_1} = \dfrac{MB \cdot CA}{C_1 A_1} = \dfrac{MC \cdot AB}{A_1 B_1} = \dfrac{MA \cdot MB \cdot MC}{|R^2 - OM^2|}.$$

*Chứng minh.*

- *Trường hợp 1.* $M$ nằm trong $(O; R)$ (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/418/figures/10-t9-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài T9/414">
  <figcaption>Hình 1</figcaption>
</figure>

Các tam giác $MBC, MC_1 B_1$ đồng dạng (g.g), suy ra $\dfrac{BC}{B_1 C_1} = \dfrac{MB}{MC_1}$. Do đó

$$\dfrac{BC \cdot MA}{B_1 C_1} = \dfrac{MA \cdot MB \cdot MC}{MC \cdot MC_1} = \dfrac{MA \cdot MB \cdot MC}{|R^2 - OM^2|}.$$

Tương tự cho các tỉ số còn lại.

- *Trường hợp 2.* $M$ nằm ngoài $(O; R)$. Tương tự như trường hợp 1. Đề nghị bạn đọc tự giải.

**Bổ đề 2.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ và điểm $M$ không nằm trên $(O)$. $AM, BM, CM$ theo thứ tự lại cắt $(O)$ tại $A_1, B_1, C_1$. Gọi $A_2, B_2, C_2$ theo thứ tự là hình chiếu của $M$ trên $BC, CA, AB$. Khi đó hai tam giác $A_1 B_1 C_1, A_2 B_2 C_2$ đồng dạng (cùng hướng).*

*Chứng minh (h. 2).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/418/figures/10-t9-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài T9/414">
  <figcaption>Hình 2</figcaption>
</figure>

Dễ thấy các bộ bốn điểm $B, M, A_2, C_2$ và $C, M, A_2, B_2$ cùng thuộc một đường tròn (1).

Các đường thẳng $CB_2, CM, BC_2, BM$ theo thứ tự trùng với các đường thẳng $CA, CC_1, BA, BB_1$ (2).

Điểm $A_1$ thuộc các đường tròn ngoại tiếp các tam giác $CAC_1, BAB_1$ (3).

Suy ra

$$(A_2 B_2, A_2 C_2) \equiv (A_2 B_2, A_2 M) + (A_2 M, A_2 C_2) \pmod{\pi}$$

$$\equiv (CB_2, CM) + (BM, BC_2) \pmod{\pi} \quad (\text{theo (1)})$$

$$\equiv (CA, CC_1) + (BB_1, BA) \pmod{\pi} \quad (\text{theo (2)})$$

$$\equiv (A_1 A, A_1 C_1) + (A_1 B_1, A_1 A) \pmod{\pi} \quad (\text{theo (3)})$$

$$\equiv (A_1 B_1, A_1 C_1) \pmod{\pi}.$$

Tương tự $(B_2 C_2, B_2 A_2) \equiv (B_1 C_1, B_1 A_1) \pmod{\pi}$. Vậy các tam giác $A_1 B_1 C_1$ và $A_2 B_2 C_2$ đồng dạng (cùng hướng).

**Bổ đề 3.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ và điểm $M$ không nằm trên $(O)$. $A', B', C'$ theo thứ tự là hình chiếu của $M$ trên $BC, CA, AB$. $r, R'$ theo thứ tự là bán kính đường tròn nội tiếp tam giác $ABC$ và bán kính đường tròn ngoại tiếp tam giác $A'B'C'$. Khi đó $R' \ge r$. Đẳng thức xảy ra khi và chỉ khi $M$ là tâm đường tròn nội tiếp tam giác $ABC$.*

*Chứng minh.* Gọi $O'$ là tâm đường tròn ngoại tiếp tam giác $A'B'C'$, $A'', B'', C''$ theo thứ tự là hình chiếu của $O'$ trên $BC, CA, AB$ (h. 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/418/figures/10-t9-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bài T9/414">
  <figcaption>Hình 3</figcaption>
</figure>

Chú ý rằng $R' = O'A' = O'B' = O'C'$; $O'A' \ge O'A'',\, O'B' \ge O'B'',\, O'C' \ge O'C''$, $S_{ABC} = \dfrac{1}{2}r(BC + CA + AB)$. Ta có

$$\dfrac{1}{2}R'\cdot(BC + CA + AB) \ge S_{O'BC} + S_{O'CA} + S_{O'AB} \ge S_{ABC} = \dfrac{1}{2}r\cdot(BC + CA + AB).$$

Suy ra $R' \ge r$. Đẳng thức xảy ra khi và chỉ khi $M$ là tâm đường tròn nội tiếp tam giác $ABC$.

**Bổ đề 4.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, $r$ là bán kính đường tròn nội tiếp. Điểm $M$ không nằm trên $(O)$. Khi đó*

$$\dfrac{MA \cdot MB \cdot MC}{|R^2 - OM^2|} \ge 2r.$$

*Chứng minh (h. 2).* Chú ý rằng hoặc $\widehat{BAC} = \widehat{B_2 A C_2}$ hoặc $\widehat{BAC} = \pi - \widehat{B_2 A C_2}$, gọi $R_2$ là bán kính đường tròn ngoại tiếp tam giác $A_2 B_2 C_2$. Áp dụng các bổ đề 1, 2, 3 và định lí sin trong tam giác, ta có

$$\dfrac{MA \cdot MB \cdot MC}{|R^2 - OM^2|} = \dfrac{MA \cdot BC}{B_1 C_1} = \dfrac{MA \cdot 2R\sin\widehat{BAC}}{2R\sin\widehat{B_1 A_1 C_1}} = \dfrac{MA \sin\widehat{B_2 A C_2}}{\sin\widehat{B_1 A_1 C_1}} = \dfrac{B_2 C_2}{\sin\widehat{B_2 A_2 C_2}} = 2R_2 \ge 2r.$$

**Bổ đề 5.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ và điểm $M$ không nằm trên $(O)$. $AM, BM, CM$ theo thứ tự lại cắt $(O)$ tại $A_1, B_1, C_1$. Khi đó $M$ là tâm đường tròn nội tiếp tam giác $ABC$ hoặc $M$ là tâm đường tròn bàng tiếp tam giác $ABC$ khi và chỉ khi $M$ là trực tâm $\triangle A_1 B_1 C_1$.*

Bổ đề 5 rất quen thuộc, bạn đọc tự chứng minh. Trở lại bài toán T9/414.

Theo bổ đề 4, ta có $\dfrac{MA \cdot MB \cdot MC}{|R^2 - OM^2|} \ge 2r$ và $\dfrac{MA_1 \cdot MB_1 \cdot MC_1}{|R^2 - OM^2|} \ge 2r_1$. Suy ra

$$|R^2 - OM^2| = \dfrac{|R^2 - OM^2|^3}{|R^2 - OM^2|^2} = \dfrac{MA \cdot MA_1 \cdot MB \cdot MB_1 \cdot MC \cdot MC_1}{|R^2 - OM^2|^2} \ge 4r\cdot r_1.$$

Đẳng thức xảy ra khi và chỉ khi $M$ đồng thời là tâm đường tròn nội tiếp của các tam giác $ABC$ và $A_1 B_1 C_1$. Vậy theo bổ đề 5, đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều và $M$ trùng $O$. $\square$

*Nhận xét.* Bài toán này khó nên không có bạn nào giải đúng. — **NGUYỄN MINH HÀ**

## Bài T10/414

*Cho các số thực dương $a, b$. Tìm hằng số $k$ lớn nhất thỏa mãn bất đẳng thức*

$$\dfrac{k}{a^3 + b^3} + \dfrac{1}{a^3} + \dfrac{1}{b^3} \ge \dfrac{16 + 4k}{(a + b)^3}.$$

**Lời giải.** *(Theo bạn Vương Nhật Quân, 11A1, THPT chuyên ĐH Vinh, Nghệ An và Lê Nhật Thăng, 11 Toán, THPT chuyên Lương Văn Chánh, Phú Yên).*

Ta có

$$\dfrac{k}{a^3 + b^3} + \dfrac{1}{a^3} + \dfrac{1}{b^3} \ge \dfrac{16 + 4k}{(a + b)^3} \Leftrightarrow \dfrac{1}{a^3} + \dfrac{1}{b^3} - \dfrac{4}{a^3 + b^3} \ge \dfrac{4(k+4)}{(a+b)^3} - \dfrac{k+4}{a^3 + b^3}$$

$$\Leftrightarrow \dfrac{(a^3 + b^3)^2 - 4a^3 b^3}{a^3 b^3 (a^3 + b^3)} \ge \dfrac{(k+4)(4(a^3 + b^3) - (a+b)^3)}{(a+b)^3 (a^3 + b^3)}$$

$$\Leftrightarrow \dfrac{(a^3 - b^3)^2}{a^3 b^3} \ge \dfrac{(k+4)(4(a^2 - ab + b^2) - (a^2 + 2ab + b^2))}{(a+b)^2}$$

$$\Leftrightarrow \dfrac{(a^2 + ab + b^2)^2 (a - b)^2}{a^3 b^3} \ge \dfrac{3(k+4)(a - b)^2}{(a + b)^2} \Leftrightarrow k \le \dfrac{(a+b)^2 (a^2 + ab + b^2)^2}{3a^3 b^3} - 4. \tag{1}$$

Với $a > 0,\, t > 0,\, b = ta$, ta được

$$(1) \Leftrightarrow k \le \dfrac{(t+1)^2 (t^2 + t + 1)^2}{3t^3} - 4 \quad \text{với mọi } t > 0.$$

Cho $t \to 1$ suy ra $k \le 8$.

Để chứng minh $k = 8$ là giá trị lớn nhất thỏa mãn đầu bài ta chứng minh với mọi $a > 0, b > 0$ thì

$$\dfrac{8}{a^3 + b^3} + \dfrac{1}{a^3} + \dfrac{1}{b^3} \ge \dfrac{48}{(a + b)^3}. \tag{2}$$

Ta có

$$\dfrac{8}{a^3 + b^3} + \dfrac{1}{a^3} + \dfrac{1}{b^3} = \dfrac{4}{a^3 + b^3} + \dfrac{4}{a^3 + b^3} + \dfrac{a^3 + b^3}{a^3 b^3} \ge 3\sqrt[3]{\dfrac{4^2}{(a^3 + b^3)a^3 b^3}} \quad (\text{theo BĐT Cauchy}). \tag{3}$$

Lại theo BĐT Cauchy cho bốn số dương ta có

$$(a^3 + b^3)a^3 b^3 = (a+b)(a^2 - ab + b^2)ababab \le (a+b)\left(\dfrac{a^2 - ab + b^2 + ab + ab + ab}{4}\right)^4 = (a+b)\dfrac{(a+b)^8}{4^4} = \dfrac{(a+b)^9}{4^4}. \tag{4}$$

Vậy từ (3) và (4) suy ra

$$\dfrac{8}{a^3 + b^3} + \dfrac{1}{a^3} + \dfrac{1}{b^3} \ge 3\sqrt[3]{\dfrac{4^2 \cdot 4^4}{(a+b)^9}} = \dfrac{48}{(a + b)^3}. \quad \square$$

*Nhận xét.* Bài này được nhiều bạn tham gia giải với nhiều cách khác nhau. *(Tuyên dương các bạn có lời giải tốt ở Hà Nội, Bắc Ninh, Hưng Yên, Thái Bình, Nghệ An, Cần Thơ, Đồng Nai.)* — **ĐẶNG HÙNG THẮNG**

## Bài T11/414

*Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn*

$$f(xf(y) + y) + f(xy + x) = f(x + y) + 2xy. \tag{1}$$

**Lời giải.** *(Theo đa số các bạn).*

Thay $x = 1,\, y = \dfrac{1}{2}$ vào (1), ta được $f(a) = 1$, trong đó $a = f\left(\dfrac{1}{2}\right) + \dfrac{1}{2}$.

Tiếp tục thay $y = a$ vào (1), ta thu được

$$f(x + a) + f(xa + x) = f(x + a) + 2ax, \quad \forall x \in \mathbb{R},$$

hay $f(ax + x) = 2ax,\, \forall x \in \mathbb{R}$ (2).

Từ (2) suy ra $a \ne -1$. Thay $x = \dfrac{t}{a + 1}$ vào (2), ta được $f(t) = \dfrac{2at}{a + 1},\, \forall t \in \mathbb{R}$ hay $f(t) = ct,\, c \in \mathbb{R}$.

Tiếp theo, thay biểu thức của $f(t)$ vào (1) ta thu được đẳng thức

$$c^2 xy + cy + cxy + cx = cx + cy + 2xy, \quad \forall x, y \in \mathbb{R}$$

$$\Leftrightarrow (c^2 + c - 2)xy = 0, \quad \forall x, y \in \mathbb{R} \Leftrightarrow c = 1 \text{ hoặc } c = -2.$$

Vậy ta nhận được hai hàm số thỏa mãn điều kiện bài ra là $f(x) = x$ và $f(x) = -2x$. $\square$

*Nhận xét.* *(Tuyên dương các bạn có lời giải tốt ở Hà Nội, Hải Dương, Hưng Yên, Thái Bình, Nghệ An, Quảng Ngãi, Bình Định, Bà Rịa – Vũng Tàu, Quảng Trị, Phú Yên, Cần Thơ.)* — **NGUYỄN VĂN MẬU**

## Bài T12/414

*Với mỗi số nguyên dương $n$, ta xét hàm số $f_n$ trên $\mathbb{R}$ được xác định bởi $f_n(x) = \sum_{i=1}^{2n} x^i + 1$. Chứng minh rằng:*

a) *Hàm số $f_n$ đạt giá trị nhỏ nhất tại một điểm duy nhất với mỗi số $n$ nguyên dương. Kí hiệu điểm đó là $x_n$ và giá trị nhỏ nhất của hàm số $f_n$ là $S_n$, tức là $S_n = f_n(x_n)$.*
b) *$S_n > \dfrac{1}{2}$ với mọi $n \in \mathbb{N}^*$. Hơn nữa $\dfrac{1}{2}$ là hằng số tốt nhất theo nghĩa không tồn tại số thực $a > \dfrac{1}{2}$ sao cho $S_n > a$ với mọi $n \in \mathbb{N}^*$.*
c) *Dãy số $(S_n)$ ($n = 1, 2, \dots$) là dãy giảm và $\lim S_n = \dfrac{1}{2}$.*
d) *$\lim x_n = -1$.*

**Lời giải.** Với mỗi số tự nhiên $n \ge 1$ ta có các nhận xét sau:
- $f_n(x) \ge 1$, với mọi $x \ge 0$.
- $f_n(x) = \sum_{i=1}^{2n} x^i + 1 = \sum_{i=1}^{n} (x^{2i-1} + x^{2i}) + 1 = \sum_{i=1}^{n} x^{2i-1}(1 + x) + 1 \ge 1$, với mọi $x \le -1$.

Do đó để tìm giá trị nhỏ nhất của hàm số $f_n$ ta chỉ cần xét $-1 \le x \le 0$.

a) Với $-1 \le x \le 0$ ta có $f_n(x) = \dfrac{1 - x^{2n+1}}{1 - x}$. Ta có

$$f_n'(x) = \dfrac{2n x^{2n+1} - (2n + 1)x^{2n} + 1}{(1 - x)^2}.$$

Xét hàm số $g_n$ trên đoạn $[-1; 0]$ xác định bởi $g_n(x) = 2nx^{2n+1} - (2n + 1)x^{2n} + 1$.

Ta có $g_n'(x) = (2n + 1)2n x^{2n-1}(x - 1) \ge 0$ với mọi $-1 \le x \le 0$. Suy ra $g_n$ là hàm tăng trên đoạn $[-1; 0]$. Mà $g_n(0) = 1$ và $g_n(-1) = -4n < 0$, nên phương trình $g_n(x) = 0$ có đúng một nghiệm $x_n$ trên đoạn $[-1; 0]$.

Từ đó suy ra $f_n'(x) \le 0$ với $-1 \le x \le x_n$ và $f_n'(x) \ge 0$ với $x_n \le x \le 0$. Lập bảng biến thiên của hàm số $f_n$, suy ra trên đoạn $[-1; 0]$ hàm số $f_n$ đạt giá trị nhỏ nhất tại một điểm duy nhất là $x_n \in [-1; 0]$.

b) Ta có $S_n = f_n(x_n) = \dfrac{1 - x_n^{2n+1}}{1 - x_n} > \dfrac{1}{1 - x_n} \ge \dfrac{1}{2}$ với mọi $n \ge 1$ (vì $-1 \le x_n < 0$).

Giả sử tồn tại số thực $a$ sao cho $S_n > a$ với mọi $n \ge 1$. Khi đó ta có $f_n(x) = \dfrac{1 - x^{2n+1}}{1 - x} > a$ với mọi $-1 \le x \le 0$ và $n \ge 1$. Cố định $x_0 \in (-1; 0]$, theo trên ta có $\dfrac{1 - x_0^{2n+1}}{1 - x_0} > a$ với mọi $n \ge 1$. Cho $n \to +\infty$ ta nhận được đánh giá $\dfrac{1}{1 - x_0} \ge a$. Chú ý rằng bất đẳng thức này đúng với mọi $x_0 \in (-1; 0]$ nên cho $x_0 \to (-1)^+$ ta có $\dfrac{1}{2} \ge a$. Vậy $\dfrac{1}{2}$ là hằng số tốt nhất theo nghĩa không tồn tại số thực $a > \dfrac{1}{2}$ sao cho $S_n > a$ với mọi $n \ge 1$.

c) Với mọi $-1 \le x \le 0$, ta có

$$f_{n+1}(x) = (x^{2n+2} + x^{2n+1}) + f_n(x) = x^{2n+1}(x + 1) + f_n(x) \le f_n(x).$$

Suy ra $S_{n+1} = f_{n+1}(x_{n+1}) \le f_{n+1}(x_n) \le f_n(x_n) = S_n$ với mọi $n \ge 1$. Do đó $(S_n)$ ($n = 1, 2, \dots$) là dãy giảm. Do dãy bị chặn dưới bởi $\dfrac{1}{2}$ nên tồn tại $\lim_{n \to +\infty} S_n = S_0 \ge \dfrac{1}{2}$. Vì $(S_n)$ là dãy giảm và $\lim_{n \to +\infty} S_n = S_0$ nên $S_n \ge S_0$ với mọi $n \ge 1$. Chứng minh tương tự câu b) ta nhận được $S_0 \le \dfrac{1}{2}$. Từ đó suy ra $S_0 = \dfrac{1}{2}$. Vậy $\lim_{n \to +\infty} S_n = \dfrac{1}{2}$.

d) Với mọi số thực $x$, ta có $f_{n+1}(x) = f_n(x)x^2 + x + 1$. Ta có

$$S_{n+1} = f_{n+1}(x_{n+1}) = f_n(x_{n+1})x_{n+1}^2 + x_{n+1} + 1. \tag{1}$$

Vì $f_n(x_{n+1}) \ge f_n(x_n) = S_n > \dfrac{1}{2}$ nên từ (1) ta suy ra

$$S_{n+1} > \dfrac{1}{2}x_{n+1}^2 + x_{n+1} + 1 = \dfrac{1}{2}(x_{n+1} + 1)^2 + \dfrac{1}{2},$$

hay $S_{n+1} - \dfrac{1}{2} > \dfrac{1}{2}(x_{n+1} + 1)^2 \ge 0$. Cho $n \to +\infty$ với chú ý $\lim_{n \to +\infty} S_n = \dfrac{1}{2}$ ta nhận được $\lim_{n \to +\infty} x_n = -1$. $\square$

*Nhận xét.* *(Tuyên dương các bạn có lời giải tốt ở Bắc Ninh, Thái Bình, Nghệ An.)* — **THTT**

## Bài L1/414

*Một vật đang chuyển động trên mặt sàn nằm ngang với vận tốc $\vec{v}_0$ thì đi lên một mặt phẳng nghiêng nhẵn tạo với phương ngang một góc $\alpha$ ($\alpha < 45^\circ$) như hình vẽ. Sau khi rời mặt phẳng nghiêng, vật rơi xuống sàn cách chân mặt phẳng nghiêng $A$ một đoạn $l$. Hỏi chiều dài của mặt phẳng nghiêng phải bằng bao nhiêu để khoảng cách $l$ đạt cực đại? Giá trị cực đại đó bằng bao nhiêu? Bỏ qua sự mất mát động năng ở chân mặt phẳng nghiêng và sức cản không khí.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/418/figures/10-l1-hinh-1.svg' | relative_url }}" alt="Hình đề bài — Bài L1/414">
</figure>

**Lời giải.** Chọn hệ trục tọa độ như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/418/figures/10-l1-hinh-2.svg' | relative_url }}" alt="Hình lời giải — Bài L1/414">
</figure>

Gọi $L$ là chiều dài mặt phẳng nghiêng, $v$ là vận tốc của vật khi rời mặt phẳng nghiêng. Áp dụng định luật bảo toàn cơ năng ta có

$$\dfrac{mv_0^2}{2} = \dfrac{mv^2}{2} + mgL\sin\alpha \Rightarrow v^2 = v_0^2 - 2gL\sin\alpha. \tag{1}$$

Chọn gốc thời gian $t = 0$ khi vật rời mặt phẳng nghiêng. Phương trình chuyển động của vật theo các trục tọa độ:

$$x = L\cos\alpha + v\cos\alpha \cdot t \tag{2}$$

$$y = L\sin\alpha + v\sin\alpha \cdot t - \dfrac{gt^2}{2}. \tag{3}$$

Khi vật rơi chạm sàn thì $x = l$ và $y = 0$ nên từ (2) và (3) khử $t$ ta được phương trình

$$L\sin\alpha + \tan\alpha(l - L\cos\alpha) = \dfrac{g(l - L\cos\alpha)^2}{2v^2\cos^2\alpha}. \tag{4}$$

Thay (1) vào (4) và biến đổi ta được

$$g(L\cos\alpha)^2 - 2gl\cos 2\alpha \cdot (L\cos\alpha) + gl^2 - lv_0^2\sin 2\alpha = 0. \tag{5}$$

Do góc $\alpha$ cố định nên ta coi PT (5) là PT bậc 2 mà ẩn số là $L\cos\alpha$. Để tồn tại khoảng cách $l$ cực đại thì PT (5) phải có nghiệm, tức là

$$\Delta' \ge 0 \Leftrightarrow g^2 l^2 \cos^2 2\alpha - g(gl^2 - lv_0^2\sin 2\alpha) \ge 0 \Leftrightarrow gl\sin^2 2\alpha \le v_0^2\sin 2\alpha. \tag{6}$$

Do $\alpha < 45^\circ$ nên từ (6) suy ra $l \le \dfrac{v_0^2}{g\sin 2\alpha}$.

Vậy $l_{\max} = \dfrac{v_0^2}{g\sin 2\alpha}$ xảy ra khi $\Delta' = 0$, khi ấy $L = \dfrac{v_0^2\cot 2\alpha}{g\cos\alpha}$. $\square$

*Nhận xét.* *(Tuyên dương các bạn có lời giải tốt ở Hà Nam, Nghệ An, Phú Thọ, Thanh Hóa.)* — **NGUYỄN XUÂN QUANG**

## Bài L2/414

*Cho đoạn mạch $R, L, C$ nối tiếp, trong đó điện dung $C$ của tụ điện thay đổi được. Điện áp giữa hai đầu đoạn mạch là $u = 200\sqrt{2}\cos(100\pi t)\text{ V}$. Khi $C = C_1 = \dfrac{10^{-4}}{4\pi}\text{ F}$ và $C = C_2 = 2C_1$ thì mạch điện có cùng công suất $P = 200\text{W}$.*

a) *Xác định $L, R$ và hệ số công suất $\cos\varphi$ của mạch điện.*
b) *Viết biểu thức của cường độ dòng điện ứng với các giá trị của $C_1$ và $C_2$.*
c) *Với giá trị $C$ bằng bao nhiêu thì $U_C$ đạt cực đại? Tính $U_{C\max}$.*

**Lời giải.**

a) Ta có

$$Z_{C_1} = \dfrac{1}{C_1\omega} = \dfrac{1}{\dfrac{10^{-4}}{4\pi}\cdot 100\pi} = 400\,(\Omega); \qquad Z_{C_2} = \dfrac{1}{C_2\omega} = \dfrac{1}{2C_1\omega} = 200\,(\Omega).$$

Vì $R$ không đổi và theo giả thiết khi $C = C_2 = 2C_1$ thì $P_1 = P_2$, nên ta suy ra $I_1 = I_2$. Do đó $Z_1 = Z_2$ hay $\sqrt{R^2 + (Z_L - Z_{C_1})^2} = \sqrt{R^2 + (Z_L - Z_{C_2})^2}$.

Từ đây ta tìm được $Z_L = \dfrac{Z_{C_1} + Z_{C_2}}{2} = 300\,(\Omega)$, $Z_L = L\omega \Rightarrow L = \dfrac{Z_L}{\omega} = \dfrac{300}{100\pi} \approx 0,96\,(\text{H})$.

Từ công thức $P = RI^2 = \dfrac{RU^2}{R^2 + (Z_L - Z_C)^2}$, ta có

$$P = \dfrac{200^2 R}{R^2 + 100^2} = 200\,(\text{W}), \quad \text{suy ra } R = 100\,(\Omega).$$

Hệ số công suất $\cos\varphi = \dfrac{R}{Z} = \dfrac{\sqrt{2}}{2}$.

b)
- Khi $C = C_1 \Rightarrow Z_{C_1} = 400\,(\Omega)$: $I_1 = \sqrt{\dfrac{P}{R}} = \sqrt{\dfrac{200}{100}} = \sqrt{2}\,(\text{A})$, $\tan\varphi_1 = \dfrac{Z_L - Z_{C_1}}{R} = \dfrac{300 - 400}{100} = -1$, suy ra $\varphi_1 = -\dfrac{\pi}{4}$. Biểu thức của cường độ dòng điện:

$$i_1 = 2\cos\left(100\pi t + \dfrac{\pi}{4}\right)\,(\text{A}).$$

- Khi $C = C_2 = 2C_1 \Rightarrow Z_{C_2} = 200\,(\Omega)$: $I_2 = I_1 = \sqrt{2}\,\text{A}$, $\tan\varphi_2 = 1 \Rightarrow \varphi_2 = \dfrac{\pi}{4}$. Biểu thức của cường độ dòng điện:

$$i_2 = 2\cos\left(100\pi t - \dfrac{\pi}{4}\right)\,(\text{A}).$$

c) $U_C$ cực đại khi

$$Z_C = \dfrac{R^2 + Z_L^2}{Z_L} = \dfrac{100^2 + 300^2}{300} = \dfrac{1000}{3}\,(\Omega).$$

Suy ra $C = \dfrac{1}{Z_C\omega} \approx 9,6\,(\mu\text{F})$;

$$U_{C\max} = \dfrac{U\sqrt{R^2 + Z_L^2}}{R} = 200\sqrt{10} \approx 632,5\,(\text{V}). \quad \square$$

*Nhận xét.* *(Tuyên dương các bạn có lời giải tốt ở Nghệ An, Thanh Hóa, Thái Nguyên, Phú Thọ, Hà Nam, Đồng Tháp, Thái Bình, Bắc Ninh, Cần Thơ, Bắc Giang, Nam Định.)* — **NGUYỄN VĂN THUẬN**
