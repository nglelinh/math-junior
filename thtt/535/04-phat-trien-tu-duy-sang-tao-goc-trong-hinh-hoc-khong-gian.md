---
layout: thtt_article
title: "Góp phần phát triển tư duy sáng tạo cho học sinh thông qua khai thác bài toán về góc trong hình học không gian"
slug: "04-phat-trien-tu-duy-sang-tao-goc-trong-hinh-hoc-khong-gian"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Văn Hậu – Trần Đình Hoàng (GV THPT Nguyễn Trường Tộ, Hưng Nguyên, Nghệ An)"
issue: 535
month: 1
year: 2022
magazine_pages: "14–20"
pages: "14–20"
lang: vi
permalink: /thtt/535/04-phat-trien-tu-duy-sang-tao-goc-trong-hinh-hoc-khong-gian/
---

Hiện nay dạy học không chỉ dừng lại ở việc truyền thụ kiến thức mà còn phát triển toàn diện và phát huy tốt nhất tiềm năng, khả năng sáng tạo của mỗi cá nhân, tức là cần hình thành cho người học năng lực sáng tạo. Do đó việc phát triển "tính mềm dẻo", "tính nhuần nhuyễn" — một trong những đặc trưng cốt lõi của tư duy sáng tạo — là việc làm quan trọng góp phần phát triển tư duy sáng tạo qua đó phát triển năng lực sáng tạo cho các em.

Hình học không gian nói chung và bài toán về góc trong hình học không gian nói riêng là phần kiến thức có nhiều tiềm năng trong việc phát triển tư duy sáng tạo cho học sinh. Chúng ta khai thác một số bài toán về góc trong không gian như sau.

## 1. Khai thác kết quả của bài toán

**Bài toán 1.** *Cho hình thoi $ABCD$ có $\widehat{BAD} = 60^\circ,\, AB = 2a$. Gọi $H$ là trung điểm $AB$. Trên đường thẳng $d$ vuông góc với mặt phẳng $(ABCD)$ tại $H$ lấy điểm $S$ thay đổi khác $H$, đặt $x = SH\ (x > 0)$, gọi $\varphi$ là góc giữa $SC$ và $(SAD)$. Tính $\sin\varphi$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/535/figures/fig-04-1.svg' | relative_url }}" alt="Hình vẽ Bài toán 1: Hình chóp S.ABCD có đáy là hình thoi và góc giữa SC với mặt phẳng (SAD)">
</figure>

Kẻ $HM$ vuông góc với $AD$; $N$ là hình chiếu vuông góc của $H$ trên $SM$. Khi đó ta có $HN \perp (SAD)$. Suy ra $d(H, (SAD)) = HN$.

Mà $BC \parallel AD$ suy ra:
$$d(C, (SAD)) = d(B, (SAD)) = 2d(H, (SAD)).$$

Tam giác $SHM$ vuông tại $H$ và $HN$ là đường cao nên
$$HN = \frac{SH \cdot HM}{SM} = \frac{\sqrt{3}ax}{\sqrt{3a^2 + 4x^2}} \Rightarrow d(C, (SAD)) = \frac{2\sqrt{3}ax}{\sqrt{3a^2 + 4x^2}}.$$

Gọi $K = HM \cap BC$. Khi đó ta có tam giác $HKC$ vuông tại $K$ nên
$$CH^2 = CK^2 + KH^2 = \frac{25a^2}{4} + \frac{3a^2}{4} = 7a^2.$$

Tam giác $SHC$ vuông tại $H$ nên $SC = \sqrt{SH^2 + CH^2} = \sqrt{x^2 + 7a^2}$.
$$\sin\varphi = \frac{d(C, (SAD))}{SC} = \frac{2\sqrt{3}ax}{\sqrt{(4x^2 + 3a^2)(x^2 + 7a^2)}} = \frac{2\sqrt{3}ax}{\sqrt{4x^4 + 21a^4 + 31a^2 x^2}}.$$

*Nhận xét.* Từ kết quả bài toán trên, GV có thể hướng dẫn HS khai thác để tạo ra các kết quả khác bằng cách áp dụng bất đẳng thức Cauchy như sau:

