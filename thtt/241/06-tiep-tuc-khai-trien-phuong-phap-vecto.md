---
layout: thtt_article
title: "Tiếp tục khai triển phương pháp vectơ"
slug: "06-tiep-tuc-khai-trien-phuong-phap-vecto"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Thích Pháp Minh (Thành phố Huế)"
issue: 241
month: "07"
year: 1997
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/241/06-tiep-tuc-khai-trien-phuong-phap-vecto/
---

Trong báo Toán học và Tuổi trẻ số 2/1995, Phạm Bảo (Hà Nội) đã giới thiệu một số phương pháp vectơ. Sau đây tôi xin tiếp tục một số phương pháp cơ bản để tặng cho bạn đọc công cụ giải toán đi từ bài toán cơ bản.

## Bài toán I: Bài toán về trọng tâm

a) Cho tam giác $ABC$ có $G$ là trọng tâm. Chứng minh rằng:
$$\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} = \vec{0}.$$

b) Cho tứ diện $ABCD$, $I$ là trung điểm $AB$, $J$ là trung điểm $CD$, $G$ là trung điểm $IJ$. Chứng minh:
1. $2\overrightarrow{IJ} = \overrightarrow{AC} + \overrightarrow{BD}$
2. $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD} = \vec{0}$
3. Xác định $M$ để $|\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} + \overrightarrow{MD}|$ bé nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/241/figures/fig-11-tu-dien-trong-tam-g.svg' | relative_url }}" alt="Tứ diện ABCD có I là trung điểm AB, J là trung điểm CD, G là trung điểm IJ">
  <figcaption>Hình 1 — Trọng tâm $G$ của tứ diện $ABCD$</figcaption>
</figure>

**Lời giải:**

1. Ta có $\overrightarrow{IJ} = \overrightarrow{IA} + \overrightarrow{AC} + \overrightarrow{CJ}$ và $\overrightarrow{IJ} = \overrightarrow{IB} + \overrightarrow{BD} + \overrightarrow{DJ}$. Cộng vế với vế (vì $\overrightarrow{IA} + \overrightarrow{IB} = \vec{0}$, $\overrightarrow{CJ} + \overrightarrow{DJ} = \vec{0}$) ta được:
$$2\overrightarrow{IJ} = \overrightarrow{AC} + \overrightarrow{BD}.$$

2. Ta có $\overrightarrow{GA} + \overrightarrow{GB} = 2\overrightarrow{GI}$ và $\overrightarrow{GC} + \overrightarrow{GD} = 2\overrightarrow{GJ}$. Suy ra:
$$\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD} = 2(\overrightarrow{GI} + \overrightarrow{GJ}) = \vec{0}.$$

3. Ta có:
$$\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} + \overrightarrow{MD} = (\overrightarrow{MG} + \overrightarrow{GA}) + (\overrightarrow{MG} + \overrightarrow{GB}) + (\overrightarrow{MG} + \overrightarrow{GC}) + (\overrightarrow{MG} + \overrightarrow{GD}).$$
Theo câu 2) ta có $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD} = \vec{0}$, nên:
$$\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} + \overrightarrow{MD} = 4\overrightarrow{MG} \Rightarrow |\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} + \overrightarrow{MD}| = |4\overrightarrow{MG}| = 4MG.$$
Vậy $|\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} + \overrightarrow{MD}|$ bé nhất khi $MG$ bé nhất $\Leftrightarrow M \equiv G$.

## Bài toán II

