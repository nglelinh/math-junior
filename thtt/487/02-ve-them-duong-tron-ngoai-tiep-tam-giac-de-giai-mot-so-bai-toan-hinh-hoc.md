---
layout: thtt_article
title: "Vẽ thêm đường tròn ngoại tiếp tam giác để giải một số bài toán hình học"
slug: 02-ve-them-duong-tron-ngoai-tiep-tam-giac-de-giai-mot-so-bai-toan-hinh-hoc
section: "Dành cho Trung học cơ sở"
author: "Đỗ Quang Minh (GV THPT Nguyễn Bá Ngọc, An Xuân, Tuy An, Phú Yên)"
issue: 487
month: "01"
year: 2018
magazine_pages: "3–4"
pages: [5, 6]
lang: vi
permalink: /thtt/487/02-ve-them-duong-tron-ngoai-tiep-tam-giac-de-giai-mot-so-bai-toan-hinh-hoc/
---

Kỹ năng vẽ thêm yếu tố phụ làm cho việc giải toán hình học trở nên dễ dàng và thuận lợi hơn. Có rất nhiều cách vẽ thêm yếu tố phụ: vẽ thêm đường vuông góc, đường thẳng song song, tam giác đều, nửa tam giác đều, tam giác vuông cân, tiếp tuyến, đường kính, ... Tuy nhiên vẽ thêm yếu tố phụ như thế nào để cho bài toán có lời giải ngắn gọn và độc đáo là một vấn đề mà người giải toán phải đầu tư và suy nghĩ. Trong bài viết này, chúng tôi giới thiệu đến bạn đọc một cách vẽ thêm yếu tố phụ đó là *"Vẽ thêm đường tròn ngoại tiếp tam giác"* để giải một số bài toán về tính số đo góc trong tam giác, chứng minh hai góc bằng nhau,...

### Bài 1
Cho tam giác $ABC$ có $\widehat{B} = 100^\circ$; $\widehat{C} = 65^\circ$. Trên cạnh $AB, AC$ lần lượt lấy hai điểm $M, N$ sao cho $\widehat{MCB} = 55^\circ$, $\widehat{NBC} = 80^\circ$. Tính số đo $\widehat{NMC}$.

**Lời giải.** Từ giả thiết, dễ thấy:

$$\widehat{BMC} = 25^\circ; \quad \widehat{MBN} = 20^\circ; \quad \widehat{MCN} = 10^\circ.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/figures/hinh-01-bai-1-thcs.svg' | relative_url }}" alt="Hình vẽ Bài 1">
  <figcaption>Hình vẽ minh họa Bài 1</figcaption>
</figure>

Dựng đường tròn ngoại tiếp $\triangle BCM$ cắt $BN$ tại điểm thứ hai $E$. Dễ tính được:

$$\widehat{CME} = \widehat{CEM} = 80^\circ \Rightarrow CM = CE; \quad \widehat{MCE} = 20^\circ$$

$$\Rightarrow \widehat{NCE} = \widehat{NCM} = 10^\circ \Rightarrow \triangle MCN = \triangle ECN$$

$$\Rightarrow \widehat{NMC} = \widehat{NEC} = \widehat{BMC} = 25^\circ.$$

Vậy $\widehat{NMC} = 25^\circ$.

### Bài 2
Cho tam giác cân $ABC$ có $\widehat{A} = 100^\circ$. Điểm $D$ thuộc nửa mặt phẳng không chứa $A$ bờ $BC$ sao cho $\widehat{CBD} = 15^\circ$; $\widehat{BCD} = 35^\circ$. Tính số đo góc $\widehat{ADB}$.

**Lời giải.** Từ giả thiết, suy ra: $\widehat{BDC} = 130^\circ$; $\widehat{ABC} = \widehat{ACB} = 40^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/figures/hinh-02-bai-2-thcs.svg' | relative_url }}" alt="Hình vẽ Bài 2">
  <figcaption>Hình vẽ minh họa Bài 2</figcaption>
</figure>

