---
layout: thtt_article
title: "Thử nhìn bằng con mắt lượng giác"
slug: "04-thu-nhin-bang-con-mat-luong-giac"
section: "Dành cho Trung học cơ sở"
author: "Chu Tuấn (GV THCS Nguyễn Thượng Hiền, Ứng Hòa, Hà Nội)"
issue: 391
month: "01"
year: 2010
magazine_pages: "5, 12"
pages: "5, 12"
lang: vi
permalink: /thtt/391/04-thu-nhin-bang-con-mat-luong-giac/
---

*Trong cuốn "Sáng tạo toán học, tập III", G. Polya khuyên rằng "Hãy tìm trong bài toán của bạn những gì có thể có ích khi giải các bài toán khác. Theo tình huống cụ thể đã cho, hãy cố gắng phát hiện phương pháp chung".*

*Xin bắt đầu từ bài toán hình học trong câu III (Đề thi tuyển sinh vào lớp 10, khối THPT chuyên, ĐHKHTN, ĐHQG Hà Nội, 2009).*

### Bài toán 1

*Cho hình thoi $ABCD$. Gọi $H$ là giao điểm của $AC$ và $BD$. Biết rằng bán kính đường tròn ngoại tiếp tam giác $ABC$ bằng $a$ và bán kính đường tròn ngoại tiếp tam giác $ABD$ bằng $b$.*

*a) Chứng minh rằng $\dfrac{AH}{BH} = \dfrac{a}{b}$.*

*b) Tính diện tích hình thoi $ABCD$ theo $a, b$.*

Đây là một bài toán hay và đẹp. Không quá khó nhưng lại có độ phân hóa rất cao. Nhiều bạn gặp khó khăn khi giải bằng phương pháp hình học thuần túy. Tuy nhiên, thử nhìn bài toán bằng con mắt lượng giác, ta sẽ thấy hiệu quả thật bất ngờ, ngắn gọn, đơn giản và rất tự nhiên. Trong bài luyện tập số 14 (trang 77, SGK Toán 9, Tập 1), bạn đọc đã được biết, với góc nhọn $\alpha$ tùy ý, ta có:

a) $\tan\alpha = \dfrac{\sin\alpha}{\cos\alpha}$, $\cot\alpha = \dfrac{\cos\alpha}{\sin\alpha}$.

b) $\tan\alpha \cdot \cot\alpha = 1$, $\sin^2\alpha + \cos^2\alpha = 1$.

Ta sẽ sử dụng hai tính chất trên để giải bài toán 1.

**Lời giải.** Từ trung điểm $I$ của cạnh $AB$, kẻ đường trung trực của đoạn $AB$ cắt $BD$ tại $O_1$, cắt $AC$ tại $O_2$ thì $O_1, O_2$ theo thứ tự là tâm đường tròn ngoại tiếp tam giác $ABC$, $ABD$ (h. 1). Suy ra $O_1B = a$, $O_2A = b$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/391/figures/04-hinh-1.svg' | relative_url }}" alt="Hình 1 — Hình thoi ABCD và tâm đường tròn ngoại tiếp O1, O2">
  <figcaption>Hình 1</figcaption>
</figure>

Đặt $AI = IB = x > 0$; $\widehat{BAC} = \alpha$ thì $\widehat{IO_1B} = \alpha$.

Khi đó:

$$\cos\alpha = \frac{x}{b} = \frac{AH}{2x} \Rightarrow AH = \frac{2x^2}{b} \qquad (1)$$

$$\sin\alpha = \frac{x}{a} = \frac{BH}{2x} \Rightarrow BH = \frac{2x^2}{a} \qquad (2)$$

a) Từ $(1)$ và $(2)$ suy ra $\dfrac{AH}{BH} = \dfrac{a}{b}$.

b) Ta có

$$S_{ABCD} = \frac{1}{2}AC \cdot BD = 2AH \cdot BH = \frac{8x^4}{ab}.$$

Mặt khác,

$$\sin^2\alpha + \cos^2\alpha = x^2 \cdot \frac{a^2 + b^2}{a^2 b^2} = 1 \Rightarrow x^2 = \frac{a^2 b^2}{a^2 + b^2}.$$

Từ đó $S_{ABCD} = \dfrac{8a^3 b^3}{(a^2 + b^2)^2}$. $\blacksquare$

Bây giờ mời các bạn thử nhìn bằng con mắt lượng giác thông qua các bài toán sau.

### Bài toán 2