Do $\sin\varphi = \dfrac{2\sqrt{3}ax}{\sqrt{4x^4 + 21a^4 + 31a^2 x^2}} \Rightarrow \sin\varphi \le \dfrac{2\sqrt{3}ax}{\sqrt{4\sqrt{21}a^2 x^2 + 31a^2 x^2}} \Rightarrow \sin\varphi \le \sqrt{\dfrac{12}{4\sqrt{21} + 31}}$.

Dấu đẳng thức xảy ra khi $x = \sqrt[4]{\dfrac{21}{4}}a$. Vậy $\varphi$ lớn nhất $\Leftrightarrow \sin\varphi$ lớn nhất $\Leftrightarrow SH = \sqrt[4]{\dfrac{21}{4}}a$.

Do đó ta có bài toán mới như sau:

**Bài toán 1.1.** *Cho hình thoi $ABCD$ có $\widehat{BAD} = 60^\circ,\, AB = 2a$. Gọi $H$ là trung điểm $AB$. Trên đường thẳng $d$ vuông góc với mặt phẳng $(ABCD)$ tại $H$ lấy điểm $S$ thay đổi khác $H$.*
a) *Tính theo $a$ độ dài của $SH$ để góc giữa $SC$ và $(SAD)$ có số đo lớn nhất.* (Đây chính là đề thi HSG lớp 11 tỉnh Nghệ An năm học 2015–2016).
b) *Tính thể tích của khối chóp $S.ABCD$ khi góc giữa $SC$ và $(SAD)$ có số đo lớn nhất.*

*ĐS:* a) $SH = \sqrt[4]{\dfrac{21}{4}}a$; b) $V_{S.ABCD} = \dfrac{2}{3}a^3\sqrt[4]{\dfrac{189}{4}}$.

**Bài toán 2.** *Cho hình chóp tam giác $S.ABC$ có $SA = a,\, BC = b$. Gọi $V, d$ lần lượt là thể tích của khối chóp $S.ABC$ và khoảng cách giữa $SA$ và $BC$. Gọi $\varphi$ là góc giữa $SA$ và $BC$. Tính $\sin\varphi$ theo $V, a, b$ và $d$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/535/figures/fig-04-2.svg' | relative_url }}" alt="Hình vẽ Bài toán 2: Hình chóp tam giác S.ABC và hình bình hành SABD">
</figure>

Dựng hình bình hành $SABD$. Khi đó góc giữa $SA$ và $BC$ bằng hoặc bù với góc $\widehat{DBC}$.

Vì $SD \parallel AB$ nên $V_{S.ABC} = V_{D.ABC} = V_{A.BCD}$. Do đó ta có: $V = V_{A.BCD}$.

Mà $d(SA, BC) = d(A, (BCD)) = d$;
$$S_{\triangle BCD} = \frac{1}{2}BD \cdot BC \sin\varphi = \frac{1}{2}SA \cdot BC \sin\varphi = \frac{1}{2}a \cdot b \cdot \sin\varphi$$
suy ra:
$$V = V_{A.BCD} = \frac{1}{3}d(A, (BCD)) \cdot S_{\triangle BCD} = \frac{1}{6}a \cdot b \cdot d \sin\varphi.$$

Do đó: $\sin\varphi = \dfrac{6V}{a \cdot b \cdot d}$.

*Nhận xét.* Từ kết quả của bài toán ta thấy có một hệ thức liên hệ giữa các đại lượng rất đẹp là $\sin\varphi = \dfrac{6V}{a \cdot b \cdot d}$ hay $V = \dfrac{1}{6}a \cdot b \cdot d \sin\varphi$. Do đó chúng ta có thể khai thác kết quả này theo các hướng sau:

- *Thứ nhất, với một tứ diện đều cạnh $a$:*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/535/figures/fig-04-3.svg' | relative_url }}" alt="Hình vẽ tứ diện đều S.ABC cạnh a với đoạn vuông góc chung EF">
</figure>

