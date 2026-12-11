---
layout: thtt_article
title: "Vẽ hình phụ để chứng minh đẳng thức hình học"
slug: "02-ve-hinh-phu-de-chung-minh-dang-thuc-hinh-hoc"
section: "Dành cho Trung học cơ sở"
author: "Trịnh Khôi (GV trường THPT NK Hàn Thuyên, Bắc Ninh)"
issue: 286
month: "04"
year: 2001
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/286/02-ve-hinh-phu-de-chung-minh-dang-thuc-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Khi giải các bài toán hình học, việc vẽ hình phụ tạo điều kiện thuận lợi cho ta tìm ra lời giải của bài toán, nhưng biết tạo ra hình phụ một cách thích hợp không phải lúc nào cũng dễ dàng. Trong bài viết này chúng tôi đưa ra một cách phân tích có chủ ý để tìm cách vẽ thêm được hình phụ thích hợp khi giải một số bài toán chứng minh đẳng thức hình học dạng:
$$xy = ab + cd,\quad x^2 = ab + cd,\quad x^2 = a^2 + cd,\quad x^2 = a^2 + c^2$$
và các dạng tương tự mà vế phải là một tổng.

Ta xuất phát từ một bài toán đơn giản hơn: Để chứng minh một đoạn thẳng bằng tổng của hai đoạn thẳng khác: $AB = CD + EF$, ta tìm cách phân chia đoạn $AB$ thành hai đoạn bởi điểm $M$ sao cho $AM = CD$, công việc còn lại là chứng minh $MB = EF$.

Ý tưởng trên cũng được sử dụng để chứng minh đẳng thức $xy = ab + cd$ và các trường hợp riêng như sau:

- **Bước 1.** Chia đoạn thẳng độ dài $x$ thành 2 đoạn bởi điểm chia $M$ để có $x = x_1 + x_2$ sao cho $x_1 y = ab$. $\qquad (1)$
- **Bước 2.** Chứng minh hệ thức $x_2 y = cd$. $\qquad (2)$
- **Bước 3.** Cộng từng vế của $(1)$ và $(2)$ được điều phải chứng minh: $x_1 y + x_2 y = ab + cd$.

## Các ví dụ

**Ví dụ 1.** *Chứng minh định lí Pitago: Tam giác $ABC$ có góc $A$ vuông, chứng minh rằng $BC^2 = AB^2 + AC^2$.*

*Phân tích:* Lấy điểm $M$ thuộc cạnh $BC$ sao cho $BM \cdot BC = AB^2 \iff \dfrac{BM}{AB} = \dfrac{AB}{BC}$, suy ra $\triangle BMA \sim \triangle BAC$ nên $\angle BMA = 1\text{v}$, từ đó $M$ là chân đường cao hạ từ $A$ xuống $BC$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/figures/fig-04-vhp-hinh1.svg' | relative_url }}" alt="Hình 1 — Tam giác vuông ABC với đường cao AM">
  <figcaption>Hình 1</figcaption>
</figure>

*Lời giải.* Hạ $AM \perp BC$. Vì các góc $B, C$ đều nhọn nên $M$ thuộc đoạn $BC$.

Ta có $\triangle BMA \sim \triangle BAC$ (g-g) $\implies \dfrac{BM}{AB} = \dfrac{AB}{BC} \implies AB^2 = BM\cdot BC$. $\qquad (3)$

Tương tự $\triangle CMA \sim \triangle CAB \implies AC^2 = CM\cdot BC$. $\qquad (4)$

Cộng theo từng vế các hệ thức $(3), (4)$ được $AB^2 + AC^2 = BC(BM + CM) = BC^2$.

---

**Ví dụ 2.** *Cho hình bình hành $ABCD$ có góc $A$ nhọn. Gọi $E$ và $F$ lần lượt là chân các đường vuông góc hạ từ $C$ xuống các đường thẳng $AB$ và $AD$. Chứng minh rằng:*
$$AC^2 = AB\cdot AE + AD\cdot AF.$$

*Phân tích:* Lấy điểm $M$ thuộc đoạn $AC$ sao cho $AM\cdot AC = AB\cdot AE \implies \dfrac{AM}{AB} = \dfrac{AE}{AC}$, suy ra $\triangle ABM \sim \triangle ACE$ nên $BM \perp AC$. Vậy điểm $M$ cần tìm là chân đường vuông góc hạ từ $B$ xuống $AC$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/figures/fig-05-vhp-hinh2.svg' | relative_url }}" alt="Hình 2 — Hình bình hành ABCD và các hình chiếu E, F, M">
  <figcaption>Hình 2</figcaption>
</figure>

*Lời giải.* Gọi $M$ là chân đường vuông góc hạ từ $B$ xuống $AC$ (do các góc $BAC$ và $BCA$ đều nhọn nên $M$ thuộc đoạn $AC$) hay $AC = AM + CM$.

- Dễ thấy $\triangle ABM \sim \triangle ACE$ (g-g) suy ra $AM\cdot AC = AB\cdot AE$.
- Lại có $\triangle ACF \sim \triangle CBM$ (g-g) suy ra $CM\cdot AC = BC\cdot AF$.

Từ đó với chú ý $BC = AD$ ta có:
$$AB\cdot AE + AD\cdot AF = AM\cdot AC + CM\cdot AC = AC^2 \quad (\text{đpcm}).$$

---