Cho tam giác $ABC$ có $I$ là tâm đường tròn nội tiếp. Chứng minh:
$$a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0}$$
(trong đó $a = BC, b = CA, c = AB$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/241/figures/fig-12-tam-giac-tam-noi-tiep-i.svg' | relative_url }}" alt="Tam giác ABC có tâm đường tròn nội tiếp I và phân giác AD">
  <figcaption>Hình 2 — Tâm đường tròn nội tiếp $I$ của tam giác $ABC$</figcaption>
</figure>

**Lời giải:** Gọi $D$ là chân đường phân giác góc $A$ trên $BC$. Theo tính chất đường phân giác ta có:
$$\overrightarrow{DB} = -\frac{c}{b}\overrightarrow{DC} \Leftrightarrow \overrightarrow{IB} - \overrightarrow{ID} = -\frac{c}{b}(\overrightarrow{IC} - \overrightarrow{ID}) \Leftrightarrow b\overrightarrow{IB} + c\overrightarrow{IC} = (b + c)\overrightarrow{ID}.$$

Lại có $BI$ là phân giác góc $DBA$ nên:
$$\overrightarrow{ID} = -\frac{BD}{BA}\overrightarrow{IA}.$$

Mặt khác:
$$\frac{DB}{DC} = \frac{c}{b} \Rightarrow \frac{DB}{c} = \frac{DC}{b} = \frac{DB + DC}{c + b} = \frac{a}{b + c} \Rightarrow DB = \frac{ac}{b + c} \Rightarrow \frac{DB}{BA} = \frac{a}{b + c}.$$

Vậy $\overrightarrow{ID} = -\dfrac{a}{b + c}\overrightarrow{IA}$. Do đó $b\overrightarrow{IB} + c\overrightarrow{IC} = -a\overrightarrow{IA}$, hay:
$$a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0}.$$

Từ những bài toán cơ bản trên, để vận dụng thích hợp làm phương pháp giải toán như thế nào ta đi vào các ví dụ cụ thể.

## Ví dụ 1

Cho tứ diện $ABCD$. $I$ là trung điểm $AB$, $J$ là trung điểm $CD$, $M$ là điểm thuộc $AC$, $N$ là điểm thuộc $BD$ sao cho $\dfrac{MA}{MC} = \dfrac{NB}{ND}$. Chứng minh $I, J, M, N$ thuộc cùng một mặt phẳng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/241/figures/fig-13-tu-dien-dong-phang-ijmn.svg' | relative_url }}" alt="Tứ diện ABCD với các điểm I, J, M, N đồng phẳng">
  <figcaption>Hình 3 — Bốn điểm $I, J, M, N$ đồng phẳng</figcaption>
</figure>

**Lời giải:** Ta có $\overrightarrow{AC} = k\overrightarrow{AM}$ (vì $M \in AC$) và $\overrightarrow{BD} = h\overrightarrow{BN}$ (vì $N \in BD$). Từ giả thiết $\dfrac{MA}{MC} = \dfrac{NB}{ND} \Rightarrow h = k$.

Theo câu b) của Bài toán I thì:
$$2\overrightarrow{IJ} = \overrightarrow{AC} + \overrightarrow{BD} = k\overrightarrow{AM} + k\overrightarrow{BN}$$
$$\Rightarrow \overrightarrow{IJ} = \frac{k}{2}(\overrightarrow{AM} + \overrightarrow{BN}) = \frac{k}{2}(\overrightarrow{AI} + \overrightarrow{IM} + \overrightarrow{BI} + \overrightarrow{IN}) = \frac{k}{2}(\overrightarrow{IM} + \overrightarrow{IN})$$
(vì $\overrightarrow{AI} + \overrightarrow{BI} = \vec{0}$). Đẳng thức này chứng tỏ $\overrightarrow{IJ}, \overrightarrow{IM}, \overrightarrow{IN}$ đồng phẳng $\Rightarrow I, J, M, N$ đồng phẳng.

## Ví dụ 2

Cho tứ diện $ABCD$. Tìm $M$ sao cho $MA^2 + MB^2 + MC^2 + MD^2$ bé nhất.

**Lời giải:** Gọi $I$ là trung điểm $AB$, $J$ là trung điểm $CD$, $G$ là trung điểm $IJ$. Ta có $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD} = \vec{0}$ (Bài toán I).