Ta dễ dàng tính được $d = \dfrac{a\sqrt{2}}{2}$. Góc giữa $SA$ và $BC$ bằng $90^\circ$. Do đó $V = \dfrac{1}{6}a \cdot a \cdot \dfrac{a\sqrt{2}}{2}\sin 90^\circ = \dfrac{a^3\sqrt{2}}{12}$. Thể tích cho tứ diện đều cạnh $a$ là: $V = \dfrac{a^3\sqrt{2}}{12}$.

- *Thứ hai, với tứ diện gần đều* với kích thước $SA = BC = a,\, SB = AC = c,\, SC = AB = b$, gọi $E, F$ lần lượt là trung điểm của $SA, BC$. Khi đó $EF \perp SA$ và $EF \perp BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/535/figures/fig-04-4.svg' | relative_url }}" alt="Hình vẽ tứ diện gần đều S.ABC có các cặp cạnh đối bằng a, b, c">
</figure>

Ta tính $d = EF$:
$$EF^2 = SF^2 - SE^2 = \frac{SC^2 + SB^2}{2} - \frac{BC^2}{4} - \frac{SA^2}{4} = \frac{b^2 + c^2 - a^2}{2} \Rightarrow d = \sqrt{\frac{b^2 + c^2 - a^2}{2}}.$$

Tính $\sin\varphi$. Ta có:
$$\overrightarrow{SA} \cdot \overrightarrow{BC} = \overrightarrow{SA} \cdot (\overrightarrow{SC} - \overrightarrow{SB}) = \overrightarrow{SA} \cdot \overrightarrow{SC} - \overrightarrow{SA} \cdot \overrightarrow{SB} = \frac{SA^2 + SC^2 - AC^2}{2} - \frac{SA^2 + SB^2 - AB^2}{2} = \frac{b^2 - c^2}{2}.$$

Do đó:
$$\cos\varphi = \frac{|\overrightarrow{SA} \cdot \overrightarrow{BC}|}{SA \cdot BC} = \frac{|b^2 - c^2|}{a^2} \Rightarrow \sin\varphi = \sqrt{1 - \cos^2\varphi} = \sqrt{1 - \left(\frac{b^2 - c^2}{a^2}\right)^2} = \frac{\sqrt{(a^2 + b^2 - c^2)(a^2 + c^2 - b^2)}}{a^2}.$$

Do đó
$$V = \frac{1}{6}a \cdot a \cdot \sqrt{\frac{b^2 + c^2 - a^2}{2}} \cdot \frac{\sqrt{(a^2 + b^2 - c^2)(a^2 + c^2 - b^2)}}{a^2} = \frac{\sqrt{2}}{12}\sqrt{(a^2 + b^2 - c^2)(a^2 + c^2 - b^2)(b^2 + c^2 - a^2)}.$$

Như vậy tứ diện gần đều có các cặp cạnh đối diện lần lượt là $a, b$ và $c$ có thể tích bằng
$$V = \frac{\sqrt{2}}{12}\sqrt{(a^2 + b^2 - c^2)(a^2 + c^2 - b^2)(b^2 + c^2 - a^2)}.$$

Dễ thấy rằng $V \le \dfrac{\sqrt{6}(a^2 + b^2 + c^2)\sqrt{a^2 + b^2 + c^2}}{108}$. Do đó nếu $a^2 + b^2 + c^2 = P = \text{const}$ thì $\max V = \dfrac{P\sqrt{6P}}{108}$.

- *Thứ ba,* ta có các bài toán tìm yếu tố về góc, khoảng cách, thể tích... khi áp dụng công thức $V = \dfrac{1}{6}a \cdot b \cdot d \sin\varphi$.

**Bài toán 3.** *Cho hình chóp tam giác $S.ABC$. Biết diện tích của hai tam giác $\triangle SAB$ và $\triangle ABC$ là $S_{\triangle SAB} = a^2$ và $S_{\triangle ABC} = 6a^2$, $AB = 4a$. Thể tích của khối chóp $S.ABC$ bằng $\dfrac{a^3\sqrt{3}}{2}$. Gọi $\varphi$ là góc giữa hai mặt phẳng $(SAB)$ và $(ABC)$. Tính $\sin\varphi$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/535/figures/fig-04-5.svg' | relative_url }}" alt="Hình vẽ Bài toán 3: Hình chóp S.ABC với đường cao SH và góc nhị diện phi = SIH">
</figure>

