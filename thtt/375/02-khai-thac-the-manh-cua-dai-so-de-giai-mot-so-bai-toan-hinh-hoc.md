---
layout: thtt_article
title: "Khai thác thế mạnh của Đại số để giải một số bài toán Hình học"
slug: "02-khai-thac-the-manh-cua-dai-so-de-giai-mot-so-bai-toan-hinh-hoc"
section: "Dành cho Trung học cơ sở"
author: "Lê Tiến Hùng (GV THCS Ma Đa Gui, Đạ Huoai, Lâm Đồng)"
issue: 375
month: "09"
year: 2008
magazine_pages: "4–6"
pages: "4–6"
lang: vi
permalink: /thtt/375/02-khai-thac-the-manh-cua-dai-so-de-giai-mot-so-bai-toan-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/photos/muc-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Để giải một bài toán Hình học, thông thường ta phải suy luận dựa vào các hiểu biết về Hình học. Tuy nhiên, có một số bài toán Hình học nếu biết khéo léo khai thác thế mạnh của Đại số thì nhiều khi ta thu được kết quả bất ngờ thú vị. Dưới đây ta xét một số bài toán như vậy.

## Dạng 1. Dùng phương trình vào dựng hình

**Bài toán 1.** *Cho tam giác $ABC$ có $AB = 6$, $AC = 8$, $BC = 10$. Hãy dựng $DE$ song song với $BC$ ($D \in AB, E \in AC$) sao cho $BD + CE = DE$.*

**Lời giải.** Giả sử ta đã dựng được $DE \parallel BC$ thỏa mãn điều kiện đề bài (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/figures/02-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tam giác ABC với DE song song BC">
  <figcaption>Hình 1</figcaption>
</figure>

Đặt $AD = x$ (với $0 < x < 6$) thì $BD = 6 - x$. Áp dụng định lí Thales, ta có

$$\frac{DE}{BC} = \frac{AD}{AB} \Rightarrow DE = \frac{5}{3}x.$$

$$\frac{EC}{AC} = \frac{DB}{AB} \Rightarrow CE = \frac{4}{3}(6 - x).$$

Từ đó có

$$(6 - x) + \frac{4}{3}(6 - x) = \frac{5}{3}x \Leftrightarrow x = 3{,}5.$$

Từ kết quả này dễ dàng suy ra cách dựng $DE$.

*Nhận xét.* Có thể xét $D, E$ tương ứng nằm trên tia đối của tia $AB, AC$, giải tương tự ta tính được $x = AD = 21$.

---

**Bài toán 2.** *Dựng tam giác $ABC$, biết các độ dài $BC = a$, đường cao $AH = h$ và phân giác $AD = p$.*

**Lời giải.** Giả sử đã dựng được tam giác $ABC$ có đường cao $AH = h$, phân giác $AD = p$ và $BC = a$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/figures/02-hinh-2.svg' | relative_url }}" alt="Hình 2 — Dựng tam giác ABC biết BC = a, AH = h, AD = p">
  <figcaption>Hình 2</figcaption>
</figure>

Dựng phân giác ngoài $AD'$, khi đó có $AD \perp AD'$. Đặt $DC = x$, $DD' = t$ ($0 < x < a$; $0 < x < t$).

Ta có $t\cos\widehat{ADD'} = AD$, và

$$\cos\widehat{ADD'} = \sqrt{1 - \sin^2\widehat{ADD'}} = \sqrt{1 - \frac{h^2}{p^2}} = \frac{\sqrt{p^2 - h^2}}{p}.$$

Từ đó suy ra

$$t = \frac{p^2}{\sqrt{p^2 - h^2}}. \qquad (1)$$

Mặt khác, theo tính chất đường phân giác có

$$\frac{DC}{DB} = \frac{D'C}{D'B} \left(= \frac{AC}{AB}\right)$$

$$\Leftrightarrow \frac{x}{a - x} = \frac{t - x}{a + t - x} \Leftrightarrow 2x^2 - 2(a + t)x + at = 0$$

$$\Leftrightarrow x = \frac{(a + t) + \sqrt{a^2 + t^2}}{2} > \min\{a, t\} \text{ (loại)},$$

hoặc

$$x = \frac{(a + t) - \sqrt{a^2 + t^2}}{2} \text{ (thỏa mãn)}. \qquad (2)$$

Việc dựng tam giác $ABC$ từ các giá trị của $t, x$ biểu thị bởi các công thức $(1)$ và $(2)$ xin dành cho bạn đọc.

## Dạng 2. Dùng bất đẳng thức để tìm cực trị hình học

**Bài toán 3.** *Cho tam giác $ABC$. Hình chữ nhật $MNPQ$ có $M, N$ tương ứng thuộc cạnh $AB, AC$; hai đỉnh còn lại $P, Q$ nằm trên cạnh $BC$. Tìm diện tích lớn nhất có thể của hình chữ nhật $MNPQ$.*

**Lời giải.** Đặt $BC = a$, $AH = h$, $MQ = x$, $MN = y$ ($0 < x < h$, $0 < y < a$) (Hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/figures/02-hinh-3.svg' | relative_url }}" alt="Hình 3 — Hình chữ nhật MNPQ nội tiếp tam giác ABC">
  <figcaption>Hình 3</figcaption>
</figure>

Vì $S_{ABC} = S_{AMN} + S_{MNPQ} + S_{CNP} + S_{BMQ}$, nên

$$\frac{1}{2}ah = \frac{1}{2}y(h - x) + xy + \frac{1}{2}x(a - y) \Leftrightarrow y = \frac{a}{h}(h - x).$$

Suy ra

$$S_{MNPQ} = xy = \frac{a}{h}(-x^2 + hx) = \frac{a}{h}\left(\frac{h^2}{4} - \left(\frac{h}{2} - x\right)^2\right) \le \frac{a}{h}\cdot\frac{h^2}{4} = \frac{ah}{4}.$$

Đẳng thức xảy ra khi và chỉ khi $x = \dfrac{h}{2}$. Vậy diện tích hình chữ nhật $MNPQ$ lớn nhất khi $MN$ là đường trung bình của $\triangle ABC$.

---

**Bài toán 4.** *Cho điểm $M$ cố định thuộc miền trong của góc vuông $xOy$. Một đường thẳng $d$ qua $M$ cắt $Ox$ và $Oy$ theo thứ tự tại $A$ và $B$. Xác định vị trí của đường thẳng $d$ sao cho:*
*a) Diện tích tam giác $OAB$ bé nhất;*
*b) $OA + OB$ bé nhất.*