Dựng đường tròn $(O)$ ngoại tiếp $\triangle BDC$. Do $\widehat{BAC} + \widehat{BDC} = 230^\circ > 180^\circ$ và hai điểm $A, D$ nằm khác phía đối với đường thẳng $BC$, nên điểm $A$ ở bên trong $(O)$. Gọi $M$ là điểm bất kỳ thuộc đường tròn $(O)$ ($M, A$ ở cùng phía đối với đường thẳng $BC$). Ta có:

$$\widehat{BMC} = 180^\circ - \widehat{BDC} = 50^\circ = \frac{1}{2}\widehat{BAC}$$

$$\Rightarrow \widehat{BAC} \text{ là góc ở tâm của đường tròn } (O)$$

$$\Rightarrow A \equiv O \Rightarrow AB = AD \Rightarrow \triangle ABD \text{ cân tại } A$$

$$\Rightarrow \widehat{ADB} = \widehat{ABD} = 40^\circ + 15^\circ = 55^\circ.$$

Vậy $\widehat{ADB} = 55^\circ$.

### Bài 3
Cho tam giác $ABC$ có $\widehat{A} = 90^\circ$, $\widehat{B} = 20^\circ$. $BI$ là đường phân giác trong của $\widehat{ABC}$. Trên cạnh $AB$ lấy điểm $H$ sao cho $\widehat{ACH} = 30^\circ$. Tính số đo $\widehat{CHI}$.

**Lời giải.** Theo đề bài ta có: $\widehat{ACB} = 70^\circ$. Mà $\widehat{ACH} = 30^\circ \Rightarrow \widehat{BCH} = 40^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/figures/hinh-03-bai-3-thcs.svg' | relative_url }}" alt="Hình vẽ Bài 3">
  <figcaption>Hình vẽ minh họa Bài 3</figcaption>
</figure>

Dựng đường tròn ngoại tiếp $\triangle ABC$ cắt tia $CH$ tại điểm thứ hai là $D$. Ta có: $\widehat{BDC} = \widehat{BAC} = 90^\circ$.

Vì $BI$ là đường phân giác trong của $\widehat{ABC}$ nên:

$$\frac{IC}{IA} = \frac{BC}{BA} = \frac{1}{\sin\widehat{ACB}} = \frac{1}{\sin 70^\circ}. \qquad (1)$$

Trong $\triangle HBC$, ta có:

$$\frac{HC}{\sin\widehat{HBC}} = \frac{HB}{\sin\widehat{HCB}} = \frac{\sin 20^\circ}{\sin 40^\circ} = \frac{1}{2\cos 20^\circ}. \qquad (2)$$

Vì $\triangle DBH$ có $\widehat{D} = 90^\circ$; $\widehat{B} = 30^\circ$ nên $\dfrac{HD}{HB} = \dfrac{1}{2}$. $\qquad (3)$

Từ $(2)$ và $(3)$ suy ra:

$$\frac{HC}{HD} = \frac{1}{\cos 20^\circ} = \frac{1}{\sin 70^\circ}. \qquad (4)$$

Từ $(1)$ và $(4)$, suy ra:

$$\frac{IC}{IA} = \frac{HC}{HD} \Rightarrow IH \parallel AD \Rightarrow \widehat{CHI} = \widehat{CDA} = \widehat{CBA} = 20^\circ.$$

Vậy $\widehat{CHI} = 20^\circ$.

**Chú ý.**
- Ở đẳng thức $(1)$ chúng ta vận dụng kết quả: Trong $\triangle ABC$: $\dfrac{BC}{\sin A} = \dfrac{CA}{\sin B} = \dfrac{AB}{\sin C}$.
- Ở đẳng thức $(2)$ chúng ta vận dụng công thức: $\sin 2a = 2\sin a \cos a$. (Cách chứng minh dành cho bạn đọc).

### Bài 4
Cho tứ giác $ABCD$ có hai đường chéo cắt nhau tại $I$. Tính số đo $\widehat{AID}$, biết rằng $\widehat{BAC} = 20^\circ$, $\widehat{BCA} = 35^\circ$, $\widehat{BDC} = 40^\circ$, $\widehat{BDA} = 70^\circ$.