Ta có:
$$MA^2 = (\overrightarrow{MG} + \overrightarrow{GA})^2 = MG^2 + GA^2 + 2\overrightarrow{MG} \cdot \overrightarrow{GA}.$$

Tương tự:
$$MB^2 = MG^2 + GB^2 + 2\overrightarrow{MG} \cdot \overrightarrow{GB},$$
$$MC^2 = MG^2 + GC^2 + 2\overrightarrow{MG} \cdot \overrightarrow{GC},$$
$$MD^2 = MG^2 + GD^2 + 2\overrightarrow{MG} \cdot \overrightarrow{GD}.$$

Cộng bốn đẳng thức trên:
$$MA^2 + MB^2 + MC^2 + MD^2 = 4MG^2 + GA^2 + GB^2 + GC^2 + GD^2 + 2\overrightarrow{MG} \cdot (\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD})$$
$$= 4MG^2 + GA^2 + GB^2 + GC^2 + GD^2 \ge GA^2 + GB^2 + GC^2 + GD^2.$$

Dấu "$=$" xảy ra khi $M \equiv G$. Vậy $MA^2 + MB^2 + MC^2 + MD^2$ bé nhất khi $M \equiv G$.

## Ví dụ 3

Cho tam giác $ABC$, $I$ là tâm vòng tròn nội tiếp. Chứng minh rằng:
$$\frac{IA^2}{bc} + \frac{IB^2}{ca} + \frac{IC^2}{ab} = 1.$$

**Lời giải:** Ta có $a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0} \Rightarrow (a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC})^2 = 0$, hay:
$$a^2 IA^2 + b^2 IB^2 + c^2 IC^2 + 2ab\overrightarrow{IA}\cdot\overrightarrow{IB} + 2ac\overrightarrow{IA}\cdot\overrightarrow{IC} + 2bc\overrightarrow{IB}\cdot\overrightarrow{IC} = 0.$$

Mà theo tích vô hướng của 2 vectơ:
$$2\overrightarrow{IA}\cdot\overrightarrow{IB} = IA^2 + IB^2 - AB^2,$$
$$2\overrightarrow{IA}\cdot\overrightarrow{IC} = IA^2 + IC^2 - AC^2,$$
$$2\overrightarrow{IB}\cdot\overrightarrow{IC} = IB^2 + IC^2 - BC^2.$$

Thay vào đẳng thức trên:
$$a^2 IA^2 + b^2 IB^2 + c^2 IC^2 + ab(IA^2 + IB^2 - c^2) + ac(IA^2 + IC^2 - b^2) + bc(IB^2 + IC^2 - a^2) = 0$$
$$\Leftrightarrow (a^2 + ab + ac)IA^2 + (b^2 + ab + bc)IB^2 + (c^2 + ac + bc)IC^2 - (abc^2 + acb^2 + bca^2) = 0$$
$$\Leftrightarrow a(a + b + c)IA^2 + b(a + b + c)IB^2 + c(a + b + c)IC^2 - abc(a + b + c) = 0$$
$$\Leftrightarrow (a + b + c)(aIA^2 + bIB^2 + cIC^2 - abc) = 0.$$

Do $a + b + c \ne 0 \Rightarrow aIA^2 + bIB^2 + cIC^2 = abc$. Chia cả hai vế cho $abc$:
$$\frac{IA^2}{bc} + \frac{IB^2}{ca} + \frac{IC^2}{ab} = 1. \qquad (\text{đpcm})$$

## Ví dụ 4

Cho hình hộp $ABCD.A'B'C'D'$. Tìm $M$ trên $AC$ và $N$ trên $DC'$ sao cho $MN \parallel BD'$. Tính tỷ số $\dfrac{MN}{BD'}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/241/figures/fig-14-hinh-hop-abcda1b1c1d1.svg' | relative_url }}" alt="Hình hộp ABCD.A'B'C'D' với M trên AC, N trên DC' sao cho MN song song BD'">
  <figcaption>Hình 4 — Hình hộp $ABCD.A'B'C'D'$</figcaption>