Vẽ $SH$ là đường cao của hình chóp $S.ABC$. Trong mặt phẳng $(ABC)$ kẻ $HI \perp AB,\, I \in AB$. Suy ra góc giữa hai mặt phẳng $(SAB)$ và $(ABC)$ là $\varphi = \widehat{SIH}$.

Vì $V_{S.ABC} = \dfrac{1}{3}SH \cdot S_{\triangle ABC} = \dfrac{1}{3}SH \cdot 6a^2 = \dfrac{a^3\sqrt{3}}{2} \Rightarrow SH = \dfrac{a\sqrt{3}}{4}$. Do diện tích của tam giác $\triangle SAB$ là $S_{\triangle SAB} = a^2$ và $AB = 4a$, suy ra:
$$SI = \frac{2S_{\triangle SAB}}{AB} = \frac{2a^2}{4a} = \frac{a}{2}.$$

Trong tam giác vuông $SHI$, ta có:
$$\sin\varphi = \frac{SH}{SI} = \frac{a\sqrt{3}}{4} : \frac{a}{2} = \frac{\sqrt{3}}{2} \Rightarrow \varphi = 60^\circ.$$

*Nhận xét.* Trong bài toán nói trên ta cho: Thể tích của khối chóp $S.ABC$ là $V$. Diện tích của hai tam giác $\triangle SAB$ và $\triangle ABC$ lần lượt là $S_1$ và $S_2$. Độ dài cạnh $AB = d$. Khi đó ta có bài toán như sau:

**Bài toán 3.1.** *Cho hình chóp tam giác $S.ABC$. Biết diện tích của hai tam giác $\triangle SAB$ và $\triangle ABC$ lần lượt là $S_1$ và $S_2$, cạnh $AB = d$, thể tích của khối chóp $S.ABC$ bằng $V$. Gọi $\varphi$ là góc giữa hai mặt phẳng $(SAB)$ và $(ABC)$. Tính $\sin\varphi$.*

**Lời giải.** Vẽ $SH$ là đường cao của hình chóp $S.ABC$. Trong mặt phẳng $(ABC)$ kẻ $HI \perp AB,\, I \in AB$. Suy ra góc giữa hai mặt phẳng $(SAB)$ và $(ABC)$ là $\varphi = \widehat{SIH}$.

Vì $V_{S.ABC} = \dfrac{1}{3}SH \cdot S_{\triangle ABC} = \dfrac{1}{3}SH \cdot S_2 = V \Rightarrow SH = \dfrac{3V}{S_2}$. Do diện tích của tam giác $\triangle SAB$ là $S_{\triangle SAB} = S_1$ và $AB = d$, suy ra: $SI = \dfrac{2S_{\triangle SAB}}{AB} = \dfrac{2S_1}{d}$.

Trong tam giác vuông $SHI$ ta có:
$$\sin\varphi = \frac{SH}{SI} = \frac{3V}{S_2} : \frac{2S_1}{d} = \frac{3V \cdot d}{2S_1 \cdot S_2}.$$

Vậy ta có: $\sin\varphi = \dfrac{3V \cdot d}{2S_1 \cdot S_2}$.

Áp dụng kết quả của bài toán 3.1 ta giải nhanh được các bài toán như sau:

Xét hình chóp tam giác có hai mặt có diện tích là $S_1, S_2$ và cạnh chung $d$. Khi đó:
1) Góc $\varphi$ giữa hai mặt $S_1, S_2$ được tính theo công thức: $\sin\varphi = \dfrac{3V \cdot d}{2S_1 \cdot S_2}$.
2) Thể tích của hình chóp là: $V = \dfrac{2S_1 \cdot S_2 \sin\varphi}{3 \cdot d}$.
3) Cạnh chung $d$ giữa hai mặt $S_1, S_2$ được tính theo công thức: $d = \dfrac{2S_1 \cdot S_2 \sin\varphi}{3 \cdot V}$.
4) Khoảng cách $h$ từ đỉnh đến mặt đáy là: $h = \dfrac{3 \cdot V}{S_{\text{đáy}}}$.

