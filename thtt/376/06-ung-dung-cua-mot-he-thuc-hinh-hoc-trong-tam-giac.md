---
layout: thtt_article
title: "Ứng dụng của một hệ thức hình học trong tam giác"
slug: "06-ung-dung-cua-mot-he-thuc-hinh-hoc-trong-tam-giac"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Hồ Quang Vinh (Hà Nội)"
issue: 376
month: "10"
year: 2008
magazine_pages: "8–10, 13"
pages: "8–10, 13"
lang: vi
permalink: /thtt/376/06-ung-dung-cua-mot-he-thuc-hinh-hoc-trong-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/376/photos/muc-tim-hieu-sau-them.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

Trong bài báo này chúng tôi giới thiệu một số hệ thức hình học giúp xác định dễ dàng khoảng cách từ tâm đường tròn ngoại tiếp tam giác đến các điểm đặc biệt: *trọng tâm, trực tâm, tâm đường tròn nội tiếp, tâm bàng tiếp, điểm Gergonne, điểm Nagel (Naghen), điểm Lemoine*.

Trong tam giác $ABC$, kí hiệu $a = BC, b = AC, c = AB$; $\alpha = \widehat{BAC}, \beta = \widehat{ABC}, \gamma = \widehat{ACB}$; $p$ là nửa chu vi; $O, R$ là tâm và bán kính đường tròn ngoại tiếp; $I, r$ là tâm và bán kính đường tròn nội tiếp; $I_a, I_b, I_c$ và $r_a, r_b, r_c$ là tâm và bán kính các đường tròn bàng tiếp; $G, H, J, N, L$ tương ứng là trọng tâm, trực tâm, điểm Gergonne, điểm Nagel, điểm Lemoine.

## I. Một số hệ thức cơ bản

**Mệnh đề 1.** *Giả sử $M$ là một điểm nằm trong tam giác $ABC$. Các đường thẳng $AM, BM, CM$ cắt các cạnh $BC, CA, AB$ theo thứ tự tại $A_1, B_1, C_1$. Khi đó*

$$\frac{MA_1}{AA_1}\overrightarrow{MA} + \frac{MB_1}{BB_1}\overrightarrow{MB} + \frac{MC_1}{CC_1}\overrightarrow{MC} = \vec{0}, \qquad (1)$$

*tương đương với*

$$\frac{S_{MBC}}{S_{ABC}}\overrightarrow{OA} + \frac{S_{MAC}}{S_{ABC}}\overrightarrow{OB} + \frac{S_{MAB}}{S_{ABC}}\overrightarrow{OC} = \overrightarrow{OM}. \qquad (2)$$

**Mệnh đề 2.** *Với $M$ bất kì trên mặt phẳng chứa tam giác $ABC$, tồn tại các số thực $\lambda_1, \lambda_2, \lambda_3$ mà $\lambda_1 + \lambda_2 + \lambda_3 = 1$ sao cho*

$$\overrightarrow{OM} = \lambda_1\overrightarrow{OA} + \lambda_2\overrightarrow{OB} + \lambda_3\overrightarrow{OC}. \qquad (3)$$

**Mệnh đề 3.** *Với điều kiện của Mệnh đề 2, ta có hệ thức:*

$$OM^2 = R^2\left(1 - 4\lambda_1\lambda_2\sin^2\widehat{ACB} - 4\lambda_2\lambda_3\sin^2\widehat{BAC} - 4\lambda_3\lambda_1\sin^2\widehat{ABC}\right)$$

*hay là*

$$OM^2 = R^2 - \lambda_1\lambda_2 c^2 - \lambda_2\lambda_3 a^2 - \lambda_3\lambda_1 b^2. \qquad (*)$$

*Chứng minh.* Bình phương vô hướng hai vế của $(3)$:

$$OM^2 = (\lambda_1^2 + \lambda_2^2 + \lambda_3^2)R^2 + 2\lambda_1\lambda_2\overrightarrow{OA}\cdot\overrightarrow{OB} + 2\lambda_2\lambda_3\overrightarrow{OB}\cdot\overrightarrow{OC} + 2\lambda_3\lambda_1\overrightarrow{OC}\cdot\overrightarrow{OA}$$

$$= (\lambda_1 + \lambda_2 + \lambda_3)^2 R^2 - 2R^2\Big((1 - \cos\widehat{AOB})\lambda_1\lambda_2 + (1 - \cos\widehat{BOC})\lambda_2\lambda_3 + (1 - \cos\widehat{COA})\lambda_3\lambda_1\Big)$$

