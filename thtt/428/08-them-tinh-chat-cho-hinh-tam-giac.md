---
layout: thtt_article
title: "Thêm tính chất cho hình tam giác"
slug: "08-them-tinh-chat-cho-hinh-tam-giac"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Hồ Quang Vinh (Hà Nội)"
issue: 428
month: "02"
year: 2013
magazine_pages: "12–15"
pages: "12–15"
lang: vi
permalink: /thtt/428/08-them-tinh-chat-cho-hinh-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/428/photos/header-tim-hieu-sau-them.webp' | relative_url }}" alt="Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

Trong bài viết này chúng tôi giới thiệu thêm một số tính chất thú vị trong hình tam giác xoay quanh **Công thức Euler** (còn gọi là **Công thức Pedal**).

## I. Công thức Euler

Cho tam giác $ABC$ và điểm $M$ nằm trong tam giác. Gọi $M_a, M_b, M_c$ theo thứ tự là hình chiếu vuông góc của $M$ lên $BC, CA, AB$; $O, R$ là tâm và bán kính đường tròn ngoại tiếp $\triangle ABC$. Khi đó

$$OM^2 = R^2 - 4R^2\left(\frac{S_{M_aM_bM_c}}{S_{ABC}}\right). \tag{1}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/428/figures/fig-08-hinh-1.svg' | relative_url }}" alt="Hình 1 — Chứng minh công thức Euler (Pedal)">
  <figcaption>Hình 1</figcaption>
</figure>

**Chứng minh.**
*Cách 1.* Kéo dài $MA$ cắt $(O)$ tại $D$ (h. 1). Dùng định lí sin cho $\triangle MM_bM_c$ và $\triangle MM_cM_a$ có $M_bM_c = MA\sin A$, $M_cM_a = MB\sin B$. Lại có $\widehat{M_bM_cM_a} = \widehat{MBD}$ và $MB\sin\widehat{MBD} = MD\sin C$, suy ra

$$S_{M_aM_bM_c} = \frac{1}{2}MA\cdot MD\sin A\sin B\sin C = \frac{1}{2}(R^2 - OM^2)\cdot\frac{abc}{8R^3}.$$

Vì $S_{ABC} = \dfrac{abc}{4R}$ nên rút ra (1).

*Cách 2.* Dùng công thức tâm tỉ cự $OM^2 = R^2(1 - 4\lambda_1\lambda_2\sin^2 C - 4\lambda_2\lambda_3\sin^2 A - 4\lambda_3\lambda_1\sin^2 B)$ $(*)$ với $\sum_{i=1}^3 \lambda_i = 1$ (xem THTT số 376, tháng 10/2008). Chọn $\lambda_1 = \dfrac{r_a}{h_a}, \lambda_2 = \dfrac{r_b}{h_b}, \lambda_3 = \dfrac{r_c}{h_c}$ (h. 2), thay vào $(*)$ thu được đúng (1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/428/figures/fig-08-hinh-2.svg' | relative_url }}" alt="Hình 2 — Cách chứng minh thứ hai dùng tọa độ tỉ cự">
  <figcaption>Hình 2</figcaption>
</figure>

*Nhận xét.* (1) đúng với mọi $M$ nằm trong $(O; R)$ ($OM^2 < R^2$). Nếu $M$ nằm ngoài $(O; R)$ ($OM^2 > R^2$) thì

$$OM^2 = R^2 + 4R^2\left(\frac{S_{M_aM_bM_c}}{S_{ABC}}\right). \tag{2}$$

## II. Một số kí hiệu và hệ thức quen thuộc

Với tam giác $ABC$ ($BC = a, CA = b, AB = c$, các góc $\alpha, \beta, \gamma$), gọi $O, I, E, N, L, G, H, J$ lần lượt là tâm ngoại tiếp, tâm nội tiếp, tâm đường tròn Euler, điểm Nagel, điểm Lemoine, trọng tâm, trực tâm, điểm Gergonne; $K$ là tâm bàng tiếp góc $A$ (bán kính $r_a$); và bộ hình chiếu tương ứng là $(O_a, O_b, O_c)$, $(I_a, I_b, I_c)$, ..., $(K_a, K_b, K_c)$. Ta có các hệ thức quen thuộc (xem THTT số 376):

$$\begin{aligned}
OG^2 &= R^2 - \frac{1}{9}(a^2 + b^2 + c^2) & (3) \\
OH^2 &= 9R^2 - (a^2 + b^2 + c^2) & (4) \\
OI^2 &= R^2 - 2Rr & (5) \\
OK^2 &= R^2 + 2Rr_a & (6) \\
OJ^2 &= R^2 - \frac{4p^2r(r + R)}{(4R + r)^2} & (7) \\
ON^2 &= (R - 2r)^2 & (8) \\
OL^2 &= R^2 - \frac{3a^2b^2c^2}{(a^2 + b^2 + c^2)^2}. & (9)
\end{aligned}$$

## III. Một số hệ thức trong tam giác

Thay $M$ lần lượt bởi các điểm đặc biệt vào (1) hoặc (2) và đối chiếu với (3)–(9), ta thu được:

- **Kết quả 1** ($M \equiv O$): $S_{ABC} = 4S_{O_aO_bO_c}$.
- **Kết quả 2** ($M \equiv I$): $\dfrac{S_{I_aI_bI_c}}{S_{ABC}} = \dfrac{r}{2R}$.
- **Kết quả 3** ($M \equiv G$): $\dfrac{S_{G_aG_bG_c}}{S_{ABC}} = \dfrac{a^2 + b^2 + c^2}{36R^2}$.
- **Kết quả 4** ($M \equiv H$):
  1) Nếu $\triangle ABC$ nhọn: $\dfrac{S_{H_aH_bH_c}}{S_{ABC}} = \dfrac{a^2 + b^2 + c^2}{4R^2} - 2$.
  2) Nếu $\triangle ABC$ tù: $\dfrac{S_{H_aH_bH_c}}{S_{ABC}} = 2 - \dfrac{a^2 + b^2 + c^2}{4R^2}$.