**Lời giải.** Dựng đường tròn ngoại tiếp $\triangle ABC$, đường thẳng $BD$ kéo dài cắt đường tròn tại $E$ (h.4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/figures/hinh-04-bai-4-thcs.svg' | relative_url }}" alt="Hình vẽ Bài 4">
  <figcaption>Hình 4 — Minh họa Bài 4</figcaption>
</figure>

Theo tính chất góc nội tiếp và góc ngoài tam giác, ta có:

$$\widehat{BEC} = \widehat{BAC} = 20^\circ; \quad \widehat{DCE} = \widehat{BDC} - \widehat{DEC} = 20^\circ.$$

Suy ra $\triangle DCE$ cân tại $D \Rightarrow DC = DE$. Chứng minh tương tự, ta cũng được kết quả $DA = DE$. Từ đó suy ra $D$ là tâm đường tròn ngoại tiếp tứ giác $ABCE$. Vì vậy:

$$\widehat{DEA} = \widehat{BEA} = \widehat{BCA} = 35^\circ \Rightarrow \widehat{ADE} = 180^\circ - 2\cdot 35^\circ = 110^\circ$$

$$\Rightarrow \widehat{ABE} = \frac{1}{2}\widehat{ADE} = 55^\circ \Rightarrow \widehat{AID} = \widehat{ABE} + \widehat{BAC} = 75^\circ.$$

### Bài 5
Cho tam giác $ABC$ với đường phân giác trong $AD$. Các điểm $M, N$ thuộc đoạn thẳng $AD$ sao cho $\widehat{ABM} = \widehat{CBN}$. Chứng minh rằng $\widehat{ACM} = \widehat{BCN}$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/figures/hinh-05-bai-5-thcs.svg' | relative_url }}" alt="Hình vẽ Bài 5">
  <figcaption>Hình vẽ minh họa Bài 5</figcaption>
</figure>

Giả sử điểm $M$ nằm giữa $A$ và $N$ (trường hợp điểm $N$ nằm giữa $A$ và $M$ ta chứng minh tương tự).

Dựng đường tròn ngoại tiếp tam giác $BNC$ cắt $AD$ ở $E$ ($E$ khác $N$). Theo tính chất góc nội tiếp, kết hợp giả thiết, ta có $\widehat{ABM} = \widehat{CBN} = \widehat{AEC}$.

Do đó $\triangle ABM \sim \triangle AEC \Rightarrow \dfrac{AB}{AE} = \dfrac{AM}{AC}$.

Suy ra: $\triangle ABE \sim \triangle AMC \Rightarrow \widehat{AEB} = \widehat{ACM}$.

Kết hợp với $\widehat{AEB} = \widehat{BCN} \Rightarrow \widehat{ACM} = \widehat{BCN}$.

Mời các bạn thử vận dụng cách vẽ thêm đường tròn ngoại tiếp tam giác để giải các bài tập sau:

## Bài tập

1. Chứng minh rằng khi $M, N$ di động trên đoạn $AB, AC$ của tam giác $ABC$ sao cho $BM = CN$ thì đường trung trực của đoạn thẳng $MN$ luôn đi qua một điểm cố định.
2. Cho tam giác $ABC$ ($AB < AC$), đường cao $AH$, trung tuyến $AM$. Giả sử $\widehat{BAH} = \widehat{MAC}$. Tính số đo $\widehat{BAC}$.
3. Cho tam giác $ABC$ cân tại $A$. Tìm tập hợp các điểm $I$ sao cho $IA$ là phân giác của $\widehat{BIC}$.
4. Cho hai điểm $D$ và $E$ tương ứng trên các cạnh $AB$ và $AC$ của tam giác $ABC$ sao cho $DE \parallel BC$. Gọi $P$ là điểm bất kì nằm bên trong tam giác $ABC$. Các đường thẳng $PB, PC$ lần lượt cắt $DE$ tại $F$ và $G$. Gọi $O_1, O_2$ lần lượt là tâm đường tròn ngoại tiếp các tam giác $PDG, PEF$. Chứng minh rằng $AP \perp O_1O_2$.