**Lời giải.** Kẻ $MP \perp OA$, $MQ \perp OB$ (Hình 4). Đặt $OP = a$, $OQ = b$, $OA = x$, $OB = y$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/figures/02-hinh-4.svg' | relative_url }}" alt="Hình 4 — Đường thẳng d qua M cắt hai cạnh góc vuông xOy">
  <figcaption>Hình 4</figcaption>
</figure>

Ta có $S_{OAB} = S_{OAM} + S_{OBM}$, suy ra

$$xy = bx + ay \Leftrightarrow \frac{a}{x} + \frac{b}{y} = 1. \qquad (*)$$

**a)** Áp dụng bất đẳng thức Cauchy, ta có

$$1 = \frac{a}{x} + \frac{b}{y} \ge 2\sqrt{\frac{ab}{xy}}.$$

Suy ra $2S_{OAB} = xy \ge 4ab$. Đẳng thức xảy ra khi và chỉ khi $x = 2a$ và $y = 2b$. Lúc đó $d \parallel PQ$. Vậy $\min S_{OAB} = 2ab$, khi $d \parallel PQ$.

**b)** Áp dụng bất đẳng thức Bunyakowski, ta có

$$OA + OB = x + y = (x + y)\left(\frac{a}{x} + \frac{b}{y}\right) \ge (\sqrt{a} + \sqrt{b})^2.$$

Đẳng thức xảy ra khi và chỉ khi

$$\frac{a}{x^2} = \frac{b}{y^2} \Leftrightarrow \frac{1}{y} = \frac{1}{x}\sqrt{\frac{a}{b}}.$$

Kết hợp với $(*)$ ta có

$$1 = \frac{a}{x} + \frac{b}{x}\sqrt{\frac{a}{b}} \Rightarrow x = \sqrt{a}(\sqrt{a} + \sqrt{b}).$$

Từ đó tìm được $y = \sqrt{b}(\sqrt{a} + \sqrt{b})$. Vậy giá trị nhỏ nhất của $OA + OB$ là $(\sqrt{a} + \sqrt{b})^2$, đạt được khi $x = \sqrt{a}(\sqrt{a} + \sqrt{b})$ và $y = \sqrt{b}(\sqrt{a} + \sqrt{b})$.

## Dạng 3. Dùng đồ thị hàm số để giải bài toán quỹ tích

**Bài toán 5.** *Cho đường tròn tâm $O$ đường kính $AB = 2R$. Đường tròn $(E)$ vừa tiếp xúc với đường tròn $(O)$ vừa tiếp xúc với đường kính $AB$. Tìm quỹ tích tâm $E$.*

**Lời giải.** Chọn mặt phẳng tọa độ $Oxy$ có $Ox$ trùng với $AB$ như Hình 5.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/figures/02-hinh-5.svg' | relative_url }}" alt="Hình 5 — Quỹ tích tâm E là hai cung parabol đối xứng qua Ox">
  <figcaption>Hình 5</figcaption>
</figure>

Giả sử ta có đường tròn tâm $E(x; y)$ tiếp xúc với đường tròn $(O)$ tại $M$ và tiếp xúc với $AB$ tại $N$. Suy ra $O, E, M$ thẳng hàng. Xét trường hợp $E$ nằm ở nửa trên trục hoành, áp dụng định lí Pythagore ta có

$$EO^2 = ON^2 + EN^2 \Leftrightarrow (MO - ME)^2 = ON^2 + EN^2$$

$$\Leftrightarrow (R - y)^2 = y^2 + x^2 \Leftrightarrow y = -\frac{1}{2R}x^2 + \frac{R}{2}. \qquad (*)$$

Như vậy tọa độ $x$ và $y$ của tâm $E$ thỏa mãn phương trình $(*)$. Ngoài ra, $(E)$ tiếp xúc với đường kính $AB$ nên có $-R \le x \le R$. Do tính đối xứng suy ra quỹ tích tâm $E$ là phần parabol có phương trình $(*)$ trong khoảng $-R \le x \le R$ và phần đối xứng của nó qua $Ox$.

*Nhận xét.* Trong trường hợp đường tròn $(E)$ tiếp xúc với đường tròn $(O)$ và tiếp xúc với đường thẳng $AB$ thì quỹ tích $E$ là parabol có phương trình $(*)$ và parabol đối xứng với nó qua trục $Ox$.

Trong khuôn khổ một bài báo không thể đề cập nhiều dạng toán lí thú khác. Hi vọng bài viết này sẽ mang lại hứng thú cho các bạn trẻ yêu toán tiếp tục khám phá, khai thác thêm nhiều dạng bài lí thú và nếu có thể xem xét vấn đề ngược lại: *Khai thác thế mạnh của Hình học để giải một số bài toán Đại số*.