## 2. Giải bài toán bằng nhiều cách khác nhau

Dựa vào những đặc điểm của bài toán mà từ đó GV gợi ý cho HS lựa chọn các phương pháp và công cụ tương ứng với đặc điểm đó để giải bài toán. Việc rèn luyện cho HS giải một bài toán bằng nhiều cách khác nhau sẽ phát triển tính nhuần nhuyễn, tính linh hoạt cho các em.

**Bài toán 4.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $1$. Gọi $H$ là trung điểm $AB$, $SH = 1$ và $SH \perp (ABCD)$. Tính $\varphi$ là góc giữa $(SAC)$ và $(SBC)$.*

**Lời giải.**

**Cách 1.** *Giáo viên hướng dẫn học sinh sử dụng định nghĩa góc giữa hai mặt phẳng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/535/figures/fig-04-6.svg' | relative_url }}" alt="Hình vẽ Bài toán 4 Cách 1: Góc AME giữa hai mặt phẳng (SAC) và (SBC)">
</figure>

Kẻ $AE \perp SB\ (E \in SB)$, vì $BC \perp (SAB)$ suy ra: $AE \perp BC \Rightarrow AE \perp (SBC)$.

Kẻ $AM \perp SC\ (M \in SC)$, suy ra: $\widehat{((SAC), (SBC))} = \widehat{AME}$.

- Tính $AE$: Ta có $S_{\triangle SAB} = \dfrac{1}{2}SH \cdot AB = \dfrac{1}{2}$. Ta có: $SA^2 = SB^2 = SH^2 + BH^2 = 1^2 + \left(\dfrac{1}{2}\right)^2 = \dfrac{5}{4}$. Suy ra $SA = SB = \dfrac{\sqrt{5}}{2}$. Do đó $AE = \dfrac{2S_{\triangle SAB}}{SB} = \dfrac{2\sqrt{5}}{5}$.
- Tính $AM$: Ta có: $SA = \dfrac{\sqrt{5}}{2},\, AC = \sqrt{2}$, $HC = \sqrt{BH^2 + BC^2} = \dfrac{\sqrt{5}}{2},\, SC = \sqrt{SH^2 + HC^2} = \dfrac{3}{2}$. Suy ra theo công thức Héron có: $S_{\triangle SAC} = \dfrac{3}{4}$. Do đó $AM = \dfrac{2S_{\triangle SAC}}{SC} = \dfrac{3}{2} \cdot \dfrac{2}{3} = 1$.

Suy ra: $\sin\varphi = \dfrac{AE}{AM} = \dfrac{2\sqrt{5}}{5} \cdot 1 = \dfrac{2\sqrt{5}}{5} \Rightarrow \varphi = \arcsin\left(\dfrac{2\sqrt{5}}{5}\right)$.

**Cách 2.** *Giáo viên gợi ý cho học sinh sử dụng công thức hình chiếu.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/535/figures/fig-04-7.svg' | relative_url }}" alt="Hình vẽ Bài toán 4 Cách 2: Công thức hình chiếu với HK vuông góc SB">
</figure>

Kẻ $HK \perp SB\ (K \in SB) \Rightarrow HK \perp (SBC)$.

Ta có: $SA^2 = SB^2 = SH^2 + BH^2 = 1^2 + \left(\dfrac{1}{2}\right)^2 = \dfrac{5}{4}$. Suy ra $SA = SB = \dfrac{\sqrt{5}}{2}$.

Ta có $\triangle SKH$ đồng dạng với $\triangle SHB \Rightarrow \dfrac{SK}{SH} = \dfrac{SH}{SB} \Rightarrow \dfrac{SK}{SB} = \dfrac{SH^2}{SB^2} = \dfrac{4}{5}$.

Kẻ $AE \parallel HK\ (E \in SB) \Rightarrow AE \perp (SBC)$.

Suy ra $\cos\varphi = \dfrac{S_{\triangle SEC}}{S_{\triangle SAC}} = \dfrac{3}{5} \cdot \dfrac{S_{\triangle SBC}}{S_{\triangle SAC}}\ (*)$. Ta có: $S_{\triangle SBC} = \dfrac{1}{2}SB \cdot BC = \dfrac{\sqrt{5}}{4}$. Theo kết quả của cách 1 ta có $S_{\triangle SAC} = \dfrac{3}{4}$.