$$= R^2\left(1 - 4\lambda_1\lambda_2\sin^2\widehat{ACB} - 4\lambda_2\lambda_3\sin^2\widehat{BAC} - 4\lambda_3\lambda_1\sin^2\widehat{ABC}\right).$$

Áp dụng định lí sin cho tam giác $ABC$ ta thu được $(*)$.

Các hệ thức bổ trợ trong tam giác $ABC$:
- $S_{ABC} = \dfrac{abc}{4R} = pr = (p - a)r_a = (p - b)r_b = (p - c)r_c$ $(4)$
- $S_{ABC}^2 = p(p - a)(p - b)(p - c) = \dfrac{2a^2b^2 + 2b^2c^2 + 2c^2a^2 - a^4 - b^4 - c^4}{16}$ $(5)$
- $\tan\alpha + \tan\beta + \tan\gamma = \tan\alpha\tan\beta\tan\gamma$ $(6)$
- $\cos\alpha\cos\beta\cos\gamma = \dfrac{1}{4R^2}\left(p^2 - (2R + r)^2\right)$ $(7)$
- $a^2 + b^2 + c^2 = 2p^2 - 2r^2 - 8Rr$ $(8)$
- $a^3 + b^3 + c^3 = 2p(p^2 - 3r^2 - 6Rr)$ $(9)$
- $(p - a)(p - b) + (p - b)(p - c) + (p - c)(p - a) = r(4R + r)$ $(10)$
- $\dfrac{a^2}{p - a} + \dfrac{b^2}{p - b} + \dfrac{c^2}{p - c} = \dfrac{4p(R - r)}{r}$ $(11)$

## II. Khoảng cách từ tâm $O$ đến các điểm đặc biệt

### 1. Khoảng cách từ $O$ đến trọng tâm $G$
Chọn $\lambda_1 = \lambda_2 = \lambda_3 = \dfrac{1}{3}$, từ $(*)$ có:

$$OG^2 = R^2 - \frac{1}{9}(a^2 + b^2 + c^2).$$

### 2. Khoảng cách từ $O$ đến trực tâm $H$
Xét $\triangle ABC$ nhọn (tam giác tù làm tương tự), chọn $\lambda_1 = \dfrac{1}{\tan\beta\tan\gamma}$, $\lambda_2 = \dfrac{1}{\tan\alpha\tan\gamma}$, $\lambda_3 = \dfrac{1}{\tan\alpha\tan\beta}$. Từ $(*)$ và các hệ thức $(4), (5), (7), (8)$ ta được:

$$OH^2 = R^2 - \frac{1}{\tan\alpha\tan\beta\tan\gamma}\left(\frac{c^2}{\tan\gamma} + \frac{a^2}{\tan\alpha} + \frac{b^2}{\tan\beta}\right) = R^2 - 8R^2\cos\alpha\cos\beta\cos\gamma$$

$$= 9R^2 - (a^2 + b^2 + c^2) = R^2(1 - 8\cos\alpha\cos\beta\cos\gamma).$$

Hệ quả: $\sin^2\alpha + \sin^2\beta + \sin^2\gamma = 2 + 2\cos\alpha\cos\beta\cos\gamma$, $\cos\alpha\cos\beta\cos\gamma \le \dfrac{1}{8}$ và $a^2 + b^2 + c^2 \le 9R^2$.

### 3. Khoảng cách từ $O$ đến tâm nội tiếp $I$
Chọn $\lambda_1 = \dfrac{a}{2p}$, $\lambda_2 = \dfrac{b}{2p}$, $\lambda_3 = \dfrac{c}{2p}$, ta thu được công thức Euler:

$$OI^2 = R^2 - \frac{abc(a + b + c)}{4p^2} = R^2 - 2Rr.$$

### 4. Khoảng cách từ $O$ đến các tâm bàng tiếp $I_a, I_b, I_c$
Chọn $\lambda_1 = -\dfrac{a}{2(p - a)}$, $\lambda_2 = \dfrac{b}{2(p - a)}$, $\lambda_3 = \dfrac{c}{2(p - a)}$, ta thu được:

$$OI_a^2 = R^2 + 2Rr_a, \qquad OI_b^2 = R^2 + 2Rr_b, \qquad OI_c^2 = R^2 + 2Rr_c.$$