</figure>

**Lời giải:** Đặt $\overrightarrow{AM} = x\overrightarrow{AC}$, $\overrightarrow{DN} = y\overrightarrow{DC'}$. Điều kiện $MN \parallel BD'$ được viết lại:
$$\overrightarrow{MN} = z\overrightarrow{BD'}. \qquad (*)$$

Đặt $\overrightarrow{BA} = \vec{a}$, $\overrightarrow{BC} = \vec{b}$, $\overrightarrow{BB'} = \vec{c}$ ($\vec{a}, \vec{b}, \vec{c}$ không đồng phẳng). Ta có:
$$\overrightarrow{BD'} = \vec{a} + \vec{b} + \vec{c}, \qquad \overrightarrow{MN} = \overrightarrow{BN} - \overrightarrow{BM}.$$

Từ $\overrightarrow{DN} = y\overrightarrow{DC'}$ ta có:
$$\overrightarrow{BN} - \overrightarrow{BD} = y(\overrightarrow{BC'} - \overrightarrow{BD}) \Rightarrow \overrightarrow{BN} = (\vec{a} + \vec{b}) + y\big(\vec{b} + \vec{c} - (\vec{a} + \vec{b})\big) = (1 - y)\vec{a} + \vec{b} + y\vec{c}.$$

Từ $\overrightarrow{AM} = x\overrightarrow{AC}$ ta có:
$$\overrightarrow{BM} - \overrightarrow{BA} = x(\overrightarrow{BC} - \overrightarrow{BA}) \Rightarrow \overrightarrow{BM} = \vec{a} + x(\vec{b} - \vec{a}) = (1 - x)\vec{a} + x\vec{b}.$$

Do đó:
$$\overrightarrow{MN} = (x - y)\vec{a} + (1 - x)\vec{b} + y\vec{c}.$$

Thay vào $(*)$ ta có $(x - y)\vec{a} + (1 - x)\vec{b} + y\vec{c} = z(\vec{a} + \vec{b} + \vec{c})$. Do $\vec{a}, \vec{b}, \vec{c}$ không đồng phẳng nên:
$$\begin{cases} x - y - z = 0 \\ 1 - x - z = 0 \\ y - z = 0 \end{cases} \Rightarrow \begin{cases} x = \dfrac{2}{3} \\ y = \dfrac{1}{3} \\ z = \dfrac{1}{3}. \end{cases}$$

Vậy $M$ cần xác định bởi $\overrightarrow{AM} = \dfrac{2}{3}\overrightarrow{AC}$, $N$ xác định bởi $\overrightarrow{DN} = \dfrac{1}{3}\overrightarrow{DC'}$, và $\dfrac{MN}{BD'} = |z| = \dfrac{1}{3}$.

## Ví dụ 5

*(Khai triển 2 bài toán của Phạm Bảo trong báo số 2/1995; Đề 149 tuyển sinh Đại học)*

Cho hình chóp $SABCD$ có đáy $ABCD$ là hình bình hành. Gọi $K$ là trung điểm của $SC$. Mặt phẳng qua $AK$ cắt các cạnh $SB, SD$ lần lượt tại $M$ và $N$. Chứng minh rằng:
$$\frac{SB}{SM} + \frac{SD}{SN} = 3.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/241/figures/fig-15-hinh-chop-sabcd.svg' | relative_url }}" alt="Hình chóp SABCD đáy hình bình hành tâm H, K trung điểm SC, mặt phẳng qua AK cắt SB, SD tại M, N">
  <figcaption>Hình 5 — Hình chóp $SABCD$ và mặt phẳng $(AMKN)$</figcaption>
</figure>

**Lời giải:** Đặt $\dfrac{SB}{SM} = x$, $\dfrac{SD}{SN} = y$. Gọi $H = AC \cap BD$ và $I = SH \cap AK$.

Do $M, I, N$ thẳng hàng nên:
$$\overrightarrow{SI} = \alpha\overrightarrow{SM} + \beta\overrightarrow{SN} \qquad (\text{trong đó } \alpha + \beta = 1). \qquad (1)$$

Do $K, H$ là trung điểm của $SC$ và $AC$ nên $I$ là trọng tâm $\triangle SAC \Rightarrow \dfrac{SH}{SI} = \dfrac{3}{2} \Rightarrow \overrightarrow{SI} = \dfrac{2}{3}\overrightarrow{SH}$.

Mà $2\overrightarrow{SH} = \overrightarrow{SB} + \overrightarrow{SD}$, thay vào $(1)$ ta có:
$$\frac{2}{3}\cdot\frac{1}{2}(\overrightarrow{SB} + \overrightarrow{SD}) = \alpha\cdot\frac{1}{x}\overrightarrow{SB} + \beta\cdot\frac{1}{y}\overrightarrow{SD} \Leftrightarrow \left(\frac{\alpha}{x} - \frac{1}{3}\right)\overrightarrow{SB} + \left(\frac{\beta}{y} - \frac{1}{3}\right)\overrightarrow{SD} = \vec{0}.$$

Vì $\overrightarrow{SB}, \overrightarrow{SD}$ khác phương nên:
$$\begin{cases} \dfrac{\alpha}{x} - \dfrac{1}{3} = 0 \\[6pt] \dfrac{\beta}{y} - \dfrac{1}{3} = 0 \end{cases} \Rightarrow \begin{cases} \alpha = \dfrac{1}{3}x \\[6pt] \beta = \dfrac{1}{3}y. \end{cases}$$

Mà $\alpha + \beta = 1 \Rightarrow \dfrac{1}{3}(x + y) = 1 \Rightarrow x + y = 3$. Vậy $\dfrac{SB}{SM} + \dfrac{SD}{SN} = 3$.

## Đề nghị bạn đọc tự giải tiếp

Trang báo có hạn, tôi xin bạn đọc tìm tòi phát hiện thêm những ý giải toán sau các ví dụ này:

- **Bài toán 1.** Cho tam giác $ABC$, gọi $H$ là giao điểm 3 đường cao. Tìm các số $\alpha, \beta, \gamma$ sao cho $\alpha\overrightarrow{HA} + \beta\overrightarrow{HB} + \gamma\overrightarrow{HC} = \vec{0}$.
- **Bài toán 2.** Tìm tập hợp những điểm $M$ của mặt phẳng $(ABC)$ sao cho $MA^2 - 2MB^2 + 3MC^2 = k^2$ ($k$ hằng số). Mở rộng ra không gian, tìm những điểm $M$ đối với tứ diện $ABCD$.
- **Bài toán 3.** Cho tam giác $ABC$. Gọi $I$ là tâm vòng tròn bàng tiếp góc $A$. Chứng minh rằng có hệ thức $-a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0}$.
- **Bài toán 4.** Cho tam giác $ABC$, $I$ là tâm vòng tròn nội tiếp. Chứng minh rằng:
$$\frac{IA \cdot IB \cdot IC}{aIA^2 + bIB^2 + cIC^2} \le \frac{1}{3}\sqrt{3}.$$

Các bạn thử tìm xem nếu tâm nội tiếp này là tâm mặt cầu nội tiếp của tứ diện thì ta có được hệ thức như thế nào? Còn có hệ thức nào tương tự như tâm nội tiếp nhưng đối với trực tâm? Giao điểm 3 đường trung trực (tức tâm vòng tròn ngoại tiếp) ta có được hệ thức như thế nào? Chúc các bạn may mắn thành công!