Từ đó ta có:
$$(*) \Leftrightarrow \cos\varphi = \frac{3}{5} \cdot \frac{S_{\triangle SBC}}{S_{\triangle SAC}} = \frac{3}{5}\left(\frac{\sqrt{5}}{4}\right) : \left(\frac{3}{4}\right) = \frac{\sqrt{5}}{5}.$$

Vậy $\varphi = \arccos\dfrac{\sqrt{5}}{5}$.

**Cách 3.** *Giáo viên gợi ý cho học sinh sử dụng khoảng cách:* $\sin\varphi = \dfrac{d(B, (SAC))}{BJ}$ với $BJ \perp SC$ tại $J$. Ở đây sử dụng lại các độ dài đoạn thẳng đã tính ở Cách 2.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/535/figures/fig-04-8.svg' | relative_url }}" alt="Hình vẽ Bài toán 4 Cách 3: Tính góc qua khoảng cách từ B đến (SAC)">
</figure>

Dựng: $HE \perp AC\ (E \in AC)$, $HF \perp SE\ (F \in SE)$. Gọi $I, J$ lần lượt là hình chiếu vuông góc của $B$ trên $(SAC)$ và $SC$. Khi đó: $\widehat{((SAC), (SBC))} = \widehat{(IJ, BJ)} = \widehat{BJI}$.

Ta có $\dfrac{1}{BJ^2} = \dfrac{1}{SB^2} + \dfrac{1}{BC^2} = \dfrac{4}{5} + 1 = \dfrac{9}{5} \Rightarrow BJ = \dfrac{\sqrt{5}}{3}$.

Ta có $BI = d(B, (SAC)) = 2d(H, (SAC)) = 2HF = \dfrac{2SH \cdot HE}{\sqrt{SH^2 + HE^2}} = 2 \cdot \dfrac{\sqrt{2}}{4} \cdot \dfrac{2\sqrt{2}}{3} = \dfrac{2}{3}$.

Suy ra $\sin\varphi = \dfrac{BI}{BJ} = \dfrac{2}{3} \cdot \dfrac{3}{\sqrt{5}} = \dfrac{2\sqrt{5}}{5} \Rightarrow \varphi = \arcsin\left(\dfrac{2\sqrt{5}}{5}\right)$.

**Cách 4.** *Giáo viên gợi ý cho học sinh sử dụng công thức thể tích (kết quả của Bài toán 3.1).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/535/figures/fig-04-9.svg' | relative_url }}" alt="Hình vẽ Bài toán 4 Cách 4: Hình chóp S.ABCD dùng công thức thể tích">
</figure>

Ta có $\sin\varphi = \dfrac{3V_{S.ABC} \cdot SC}{2S_{\triangle SAC} S_{\triangle SBC}}\ (*)$.

$V_{S.ABC} = \dfrac{1}{3}SH \cdot S_{\triangle ABC} = \dfrac{1}{6}$. $S_{\triangle SBC} = \dfrac{1}{2}SB \cdot BC = \dfrac{1}{2} \cdot \dfrac{\sqrt{5}}{2} \cdot 1 = \dfrac{\sqrt{5}}{4}$. Theo kết quả của cách 1 ta có $S_{\triangle SAC} = \dfrac{3}{4}$.

Từ $(*)$ suy ra: $\sin\varphi = \dfrac{3}{2} \cdot \dfrac{1}{6} \cdot \dfrac{3}{2} \cdot \dfrac{4}{3} \cdot \dfrac{4}{\sqrt{5}} = \dfrac{2\sqrt{5}}{5} \Rightarrow \varphi = \arcsin\left(\dfrac{2\sqrt{5}}{5}\right)$.

**Cách 5.** *Xem góc giữa hai mặt phẳng là góc giữa hai đường thẳng lần lượt vuông góc với hai mặt phẳng đó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/535/figures/fig-04-10.svg' | relative_url }}" alt="Hình vẽ Bài toán 4 Cách 5: Phương pháp vectơ tính góc giữa AE và HN">
</figure>

