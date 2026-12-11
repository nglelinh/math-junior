---
layout: thtt_article
title: "Giải trí toán học: Giải đáp bài «Dựng tiếp tuyến» — Bài toán cây thước ngắn"
slug: "16-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Bình Phương, Võ Kim Huệ"
issue: 274
month: "04"
year: 2000
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/274/16-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/274/photos/banner-giai-tri.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

## Giải đáp bài «Dựng tiếp tuyến»

Bài này có nhiều cách dựng: Bạn *Trần Bá Hậu*, 11A, khối PTCT trường ĐHSP Vinh, Nghệ An, đã đưa ra cách dựng đơn giản hơn cả dựa vào định lí Pascal «Ba giao điểm của $3$ cặp cạnh đối diện của một hình lục giác nội tiếp thì thẳng hàng». Trong trường hợp đặc biệt ta có bài toán sau:

**Bài toán:** Cho ngũ giác $ABCDM$ nội tiếp đường tròn tâm $O$ sao cho tia $BA$ và tia $DM$ cắt nhau tại $E$, tia $AM$ và tia $CD$ cắt nhau tại $F$. Chứng minh rằng $E, F, K$ thẳng hàng, trong đó $K$ là giao điểm của đường thẳng $BC$ với tiếp tuyến qua $M$.

**Chứng minh (hình 1).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/274/figures/fig-16-dung-tiep-tuyen-h1.svg' | relative_url }}" alt="Hình 1: Ngũ giác nội tiếp ABCDM và bốn điểm thẳng hàng E, H, F, K">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $H$ là giao điểm của các đường tròn ngoại tiếp $\triangle AME$ và $\triangle CMK$.

Ta có: $\angle EHM + \angle MHK = \angle BAM + \angle BCM = 180^\circ \implies$ Ba điểm $E, H, K$ thẳng hàng. $(1)$

$$\begin{aligned}
\angle AHC &= \angle AHM + \angle MHC = \angle AEM + \angle MKC \\
&= \frac{1}{2}(\text{sđc}\,BC + \text{sđc}\,CD - \text{sđc}\,AM) + \frac{1}{2}(\text{sđc}\,MA + \text{sđc}\,AB - \text{sđc}\,MD - \text{sđc}\,CD) \\
&= \frac{1}{2}(\text{sđc}\,AB + \text{sđc}\,BC - \text{sđc}\,MD) = \angle AFC
\end{aligned}$$
$\implies$ Tứ giác $AHFC$ nội tiếp. $(2)$

*(Kí hiệu $\text{sđc}$ là số đo cung nhỏ.)*

Từ $(2)$ có $\angle EHA + \angle AHF = \angle EMA + (180^\circ - \angle ACF) = \angle EMA + \angle AMD = 180^\circ \implies$ Ba điểm $E, H, F$ thẳng hàng. $(3)$

Từ $(1), (3)$ rút ra bốn điểm $E, H, F, K$ thẳng hàng (đpcm).

Từ bài toán trên suy ra cách dựng 1.

**Cách dựng 1.**
- Lấy $4$ điểm $A, B, C, D$ phân biệt và khác $M$ trên đường tròn thỏa mãn giả thiết bài toán.
- Dựng giao điểm $K'$ của $2$ đường thẳng $BC$ và $EF$ (có thể chọn điểm $D$ để không xảy ra $BC \parallel EF$).
- Kẻ đường thẳng $K'M$ thì $K'M$ là tiếp tuyến vì $K' \equiv K$.

Chú ý rằng trong cách dựng này ta không cần biết tâm đường tròn.

**Cách dựng 2 (hình 2).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/274/figures/fig-16-dung-tiep-tuyen-h2.svg' | relative_url }}" alt="Hình 2: Dựng tiếp tuyến KM qua ba đường kính MN, AB, CD">
  <figcaption>Hình 2</figcaption>
</figure>

- Dựng ba đường kính $MN, AB, CD$ sao cho $A, M, D$ cùng thuộc một nửa đường tròn.
- $AB$ cắt $MC$ và $DN$ lần lượt ở $P$ và $Q$.
- Đường thẳng $NP$ cắt đường tròn tại $E$.
- Hai đường thẳng $AB$ và $DE$ cắt nhau tại $K$.

Các bạn hãy chứng minh rằng $KM$ là tiếp tuyến của đường tròn.

*Các bạn có đáp án tốt:* Nguyễn Hoài Vũ (Vĩnh Phúc), Nguyễn Xuân Tiến (Bắc Giang), Đặng Xuân Hiệp, Nguyễn Hữu Chung (Hà Nội), Vũ Hải Hà (Thái Bình), Phạm Hồng Quân (Hải Dương), Đặng Chung Kiên (Hải Phòng), Bùi Đăng Tài, Trương Bình Nguyên, Lê Mạnh Linh (Nghệ An), Nguyễn Quốc Chiến (Bà Rịa – Vũng Tàu). — *Bình Phương*

## Bài toán cây thước ngắn

Làm thế nào để sử dụng chỉ một cây thước thẳng và bút chì để vẽ được đoạn thẳng nối hai điểm đã cho mà dài hơn thước?

*(Võ Kim Huệ, Cần Thơ)*