**Ví dụ 3. Định lí Ptôlêmê:** *Tứ giác $ABCD$ nội tiếp đường tròn tâm $O$. Chứng minh rằng:*
$$AC\cdot BD = AB\cdot CD + AD\cdot BC.$$

*Phân tích:* Giả sử $M$ thuộc đoạn $AC$ sao cho $AM\cdot BD = AB\cdot CD$, suy ra $\triangle ABM \sim \triangle DBC$ nên $\angle ABM = \angle DBC$. Như vậy điểm $M$ được xác định (Hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/figures/fig-06-vhp-hinh3.svg' | relative_url }}" alt="Hình 3 — Định lí Ptôlêmê cho tứ giác nội tiếp ABCD">
  <figcaption>Hình 3</figcaption>
</figure>

*Lời giải.* Vì $\angle ABC > \angle DBC$ nên trong đoạn $AC$ tồn tại điểm $M$ sao cho $\angle ABM = \angle DBC$.

- Suy ra $\triangle ABM \sim \triangle DBC$ (g-g) $\implies AM\cdot BD = AB\cdot CD$.
- Dễ thấy $\triangle BMC \sim \triangle BAD$ (g-g) suy ra $MC\cdot BD = AD\cdot BC$.

Cộng theo từng vế các đẳng thức trên ta được $AB\cdot CD + AD\cdot BC = AC\cdot BD$.

---

**Ví dụ 4.** *Cho tam giác $ABC$, biết rằng $3\hat{A} + 2\hat{B} = 180^\circ$. Chứng minh rằng:*
$$AB^2 = BC^2 + AB\cdot AC.$$

*Phân tích:* Giả sử điểm $M$ thuộc cạnh $AB$ sao cho $BM\cdot AB = BC^2$, suy ra $\triangle BMC \sim \triangle BCA \implies \angle BCM = \angle BAC = \angle A$; kết hợp với giả thiết ta dễ dàng suy ra $\angle ACM = \angle AMC$ hay tam giác $ACM$ cân với đáy $CM$. Vậy điểm $M$ được xác định (Hình 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/figures/fig-07-vhp-hinh4.svg' | relative_url }}" alt="Hình 4 — Tam giác ABC với 3A + 2B = 180° và điểm M trên AB">
  <figcaption>Hình 4</figcaption>
</figure>

*Lời giải.* Từ giả thiết suy ra $\angle C = 2\angle A + \angle B \implies AB > AC$.

Trên cạnh $AB$ lấy điểm $M$ sao cho $AM = AC$ hay tam giác $ACM$ cân với đáy $CM$, từ đây suy ra:
$$\angle ACM = \frac{1}{2}(\angle A + \angle B + \angle C - \angle A) = \angle A + \angle B,$$
và do đó có $\angle BCM = \angle C - \angle ACM = \angle A$.

Suy ra $\triangle BCM \sim \triangle BAC \implies BM\cdot BA = BC^2 \implies (AB - AC)\cdot AB = BC^2 \implies AB^2 = BC^2 + AB\cdot AC$ (đpcm).

---

**Ví dụ 5.** *Cho tam giác $ABC$ nội tiếp trong đường tròn. $D$ là một điểm trên cung $BC$ không chứa đỉnh $A$. Gọi $I, K$ và $H$ lần lượt là hình chiếu của $D$ trên các đường thẳng $BC, AB$ và $AC$. Chứng minh rằng:*
$$\frac{BC}{DI} = \frac{AB}{DK} + \frac{AC}{DH}.$$

*Phân tích:* Giả sử $M$ thuộc cạnh $BC$ sao cho $\dfrac{BM}{DI} = \dfrac{AB}{DK} \implies \triangle DKI \sim \triangle BAM \implies \angle BAM = \angle DKI$, mà $\angle DKI = \angle DBI \implies \text{số đo cung } CD = \text{số đo cung } BN$ ($N$ là giao điểm khác $A$ của $AM$ với đường tròn) $\implies DN \parallel BC$. Vậy ta xác định được các điểm $N$ và $M$ (Hình 5).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/figures/fig-08-vhp-hinh5.svg' | relative_url }}" alt="Hình 5 — Tam giác ABC nội tiếp, điểm D trên cung BC và hình chiếu I, K, H">
  <figcaption>Hình 5</figcaption>
</figure>

*Lời giải.* Qua $D$ kẻ đường thẳng song song với $BC$, đường thẳng này cắt đường tròn tại điểm thứ hai là $N$ ($N$ có thể trùng $D$). $AN$ cắt $BC$ tại $M$. Dễ thấy:
- $\triangle DKI \sim \triangle BAM$ (g-g) $\implies \dfrac{BM}{DI} = \dfrac{AB}{DK}$.
- Lại thấy $\triangle ACM \sim \triangle HDI$ (g-g) $\implies \dfrac{CM}{DI} = \dfrac{AC}{DH}$.

Cộng theo từng vế các đẳng thức trên được điều cần chứng minh.

Trong mỗi bài toán nêu trên còn có những cách giải khác và có thể có những cách giải hay hơn. Bài viết này muốn trình bày lời giải có vẻ tự nhiên hơn bằng cách phân tích để tìm và vẽ hình phụ thích hợp cho mỗi bài toán và cũng giúp cho một số bạn trong quá trình đọc sách tự giải đáp băn khoăn: *Tại sao người ta lại vẽ được những hình phụ như vậy!*