*Cho hình vuông $ABCD$ cạnh $a$. Một cát tuyến $Ax$ qua $A$ cắt cạnh $BC$ tại $M$ và cắt đường thẳng $DC$ tại $I$. Chứng minh rằng*

$$\frac{1}{AM^2} + \frac{1}{AI^2} = \frac{1}{a^2}.$$

**Lời giải.** *(Bạn đọc tự vẽ hình).*

Gọi $\widehat{DIA} = \alpha \Rightarrow \widehat{MAB} = \alpha$. Ta có:

$$1 = \sin^2\alpha + \cos^2\alpha = \frac{a^2}{AI^2} + \frac{a^2}{AM^2}.$$

Từ đó có điều phải chứng minh. $\blacksquare$

### Bài toán 3

*Cho hình vuông $ABCD$ cạnh $a$. Gọi $E$ là trung điểm của $AD$. Đường thẳng qua $E$ vuông góc với $BE$ cắt $CD$ tại $F$. Tính tỉ số $\dfrac{EF}{EB}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/391/figures/04-hinh-2.svg' | relative_url }}" alt="Hình 2 — Hình vuông ABCD, E là trung điểm AD, EF vuông góc với BE">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Đặt $\widehat{ABE} = \alpha$ (h. 2) $\Rightarrow \widehat{FED} = \alpha$ (cùng phụ với $\widehat{E_1}$). Lúc đó:

$$\cos\alpha = \frac{a}{BE} = \frac{2a}{EF} \Rightarrow \frac{EF}{BE} = \frac{1}{2}. \quad \blacksquare$$

*(Lưu ý: vì $ED = \dfrac{a}{2}$ nên $\cos\alpha = \dfrac{ED}{EF} = \dfrac{a}{2EF}$, từ đó $\dfrac{a}{BE} = \dfrac{a}{2EF} \Rightarrow \dfrac{EF}{BE} = \dfrac{1}{2}$.)*

### Bài toán 4

*Cho tam giác nhọn $ABC$, các đường cao $AD, BE, CF$ cắt nhau tại $H$. Chứng minh rằng:*

*a) $BH \cdot BE + CH \cdot CF = BC^2$.*

*b) $AH \cdot AD + BH \cdot BE + CH \cdot CF = \dfrac{AB^2 + BC^2 + CA^2}{2}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/391/figures/04-hinh-3.svg' | relative_url }}" alt="Hình 3 — Tam giác nhọn ABC với ba đường cao AD, BE, CF cắt nhau tại H">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải** (h. 3).

a) Đặt $\widehat{HBD} = \alpha$, $\widehat{HCD} = \beta$. Ta có:

$$\cos\alpha = \frac{BD}{BH} = \frac{BE}{BC} \Rightarrow BH \cdot BE = BC \cdot BD \qquad (1)$$

$$\cos\beta = \frac{CD}{CH} = \frac{CF}{CB} \Rightarrow CH \cdot CF = BC \cdot CD \qquad (2)$$

Cộng theo vế $(1)$ và $(2)$ ta có:

$$BH \cdot BE + CH \cdot CF = BC(BD + CD) = BC^2 \qquad (3)$$

b) Tương tự câu a) ta có các đẳng thức:

$$CH \cdot CF + AH \cdot AD = CA^2 \qquad (4)$$

$$AH \cdot AD + BH \cdot BE = AB^2 \qquad (5)$$

Cộng theo vế các đẳng thức $(3)$, $(4)$ và $(5)$ ta có điều phải chứng minh. $\blacksquare$

### Bài tập tự luyện

Cuối cùng, mời bạn đọc thử xem xét các bài tập dưới đây bằng con mắt lượng giác.

1. Cho hình vuông $ABCD$. Lấy điểm $P$ thuộc cạnh $CD$. Kẻ $BE, DF$ cùng vuông góc với $AP$. Chứng minh rằng $AE = DF$.
2. Cho hình thang vuông $ABCD$ ($\widehat{DAB} = \widehat{ADC} = 90^\circ$) có $AC \perp BD$. Chứng minh rằng $\dfrac{1}{AD^2} = \dfrac{1}{AC^2} + \dfrac{1}{BD^2}$.
3. Gọi $O$ là tâm của tam giác nhọn $ABC$. Trên các đoạn thẳng $OB$ và $OC$ lần lượt lấy các điểm $B_1, C_1$ sao cho $\widehat{AB_1C} = \widehat{AC_1B} = 90^\circ$. Chứng minh rằng $AB_1 = AC_1$.
