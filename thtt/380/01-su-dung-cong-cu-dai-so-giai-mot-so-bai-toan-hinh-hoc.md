---
layout: thtt_article
title: "Sử dụng công cụ đại số giải một số bài toán hình học"
slug: "01-su-dung-cong-cu-dai-so-giai-mot-so-bai-toan-hinh-hoc"
section: "Dành cho Trung học cơ sở"
author: "Hà Văn Nhân (GV THCS Hoằng Xuân, Hoằng Hóa, Thanh Hóa)"
issue: 380
month: "02"
year: 2009
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/380/01-su-dung-cong-cu-dai-so-giai-mot-so-bai-toan-hinh-hoc/
---

Rèn luyện kĩ năng giải toán cấp THCS giúp bồi dưỡng tư duy toàn diện cho học sinh, đặc biệt khi đứng trước các bài hình học tổng hợp. Bài viết giới thiệu một số dạng toán hình học giải gọn gàng nhờ công cụ đại số.

### I. Lập phương trình hoặc hệ phương trình

**Thí dụ 1.** *Tính các góc của tứ giác $ABCD$ theo Hình 1.* *(Bài tập 56, SGK Toán 9, Tập một, NXBGD)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/380/figures/01-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tứ giác nội tiếp ABCD với E = AB giao DC và F = AD giao BC">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Đặt $x = \widehat{BCE} = \widehat{DCF}$. Khi đó $\widehat{ABC} = x + 40^\circ$ và $\widehat{ADC} = x + 20^\circ$. Vì tứ giác $ABCD$ nội tiếp nên

$$180^\circ = \widehat{ABC} + \widehat{ADC} = 2x + 60^\circ \Rightarrow x = 60^\circ.$$

Suy ra $\widehat{ABC} = 100^\circ$, $\widehat{ADC} = 80^\circ$, $\widehat{BCD} = 180^\circ - x = 120^\circ$, $\widehat{BAD} = 60^\circ$.

---

**Thí dụ 2.** *Tam giác $ABC$ vuông tại $A$ có chu vi $72\,\text{cm}$, hiệu giữa trung tuyến $AM$ và đường cao $AH$ bằng $7\,\text{cm}$. Tính diện tích tam giác $ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/380/figures/01-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tam giác ABC vuông tại A, đường cao AH và trung tuyến AM">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Đặt $AM = x$, suy ra $BC = 2x$ và $AH = x - 7$. Theo định lí Pythagore:

$$AB^2 + AC^2 = BC^2 = 4x^2. \qquad (1)$$

Mặt khác $2S_{ABC} = AB \cdot AC = AH \cdot BC = 2x(x - 7)$ $(2)$. Từ $(1)$ và $(2)$:

$$(AB + AC)^2 = 8x^2 - 28x \Rightarrow (72 - 2x)^2 = 8x^2 - 28x \Leftrightarrow x^2 + 65x - 1296 = 0.$$

*(Lưu ý: phương trình triển khai là $4x^2 + 260x - 5184 = 0 \Leftrightarrow x^2 + 65x - 1296 = 0$, bản in tạp chí viết nhầm dấu trừ ở $-65x$, nghiệm dương vẫn là $x = 16$.)* Giải được nghiệm dương $x = 16$, suy ra $BC = 32\,\text{cm}$, $AH = 9\,\text{cm}$ và $S_{ABC} = \dfrac{1}{2} \cdot 32 \cdot 9 = 144\,\text{cm}^2$.

---

**Thí dụ 3.** *Cho đường tròn tâm $O$ bán kính $9\,\text{cm}$ và đường tròn tâm $O'$ bán kính $3\,\text{cm}$ tiếp xúc ngoài với nhau. Một đường thẳng $(d)$ cắt hai đường tròn đó tạo thành ba đoạn thẳng bằng nhau. Tính độ dài mỗi đoạn thẳng đó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/380/figures/01-hinh-3.svg' | relative_url }}" alt="Hình 3 — Đường thẳng cắt hai đường tròn tiếp xúc ngoài (O; 9) và (O'; 3) tạo ba đoạn bằng nhau">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Giả sử $(d)$ cắt hai đường tròn tại $B, C, D, E$ theo thứ tự với $BC = CD = DE$. Hạ $OH \perp BE$, $O'K \perp BE$ và $O'M \perp OH$. Đặt $x = BH = CH = DK$, ta có $O'M = HK = 4x$, $O'K = \sqrt{O'D^2 - x^2} = \sqrt{9 - x^2}$ và $OH = \sqrt{81 - x^2}$.

Từ $OM^2 + O'M^2 = OO'^2$:

$$\bigl(\sqrt{81 - x^2} - \sqrt{9 - x^2}\bigr)^2 + 16x^2 = 144 \Leftrightarrow 7x^2 - 27 = \sqrt{729 - 90x^2 + x^4}.$$

Bình phương hai vế (điều kiện $7x^2 - 27 \ge 0$) rồi thu gọn được $48x^2(x^2 - 6) = 0 \Rightarrow x = \sqrt{6}$.

**Đáp số:** $BC = CD = DE = 2\sqrt{6}\,\text{cm}$.

---

**Thí dụ 4.** *Cho điểm $B$ nằm giữa $A$ và $C$ sao cho $AB = 14\,\text{cm}$, $BC = 28\,\text{cm}$. Vẽ về một phía của $AC$ các nửa đường tròn tâm $I, K, O$ có đường kính lần lượt là $AB, BC, AC$. Tính bán kính đường tròn tâm $M$ tiếp xúc ngoài với các nửa đường tròn $(I), (K)$ và tiếp xúc trong với nửa đường tròn $(O)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/380/figures/01-hinh-4.svg' | relative_url }}" alt="Hình 4 — Đường tròn (M) tiếp xúc với ba nửa đường tròn (I), (K), (O)">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Hạ $MH \perp AC$. Đặt $IH = a$, bán kính cần tìm là $x$. Ta có

