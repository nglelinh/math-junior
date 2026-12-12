---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài toán 73 & Bài toán 75)"
slug: "13-du-lich-the-gioi-qua-cac-bai-toan-hay-73"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 544
month: 10
year: 2022
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/544/13-du-lich-the-gioi-qua-cac-bai-toan-hay-73/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

### Giải bài toán 73 (IMO 1988)

**BÀI TOÁN 73 (IMO 1988).** *Cho tam giác $ABC$ vuông tại $A$; $D$ là chân đường cao qua $A$. Đường thẳng nối tâm các đường tròn nội tiếp các tam giác $ABD$ và $ACD$ cắt $AB,\ AC$ lần lượt tại $K$ và $L$. Gọi $S$ và $T$ lần lượt là diện tích tam giác $ABC$ và $AKL$. Chứng minh $S \ge 2T$.*

#### Cách 1
<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/figures/fig-13-1.svg' | relative_url }}" alt="Hình 1 - Cách 1 bài toán 73">
  <figcaption>Hình 1</figcaption>
</figure>

Lấy $K_1,\ L_1$ lần lượt trên $AB,\ AC$ sao cho $AK_1 = AL_1 = AD$. Nối $K_1 L_1$ và kẻ phân giác các góc $\widehat{BAD}$ và $\widehat{DAC}$ theo thứ tự cắt $K_1 L_1$ tại $M$ và $N$. Ta có $\triangle AK_1 M = \triangle ADM$ (c.g.c), suy ra $\widehat{ADM} = \widehat{AK_1 M}$.

$\triangle AK_1 L_1$ vuông cân tại $A$ nên $\widehat{AK_1 M} = 45^\circ$. Vậy $\widehat{ADM} = 45^\circ$, nên $DM$ là phân giác góc $\widehat{ADB}$. Do đó $M$ là tâm đường tròn nội tiếp $\triangle ADB$.

Tương tự, ta có $N$ là tâm đường tròn nội tiếp $\triangle ADC$. Vậy $K_1 \equiv K,\ L_1 \equiv L$.

Ta có $T = S_{AKL} = \dfrac{1}{2} AK \cdot AL = \dfrac{1}{2} AD^2$;
$$\frac{1}{2T} = \frac{1}{AD^2} = \frac{1}{AB^2} + \frac{1}{AC^2} \ge \frac{2}{AB \cdot AC} = \frac{1}{S}.$$
Vậy $S \ge 2T$.

#### Cách 2
<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/figures/fig-13-2.svg' | relative_url }}" alt="Hình 2 - Cách 2 bài toán 73">
  <figcaption>Hình 2</figcaption>
</figure>

Gọi $(O_1, r_1),\ (O_2, r_2)$ lần lượt là tâm, bán kính đường tròn nội tiếp các tam giác $ABD,\ ACD$. Gọi $M_1, N_1, P_1;\ M_2, N_2, P_2$ lần lượt là hình chiếu vuông góc của $O_1$ và $O_2$ trên $AC,\ AB,\ AD$.

Khi đó khoảng cách từ $P_1, P_2$ đến $BC$ lần lượt bằng khoảng cách từ $O_1, O_2$ đến $BC$. Do đó $P_1 D = r_1,\ P_2 D = r_2$.

Ngoài ra $AN_1 = AP_1,\ AM_2 = AP_2$. Do vậy:
$$AN_1 + AM_1 = AP_1 + r_1 = AP_1 + P_1 D = AD;$$
$$AN_2 + AM_2 = r_2 + AP_2 = P_2 D + AP_2 = AD.$$
Suy ra $AN_1 + AM_1 = AN_2 + AM_2 = AD$, do đó $\triangle AKL$ cân và $AK = AL = AD$. Vậy $S_{AKL} = \dfrac{1}{2} AD^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/figures/fig-13-3.svg' | relative_url }}" alt="Hình 3 - Minh họa hình học diện tích">
  <figcaption>Hình 3</figcaption>
</figure>

Trên Hình 3 ta có $S_{ABC} \ge AD^2$ (phần tô đen có diện tích bằng $S_{ABC} - AD^2$). Do đó $S_{ABC} \ge AD^2 = 2S_{AKL}$.

#### Cách 3
<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/figures/fig-13-4.svg' | relative_url }}" alt="Hình 4 - Cách 3 bài toán 73">
  <figcaption>Hình 4</figcaption>
</figure>

Trước hết ta chứng minh rằng $AK = AL = AD$.

Thực hiện phép quay quanh điểm $D$ một góc $45^\circ$ và tiếp theo là phép vị tự tỷ số $\dfrac{DO_1}{DB}$. Các điểm $B$ và $A$ sẽ biến thành các điểm $O_1$ và $O_2$ là tâm đường tròn nội tiếp các tam giác $DBA$ và $DAC$ ($\widehat{BDO_1} = \widehat{ADO_2} = 45^\circ,\ \dfrac{DO_2}{DA} = \dfrac{DO_1}{DB}$, vì rõ ràng tam giác $DAC$ đồng dạng với tam giác $BDA$).

Vậy góc giữa đường thẳng $BA$ và $O_1 O_2$ bằng $45^\circ$, tức là $\widehat{LKA} = 45^\circ$, do đó tam giác $KAL$ là tam giác vuông cân. $\triangle AO_1 K = \triangle AO_1 D$ (vì có cạnh $AO_1$ chung, $\widehat{AKO_1} = \widehat{ADO_1}$, $AO_1$ là phân giác góc $\widehat{KAD}$). Suy ra $AK = AL = AD$.

Đặt $\widehat{ABC} = \alpha$, ta có $AB = \dfrac{AD}{\sin\alpha},\ AC = \dfrac{AD}{\cos\alpha}$ và
$$S_{ABC} = \frac{1}{2} AB \cdot AC = \frac{AD^2}{\sin 2\alpha} \ge AD^2 = 2S_{AKL}.$$
Dấu "$=$" xảy ra khi $\sin 2\alpha = 1$, tức là khi tam giác $ABC$ cân ($\alpha = 45^\circ$).

*Nhận xét.* Bạn Nguyễn Hùng Cường (xã Nhơn Mỹ, TX. An Nhơn, Bình Định) đóng góp một lời giải tương tự như cách 1. Xin hoan nghênh bạn.

*Như Hoàng*

---

### Bài tập đề nghị

*Sau đây là bài tập đề nghị. Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 30.11.2022.*

**BÀI TOÁN 75.** *Chứng minh rằng với mọi $a, b, c$ không âm, ta luôn có bất đẳng thức*
$$\frac{(b + c - a)^2}{(b + c)^2 + a^2} + \frac{(c + a - b)^2}{(c + a)^2 + b^2} + \frac{(a + b - c)^2}{(a + b)^2 + c^2} \ge \frac{3}{5}.$$

*Khánh Hữu (Hà Nội)*

---

### Math Jokes

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/photos/sec-math-jokes.webp' | relative_url }}" alt="Math Jokes">
</figure>

- **Question:** *Why do math teachers love parks so much?*
  **Answer:** *Because of all the natural logs.*
- **Question:** *How do you do math in your head?*
  **Answer:** *Just use imaginary numbers.*
- **Question:** *Why was the math lecture so long?*
  **Answer:** *The professor kept going off on a tangent.*
- **Question:** *How many mathematicians does it take to change a light bulb?*
  **Answer:** *One — she just gives it to three physicists, thus reducing it to a problem that's already been solved.*
- **Question:** *Why do plants hate math?*
  **Answer:** *Because it gives them square roots.*
- **Question:** *Why are math books so darn depressing?*
  **Answer:** *They're literally filled with problems.*