### 5. Khoảng cách từ $O$ đến điểm Gergonne $J$
Đường tròn nội tiếp tiếp xúc $BC, CA, AB$ tại $A_1, B_1, C_1$; $AA_1, BB_1, CC_1$ đồng quy tại $J$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/376/figures/06-hinh-1.svg' | relative_url }}" alt="Hình 1 — Điểm Gergonne J của tam giác ABC">
  <figcaption>Hình 1</figcaption>
</figure>

Theo **Định lí Van Aubel (Van-Oben)**: $\dfrac{JA}{JA_1} = \dfrac{C_1A}{C_1B} + \dfrac{B_1A}{B_1C} = \dfrac{p - a}{p - b} + \dfrac{p - a}{p - c}$, suy ra $\dfrac{AA_1}{JA_1} = \dfrac{r(4R + r)}{(p - b)(p - c)}$ theo $(10)$. Chọn $\lambda_1 = \dfrac{(p - b)(p - c)}{r(4R + r)}$ và tương tự cho $\lambda_2, \lambda_3$. Thay vào $(*)$ cùng $(8), (9)$ ta thu được:

$$OJ^2 = R^2 - \frac{4p^2r(r + R)}{(4R + r)^2}.$$

### 6. Khoảng cách từ $O$ đến điểm Nagel $N$
Các đường tròn bàng tiếp tiếp xúc $BC, CA, AB$ tại $A_1, B_1, C_1$; $AA_1, BB_1, CC_1$ đồng quy tại $N$. Chọn $\lambda_1 = \dfrac{p - a}{p}$, $\lambda_2 = \dfrac{p - b}{p}$, $\lambda_3 = \dfrac{p - c}{p}$. Theo $(*)$ và $(11)$:

$$ON^2 = R^2 - \frac{(p - a)(p - b)(p - c)}{p^2} \cdot \frac{4p(R - r)}{r} = R^2 - 4r(R - r) = (R - 2r)^2 \Rightarrow ON = R - 2r.$$

### 7. Khoảng cách từ $O$ đến điểm Lemoine $L$
Lấy $C_1, A_1, B_1$ trên $AB, BC, CA$ sao cho $\dfrac{AC_1}{C_1B} = \dfrac{b^2}{a^2}$, $\dfrac{BA_1}{A_1C} = \dfrac{c^2}{b^2}$, $\dfrac{CB_1}{B_1A} = \dfrac{a^2}{c^2}$; các đường đối trung $AA_1, BB_1, CC_1$ đồng quy tại điểm Lemoine $L$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/376/figures/06-hinh-2.svg' | relative_url }}" alt="Hình 2 — Điểm Lemoine L giao của ba đường đối trung">
  <figcaption>Hình 2</figcaption>
</figure>

Theo định lí Van Aubel ta chọn $\lambda_1 = \dfrac{a^2}{a^2 + b^2 + c^2}$, $\lambda_2 = \dfrac{b^2}{a^2 + b^2 + c^2}$, $\lambda_3 = \dfrac{c^2}{a^2 + b^2 + c^2}$, từ $(*)$ ta được:

$$OL^2 = R^2 - \frac{3a^2b^2c^2}{(a^2 + b^2 + c^2)^2}.$$

## III. Bài tập đề nghị
Chứng minh rằng với mỗi tam giác $ABC$, ta có:
1. $GI^2 = \dfrac{1}{9}(3ab + 3ac + 3bc - a^2 - b^2 - c^2) - 4Rr$.
2. a) $2IO \ge IH$; b) $\sqrt{2}\,IO \ge IG$; c) $2IO \ge GH$; d) $OI \ge OG$; e) $3OI \ge OH$.
3. $OJ^2 \ge \dfrac{R(R - 2r)(2R + r)}{2R - r}$.
4. $OL^2 \ge \dfrac{8}{3}\dfrac{R^3(R - 2r)}{(2R - r)^2}$.
5. $\dfrac{OJ}{OI} \ge \dfrac{5OI^2 - ON^2}{3OI^2 + ON^2}$.
6. $\dfrac{OL}{OI} \ge \sqrt[4]{\dfrac{2}{3}}\cdot\dfrac{OI^2}{3OI^2 + ON^2}$.
7. $1 + \cos A\cos B\cos C \ge \sqrt{3}\sin A\sin B\sin C$ *(Hướng dẫn: dùng công thức $OL^2$)*.