$$MO^2 - OH^2 = MK^2 - HK^2 = MI^2 - IH^2 = MH^2.$$

Với $IK = 21$, $HK = 21 - a$, $OK = 7$, $OH = 14 - a$, ta được:

$$(21 - x)^2 - (14 - a)^2 = (14 + x)^2 - (21 - a)^2 = (x + 7)^2 - a^2.$$

Suy ra hệ phương trình:

$$\begin{cases} (21 - x)^2 - (14 + x)^2 = (14 - a)^2 - (21 - a)^2 \\ (14 + x)^2 - (x + 7)^2 = (21 - a)^2 - a^2 \end{cases} \Leftrightarrow \begin{cases} a + 5x = 35 \\ 3a + x = 21 \end{cases} \Leftrightarrow \begin{cases} a = 5 \\ x = 6. \end{cases}$$

**Đáp số:** Bán kính cần tìm là $x = 6\,\text{cm}$.

### II. Bất đẳng thức hình học

**Thí dụ 5.** *Cho đường tròn $(I; r)$ nội tiếp tam giác $ABC$. Chứng minh rằng $IA + IB + IC \ge 6r$. Đẳng thức xảy ra khi nào?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/380/figures/01-hinh-5.svg' | relative_url }}" alt="Hình 5 — Đường tròn nội tiếp (I; r) và hình chiếu B', C' lên AI">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** Đặt $BC = a, CA = b, AB = c$. Gọi $B', C'$ là hình chiếu của $B, C$ trên đường thẳng $AI$. Ta có $cr = IA \cdot BB'$ và $br = IA \cdot CC'$, suy ra

$$(b + c)r = IA(BB' + CC') \le IA \cdot a \Rightarrow \frac{IA}{r} \ge \frac{b + c}{a}.$$

Tương tự $\dfrac{IB}{r} \ge \dfrac{a + c}{b}$ và $\dfrac{IC}{r} \ge \dfrac{a + b}{c}$. Cộng theo vế và áp dụng bất đẳng thức Cauchy cho từng cặp nghịch đảo:

$$\frac{IA + IB + IC}{r} \ge \left(\frac{a}{b} + \frac{b}{a}\right) + \left(\frac{b}{c} + \frac{c}{b}\right) + \left(\frac{c}{a} + \frac{a}{c}\right) \ge 6 \Leftrightarrow IA + IB + IC \ge 6r.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c$ ($\triangle ABC$ đều).

---

**Thí dụ 6.** *Gọi $h_a, h_b, h_c$ là ba đường cao tương ứng với ba cạnh $a, b, c$ của tam giác $ABC$, $r$ là bán kính đường tròn nội tiếp. Chứng minh bất đẳng thức $h_a + h_b + h_c \ge 9r$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/380/figures/01-hinh-6.svg' | relative_url }}" alt="Hình 6 — Tam giác ABC với ba đường cao ha, hb, hc và bán kính r">
  <figcaption>Hình 6</figcaption>
</figure>

**Lời giải.** Từ $2S = (a + b + c)r = a h_a = b h_b = c h_c$, rút ra $h_a = \dfrac{a + b + c}{a}r$, $h_b = \dfrac{a + b + c}{b}r$, $h_c = \dfrac{a + b + c}{c}r$. Cộng lại:

$$h_a + h_b + h_c = (a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)r = \left[3 + \left(\frac{a}{b} + \frac{b}{a}\right) + \left(\frac{b}{c} + \frac{c}{b}\right) + \left(\frac{c}{a} + \frac{a}{c}\right)\right]r \ge 9r.$$

Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều.

---

### Bài tập tự luyện

1. Tam giác $ABC$ có $AB = 20\,\text{cm}$, $AC = 28\,\text{cm}$, $BC = 24\,\text{cm}$. Tiếp tuyến tại $A$ của đường tròn ngoại tiếp tam giác cắt đường thẳng $BC$ tại $I$. Tính độ dài $IA, IC$. *(Đáp số: $IA = 35\,\text{cm}$, $IC = 49\,\text{cm}$.)*
2. Cho tam giác $ABC$ cân ở $A$ có ba đường phân giác cắt nhau tại $I$. Biết $IA = 2\sqrt{5}\,\text{cm}$, $IB = 3\,\text{cm}$. Tính độ dài cạnh $AB$. *(Đáp số: $AB = 2\sqrt{11}\,\text{cm}$.)*
3. Tính bán kính đường tròn nội tiếp và đường tròn ngoại tiếp một hình thang cân biết độ dài hai đáy bằng $16\,\text{cm}$ và $64\,\text{cm}$. *(Đáp số: $R = 5\sqrt{41}\,\text{cm}$, $r = 16\,\text{cm}$.)*
4. Bốn đỉnh của một tứ giác nằm trên bốn cạnh của một hình vuông cạnh bằng $1$, chu vi tứ giác bằng $p$. Chứng minh rằng $p \ge 2\sqrt{2}$.
5. Cho một đa giác lồi trên mặt phẳng toạ độ. Tổng các hình chiếu của các cạnh đa giác trên trục hoành và trục tung thứ tự bằng $2a, 2b$. Gọi $p$ là chu vi đa giác. Chứng minh rằng $p \ge \sqrt{2}(a + b)$.