- **Kết quả 5** ($M \equiv E$, với $\overrightarrow{OE} = \dfrac{3}{2}\overrightarrow{OG}$): $\dfrac{S_{E_aE_bE_c}}{S_{ABC}} = \dfrac{a^2 + b^2 + c^2}{16R^2} - \dfrac{5}{16}$ *(nguyên bản in $-\frac{5}{6}$, kiểm tra trực tiếp từ $OE^2 = \frac{9}{4}R^2 - \frac{1}{4}(a^2+b^2+c^2)$ cho $\frac{a^2+b^2+c^2}{16R^2} - \frac{5}{16}$).*
- **Kết quả 6** ($M \equiv J$): $\dfrac{S_{J_aJ_bJ_c}}{S_{ABC}} = \dfrac{p^2r(r + R)}{R^2(4R + r)^2}$.
- **Kết quả 7** ($M \equiv L$): $\dfrac{S_{L_aL_bL_c}}{S_{ABC}} = \dfrac{3a^2b^2c^2}{4R^2(a^2 + b^2 + c^2)^2}$.
- **Kết quả 8** ($M \equiv K$): $\dfrac{S_{K_aK_bK_c}}{S_{ABC}} = \dfrac{r_a}{2R}$.
- **Kết quả 9** ($M \equiv N$): $\dfrac{S_{N_aN_bN_c}}{S_{ABC}} = \dfrac{r}{R}\left(1 - \dfrac{r}{R}\right)$.

### Điểm Brocard và Kết quả 10

Trong $\triangle ABC$ có đúng hai điểm Brocard $B_1, B_2$ sao cho $\widehat{BCB_1} = \widehat{CAB_1} = \widehat{ABB_1} = \omega_1$ (h. 3) và góc đối xứng $\omega_2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/428/figures/fig-08-hinh-3.svg' | relative_url }}" alt="Hình 3 — Điểm Brocard B1 và góc Brocard ω1">
  <figcaption>Hình 3</figcaption>
</figure>

Đặt $AB_1 = x, BB_1 = y, CB_1 = z$. Dùng định lí sin cho các tam giác $AB_1C, CB_1B, BB_1A$ thu được

$$x = \frac{c\sin\omega_1}{\sin\alpha}, \quad y = \frac{a\sin\omega_1}{\sin\beta}, \quad z = \frac{b\sin\omega_1}{\sin\gamma},$$

và tỉ số diện tích $\lambda_1 = \dfrac{\sin^2\omega_1}{\sin^2\gamma}$, $\lambda_2 = \dfrac{\sin^2\omega_1}{\sin^2\alpha}$, $\lambda_3 = \dfrac{\sin^2\omega_1}{\sin^2\beta}$. Từ $\lambda_1 + \lambda_2 + \lambda_3 = 1$ rút ra

$$4R^2\sin^2\omega_1 = \frac{a^2b^2c^2}{a^2b^2 + b^2c^2 + c^2a^2}, \qquad OB_1^2 = R^2(1 - 4\sin^2\omega_1).$$

- **Kết quả 10** ($M \equiv B_1$):

$$\frac{S_{B_{1a}B_{1b}B_{1c}}}{S_{ABC}} = \sin^2\omega_1 = \frac{a^2b^2c^2}{4R^2(a^2b^2 + b^2c^2 + c^2a^2)}.$$

*Vấn đề mở cho bạn đọc:* Hãy thử sắp xếp thứ tự diện tích của $10$ tam giác hình chiếu nói trên theo quan hệ $\le$ hoặc $\ge$.

## IV. Bài tập đề nghị

Chứng minh rằng với mọi tam giác $ABC$:
1. $S_{G_aG_bG_c} = \dfrac{4S_{ABC}^3(a^2 + b^2 + c^2)}{9a^2b^2c^2}$;
2. $S_{L_aL_bL_c} = \dfrac{48S_{ABC}^3}{a^2 + b^2 + c^2}$;
3. $S_{ABC}^2 \le \dfrac{9a^2b^2c^2}{16(a^2 + b^2 + c^2)}$;
4. $S_{ABC} \le \dfrac{1}{4\sqrt{3}}(a^2 + b^2 + c^2)$.
5. Chứng minh lại định lí về đường thẳng R. Simson.
6. Chứng minh góc Brocard $\omega_1$ thỏa mãn $\sin\omega_1 \ge 2\left(\dfrac{r}{R}\right)^2$.
7. Giả sử $M$ nằm trong $\triangle ABC$ sao cho $\widehat{MAB} = \widehat{MBC} = \widehat{MCA} = \omega$. Chứng minh:
   a) $\cot\omega = \cot A + \cot B + \cot C$;
   b) $\sin^3\omega = \sin(A - \omega)\sin(B - \omega)\sin(C - \omega)$;
   c) Xác định giá trị lớn nhất của góc $\omega$ thỏa mãn câu a).