Kẻ $AE \perp SB\ (E \in SB)$, $HN \perp SM\ (N \in SM)$ suy ra $AE \perp (SBC),\, HN \perp (SAC)$. Do đó: $\widehat{((SAC), (SBC))} = \widehat{(AE, HN)} = \varphi$.

Theo cách giải 1 ta có: $AE = \dfrac{2\sqrt{5}}{5},\, HN = \dfrac{1}{3}$. Với kết quả đó ta tính được $\dfrac{ES}{EB} = \dfrac{3}{2},\, \dfrac{NS}{NM} = 8$.

Do đó ta có:
$$\overrightarrow{AE} = \frac{\overrightarrow{AS} + \dfrac{3}{2}\overrightarrow{AB}}{1 + \dfrac{3}{2}} = \frac{2\overrightarrow{AS} + 3\overrightarrow{AB}}{5};\qquad \overrightarrow{HN} = \overrightarrow{HA} + \overrightarrow{AN} = -\frac{1}{2}\overrightarrow{AB} + \frac{\overrightarrow{AS} + 8\overrightarrow{AM}}{9};$$
$$\overrightarrow{AE} \cdot \overrightarrow{HN} = \left(-\frac{1}{2}\overrightarrow{AB} + \frac{\overrightarrow{AS} + 8\overrightarrow{AM}}{9}\right)\left(\frac{2\overrightarrow{AS} + 3\overrightarrow{AB}}{5}\right) = \left(\frac{-9\overrightarrow{AB} + 2\overrightarrow{AS} + 16\overrightarrow{AM}}{18}\right)\left(\frac{2\overrightarrow{AS} + 3\overrightarrow{AB}}{5}\right)$$
$$= \left(\frac{-9\overrightarrow{AB} + 2\overrightarrow{AS} + 4\overrightarrow{AC}}{18}\right)\left(\frac{2\overrightarrow{AS} + 3\overrightarrow{AB}}{5}\right) = \frac{-12\overrightarrow{AB} \cdot \overrightarrow{AS} + 8\overrightarrow{AC} \cdot \overrightarrow{AS} + 12\overrightarrow{AC} \cdot \overrightarrow{AB} + 4AS^2 - 27AB^2}{90}.$$

Ta có:
$$\overrightarrow{AB} \cdot \overrightarrow{AS} = \frac{AB^2 + AS^2 - BS^2}{2} = \frac{1^2 + \left(\dfrac{\sqrt{5}}{2}\right)^2 - \left(\dfrac{\sqrt{5}}{2}\right)^2}{2} = \frac{1}{2};$$
$$\overrightarrow{AC} \cdot \overrightarrow{AS} = \frac{AC^2 + AS^2 - CS^2}{2} = \frac{(\sqrt{2})^2 + \left(\dfrac{\sqrt{5}}{2}\right)^2 - \left(\dfrac{3}{2}\right)^2}{2} = \frac{1}{2};$$
$$\overrightarrow{AC} \cdot \overrightarrow{AB} = AC \cdot AB \cdot \cos 45^\circ = \sqrt{2} \cdot \frac{\sqrt{2}}{2} = 1.$$

Suy ra:
$$\overrightarrow{AE} \cdot \overrightarrow{HN} = \frac{-12 \cdot \dfrac{1}{2} + 8 \cdot \dfrac{1}{2} + 12 + 4\left(\dfrac{\sqrt{5}}{2}\right)^2 - 27}{90} = -\frac{2}{15}.$$

Do đó: $\cos\varphi = \left|\dfrac{\overrightarrow{AE} \cdot \overrightarrow{HN}}{AE \cdot HN}\right| = \dfrac{\left|-\dfrac{2}{15}\right|}{\dfrac{2\sqrt{5}}{5} \cdot \dfrac{1}{3}} = \dfrac{\sqrt{5}}{5}$. Vậy $\varphi = \arccos\dfrac{\sqrt{5}}{5}$.

**Cách 6.** *Sử dụng phương pháp tọa độ.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/535/figures/fig-04-11.svg' | relative_url }}" alt="Hình vẽ Bài toán 4 Cách 6: Gắn hệ trục tọa độ Oxyz vào hình chóp S.ABCD">
</figure>

Đặt $S\left(0; \dfrac{1}{2}; 1\right),\, A(0; 0; 0);\, B(0; 1; 0),\, C(1; 1; 0)$.

Ta có: $\overrightarrow{AS} = \left(0; \dfrac{1}{2}; 1\right),\ \overrightarrow{AC} = (1; 1; 0) \Rightarrow [\overrightarrow{AS}, \overrightarrow{AC}] = \left(-1; 1; -\dfrac{1}{2}\right)$. Khi đó $\overrightarrow{n_{(SAC)}} = (2; -2; 1)$.

Lại có $\overrightarrow{SB} = \left(0; \dfrac{1}{2}; -1\right);\ \overrightarrow{SC} = \left(1; \dfrac{1}{2}; -1\right) \Rightarrow [\overrightarrow{SB}, \overrightarrow{SC}] = \left(0; -1; -\dfrac{1}{2}\right)$. Suy ra $\overrightarrow{n_{(SBC)}} = (0; 2; 1)$.

Do đó $\cos\varphi = \dfrac{\left|\overrightarrow{n_{(SAC)}} \cdot \overrightarrow{n_{(SBC)}}\right|}{\left|\overrightarrow{n_{(SAC)}}\right| \cdot \left|\overrightarrow{n_{(SBC)}}\right|} = \dfrac{|0 - 4 + 1|}{3\sqrt{5}} = \dfrac{\sqrt{5}}{5}$.

Vậy $\varphi = \arccos\dfrac{\sqrt{5}}{5}$.

Việc phát triển tư duy sáng tạo cho học sinh là việc làm cần thiết. Qua quá trình dạy học môn Toán ở trường phổ thông cho thấy, việc rèn luyện tính mềm dẻo và tính nhuần nhuyễn cho học sinh thông qua khai thác từng bài toán cụ thể sẽ giúp học sinh chủ động, tích cực suy nghĩ, phân tích bài toán theo nhiều góc độ khác nhau, có ý thức tìm tòi cái mới, từ đó góp phần nâng cao chất lượng dạy học, đáp ứng nhu cầu của ngành trong giai đoạn hiện nay.

## 3. Bài tập áp dụng

1. Cho khối chóp $S.ABC$ có $\widehat{ASB} = \widehat{BSC} = \widehat{CSA} = 60^\circ,\, SA = a,\, SB = 2a,\, SC = 4a$. Tính thể tích khối chóp $S.ABC$.
2. Cho tứ diện $ABCD$ có $AB = CD = 4,\, AC = BD = 5,\, AD = BC = 6$. Tính khoảng cách từ $A$ đến mặt phẳng $(BCD)$.
3. Cho hình tứ diện $SABC$ có độ dài các cạnh $SA = BC = x,\, SB = AC = y,\, SC = AB = z$ thỏa mãn $x^2 + y^2 + z^2 = 27$. Tính giá trị lớn nhất của thể tích khối tứ diện $SABC$.
4. Cho hình chóp tam giác đều $S.ABC$ có cạnh bên và cạnh đáy đều bằng $1$, $M$ là trung điểm của $SA$, $N$ thỏa mãn $\overrightarrow{NB} = \dfrac{1}{2}\overrightarrow{SN}$.
   a) Tính $\sin$ góc giữa $BM$ và $CN$.
   b) Tính khoảng cách giữa $BM$ và $CN$.
5. Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB = BC = a,\, AA' = a\sqrt{3}$. Gọi $I$ là giao điểm của $AD'$ và $A'D$; $H$ là hình chiếu của $I$ trên mặt phẳng $(A'B'C'D')$; $K$ là hình chiếu của $B$ lên mặt phẳng $(CA'B')$. Tính thể tích của khối tứ diện $IHBK$.
6. Cho khối chóp tứ giác $S.ABCD$ có đáy là hình bình hành, $AD = 4a,\, SA = SB = SC = SD = \sqrt{6}a$. Khi khối chóp $S.ABCD$ có thể tích đạt giá trị lớn nhất, tính $\sin$ của góc giữa hai mặt phẳng $(SBC)$ và $(SCD)$.
