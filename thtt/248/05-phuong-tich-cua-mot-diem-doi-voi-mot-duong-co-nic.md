---
layout: thtt_article
title: "Phương tích của một điểm đối với một đường cô-nic"
slug: "05-phuong-tich-cua-mot-diem-doi-voi-mot-duong-co-nic"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Đạo Phương"
issue: 248
month: "02"
year: 1998
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/248/05-phuong-tich-cua-mot-diem-doi-voi-mot-duong-co-nic/
---

Các bạn đã được làm quen với các đường cô-nic qua sách giáo khoa.

Trong bài viết này tôi xin giới thiệu một tính chất khác của ba đường cô-nic đã được các nhà toán học nghiên cứu và ứng dụng. Đó là phương tích của một điểm đối với một đường cô-nic. Ta đã biết khi tâm sai $e$ của ba đường cô-nic tiến tới $0$ thì các đường này suy biến về một đường tròn. Đối với đường tròn $(\mathcal{C})$ tâm $O$ bán kính $R$, một đường thẳng chuyển động $\Delta$ luôn đi qua một điểm cố định $M$, cắt $(\mathcal{C})$ tại hai điểm $A, B$, phương tích của điểm $M$ đối với $(\mathcal{C})$ là:
$$\wp_M/(\mathcal{C}) = \overline{MA} \cdot \overline{MB} = MO^2 - R^2 = \text{không đổi}.$$

$\wp_M/(\mathcal{C})$ là một đại lượng đại số, có giá trị dương, âm, bằng không tùy theo điểm $M$ ở ngoài, trong hoặc ở trên $(\mathcal{C})$.

Vậy trong trường hợp tổng quát, liệu đối với đường cô-nic $(\Gamma)$ có phương tích của một điểm cố định $M$ đối với $(\Gamma)$ hay không, đại lượng đó là đại lượng nào, vì sao đại lượng này là không đổi đối với $M$ và $(\Gamma)$ đã chọn?

## I. Phương tích của một điểm $M$ đối với một đường cô-nic $(\Gamma)$

Trên mặt phẳng cho đường cô-nic $(\Gamma)$, tiêu điểm $F$, đường chuẩn $(D)$ ứng với $F$. $\Delta$ là một đường thẳng chuyển động luôn qua một điểm cố định $M$, cắt $(\Gamma)$ tại $A$ và $B$, hợp với trục tiêu của cô-nic góc $\alpha$, $0 \le \alpha \le \pi$ (trục tiêu là đường thẳng qua $F$ vuông góc với $(D)$). Phương tích của điểm $M$ đối với cô-nic $(\Gamma)$ là:
$$\wp_M/(\Gamma) = \overline{MA} \cdot \overline{MB}(1 - e^2\cos^2\alpha) = \overline{MF}^2 - e^2\overline{MH}^2 = \text{không đổi}.$$

$e$ là tâm sai của cô-nic, $H$ là hình chiếu vuông góc của $M$ trên $(D)$. Trong phần tiếp theo ta sẽ chứng minh, với $M$ và $(\Gamma)$ đã cho, đại lượng $\wp_M/(\Gamma)$ không đổi và $\overline{MA} \cdot \overline{MB}(1 - e^2\cos^2\alpha) = \overline{MF}^2 - e^2\overline{MH}^2$.

## II. Phương trình của cô-nic $(\Gamma)$ đối với tiêu điểm $F$ và đường chuẩn $(D)$ ứng với $F$

Trên mặt phẳng cho điểm $F$ cố định và đường thẳng $(D)$ cố định không qua $F$, ta tìm quỹ tích các điểm $P$ sao cho tỉ số khoảng cách từ $P$ đến $F$ và đến $(D)$ bằng một số không đổi.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/248/figures/fig-05-conic-dinh-nghia.svg' | relative_url }}" alt="Đường cô-nic với tiêu điểm F và đường chuẩn (D)">
  <figcaption>Thiết lập hệ trục tọa độ cho đường cô-nic $(\Gamma)$</figcaption>
</figure>

Gọi $I$ là hình chiếu vuông góc của $P$ trên $(D)$ và $e$ là số không đổi. Ta tìm quỹ tích của $P$ sao cho $\dfrac{PF}{PI} = e = \text{không đổi}$ ($e > 0$). Gọi $K$ là hình chiếu của $F$ trên $(D)$. Đặt $KF = p$. Chọn điểm $O$ trên đường thẳng $KF$ sao cho $\dfrac{\overline{OF}}{\overline{OK}} = -e$ (như vậy $O$ là điểm quỹ tích vì $\dfrac{OF}{OK} = e$).

Lập hệ trục tọa độ vuông góc Đề-các $Oxy$, trục hoành $Ox$ chứa $KF$, chiều dương từ $K$ đến $F$, trục tung $Oy$ vuông góc với $Ox$ tại $O$.

Từ $\dfrac{\overline{OF}}{\overline{OK}} = -e$ ta được $\overline{OF} = \dfrac{pe}{1 + e}$ và $\overline{OK} = \dfrac{-p}{1 + e}$; tọa độ của $F$ là $F\left(\dfrac{pe}{1 + e};\; 0\right)$, của $K$ là $K\left(\dfrac{-p}{1 + e};\; 0\right)$. Gọi $x, y$ là tọa độ của điểm $P$, ta có:
$$\overline{PI} = -\left(x + \frac{p}{1 + e}\right) \quad \text{và} \quad \overline{PF}^2 = \left(x - \frac{pe}{1 + e}\right)^2 + y^2.$$

Từ $\dfrac{PF}{PI} = e$ ta được $\overline{PF}^2 = e^2\overline{PI}^2 \Leftrightarrow$
$$\left(x - \frac{pe}{1 + e}\right)^2 + y^2 = e^2\left(x + \frac{p}{1 + e}\right)^2$$
$$\Leftrightarrow (1 - e^2)x^2 - 2pex + y^2 = 0. \qquad (1)$$

$(1)$ là phương trình quỹ tích của $P$:
- **a) Nếu $e = 1$:** $(1) \Leftrightarrow y^2 = 2px$, quỹ tích là một parabol.
- **b) Nếu $0 < e \ne 1$:** Tịnh tiến hệ trục tọa độ $Oxy$, lấy $W\left(\dfrac{pe}{1 - e^2};\; 0\right)$ làm gốc hệ trục mới $WXY$, công thức tịnh tiến hệ trục là:
$$\begin{cases} x = X + \dfrac{pe}{1 - e^2} \\ y = Y \end{cases}$$
khi đó $(1)$ trở thành:
$$\frac{X^2}{\left(\dfrac{pe}{1 - e^2}\right)^2} + \frac{Y^2}{\dfrac{p^2 e^2}{1 - e^2}} = 1. \qquad (2)$$

Với hệ trục mới $WXY$:
- Nếu $0 < e < 1$: $(2)$ là phương trình chính tắc của một elip.
- Nếu $e > 1$: $(2)$ là phương trình chính tắc của một hypebol.

Do đó $(1)$ được gọi chung là phương trình của ba đường cô-nic $(\Gamma)$ (theo tâm sai $e$ và tham số tiêu $p$).

## III. Giá trị của $\wp_M/(\Gamma)$

Đường thẳng $\Delta$ có một véctơ chỉ phương là $\vec{u}_\Delta = (\cos\alpha, \sin\alpha)$. Phương trình tham số của $(\Delta)$ là:
$$(\Delta):\; \begin{cases} x = x_0 + t\cos\alpha \\ y = y_0 + t\sin\alpha \end{cases} \quad (x_0, y_0 \text{ là tọa độ của điểm } M).$$

Xét điểm $M'$ chạy trên $\Delta$. Giá trị của $\overline{MM'} = t$ (tham số). Khi $M'$ ở $A$ và ở $B$ ta có $\overline{MA} = t_A$, $\overline{MB} = t_B$.

Tọa độ của $A$ và $B$ là nghiệm của hệ:
$$\begin{cases} (1 - e^2)x^2 - 2pex + y^2 = 0 \\ x = x_0 + t\cos\alpha \\ y = y_0 + t\sin\alpha \end{cases}$$

Thay giá trị của $x, y$ từ $(\Delta)$ vào $(\Gamma)$ ta được phương trình bậc hai (ẩn $t$):
$$(1 - e^2\cos^2\alpha)t^2 + 2[(1 - e^2)x_0\cos\alpha - pe\cos\alpha + y_0\sin\alpha]t + (1 - e^2)x_0^2 - 2pex_0 + y_0^2 = 0. \qquad (3)$$

Vì theo giả thiết $(\Delta)$ cắt $(\Gamma)$ tại hai điểm $A, B$ nên phương trình $(3)$ có hai nghiệm $t_A, t_B$. Theo định lí Viét ta được:
$$t_A \cdot t_B = \frac{(1 - e^2)x_0^2 - 2pex_0 + y_0^2}{1 - e^2\cos^2\alpha}.$$

Do đó:
$$\overline{MA} \cdot \overline{MB}(1 - e^2\cos^2\alpha) = (1 - e^2)x_0^2 - 2pex_0 + y_0^2.$$

Vậy:
$$\wp_M/(\Gamma) = \overline{MA} \cdot \overline{MB}(1 - e^2\cos^2\alpha) = (1 - e^2)x_0^2 - 2pex_0 + y_0^2.$$

Bạn đọc để ý rằng kết quả này tương tự với phương tích của điểm $M(x_0, y_0)$ đối với đường tròn $(\mathcal{C}): x^2 + y^2 + 2Ax + 2By + C = 0$ ($A^2 + B^2 - C > 0$) là $\wp_M/(\mathcal{C}) = x_0^2 + y_0^2 + 2Ax_0 + 2By_0 + C$.

Bây giờ ta chứng minh $\wp_M/(\Gamma) = \overline{MF}^2 - e^2\overline{MH}^2$.

Gọi $J$ là giao điểm của $MH$ với trục $Oy$. Ta có $\overline{MH} = \overline{MJ} + \overline{JH} = -x_0 + \overline{OK} = -x_0 - \dfrac{p}{1 + e}$. Do đó:
$$\overline{MF}^2 - e^2\overline{MH}^2 = \left(x_0 - \frac{pe}{1 + e}\right)^2 + y_0^2 - e^2\left(x_0 + \frac{p}{1 + e}\right)^2 = (1 - e^2)x_0^2 - 2pex_0 + y_0^2.$$

Vậy:
$$\wp_M/(\Gamma) = \overline{MA} \cdot \overline{MB}(1 - e^2\cos^2\alpha) = \overline{MF}^2 - e^2\overline{MH}^2 = (1 - e^2)x_0^2 - 2pex_0 + y_0^2 = \text{không đổi}.$$

## IV. Một vài ứng dụng

### a) Bài toán về tứ giác nội tiếp
Cho cô-nic $(\Gamma)$. Qua một điểm $M$ có hai cát tuyến $\Delta_1$ và $\Delta_2$. Hai đường thẳng này cắt $(\Gamma)$ theo thứ tự ở $A, B$ và $C, D$. Chứng minh điều kiện cần và đủ để tứ giác $ABCD$ nội tiếp là $\Delta_1, \Delta_2$ nghiêng đều trên trục tiêu.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/248/figures/fig-05-tu-giac-noi-tiep.svg' | relative_url }}" alt="Hai cát tuyến cắt cô-nic tạo tứ giác nội tiếp">
  <figcaption>Hình vẽ mục IV.a</figcaption>
</figure>

**Giải.** $\Delta_1, \Delta_2$ hợp với trục tiêu $OF$ các góc $\alpha_1, \alpha_2$. Phương tích của giao điểm $M$ đối với $(\Gamma)$ là:
$$\wp_M/(\Gamma) = \overline{MA} \cdot \overline{MB}(1 - e^2\cos^2\alpha_1) = \overline{MC} \cdot \overline{MD}(1 - e^2\cos^2\alpha_2). \qquad (4)$$

Nếu tứ giác $ABCD$ nội tiếp thì $\overline{MA} \cdot \overline{MB} = \overline{MC} \cdot \overline{MD}$, do đó $\cos^2\alpha_1 = \cos^2\alpha_2$. Từ đó ta được $\alpha_1 = \alpha_2$ hoặc $\alpha_1 = \pi - \alpha_2$. Loại bỏ trường hợp $\alpha_1 = \alpha_2$ ta được $\alpha_1 = \pi - \alpha_2$. Điều ngược lại cũng đúng.

Vậy tứ giác $ABCD$ nội tiếp $\Leftrightarrow \Delta_1, \Delta_2$ nghiêng đều trên trục tiêu.

### b) Bài toán Newton
Cho cô-nic $(\Gamma)$ và hai đường thẳng cắt nhau $D_1, D_2$. Một góc $MUV$ chuyển động sao cho cạnh $MU$ và cạnh $MV$ cắt $(\Gamma)$ và sao cho $MU \parallel D_1$; $MV \parallel D_2$. Gọi các giao điểm của $MU, MV$ với $(\Gamma)$ là $A, B$ và $C, D$. Chứng minh $\dfrac{\overline{MA} \cdot \overline{MB}}{\overline{MC} \cdot \overline{MD}} = \text{không đổi}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/248/figures/fig-05-newton.svg' | relative_url }}" alt="Minh họa bài toán Newton">
  <figcaption>Hình vẽ bài toán Newton</figcaption>
</figure>

**Giải.** $D_1$ và $D_2$ hợp với trục tiêu các góc $\alpha_1$ và $\alpha_2$ không đổi. Ta có:
$$\wp_M/(\Gamma) = \overline{MA} \cdot \overline{MB}(1 - e^2\cos^2\alpha_1) = \overline{MC} \cdot \overline{MD}(1 - e^2\cos^2\alpha_2).$$

Do đó:
$$\frac{\overline{MA} \cdot \overline{MB}}{\overline{MC} \cdot \overline{MD}} = \frac{1 - e^2\cos^2\alpha_2}{1 - e^2\cos^2\alpha_1} = \text{không đổi}.$$

### c) Bài toán Mac-Laurin
Cho cô-nic $(\Gamma)$ và hai điểm cố định $A_1, A_2$; $\Delta_1$ và $\Delta_2$ là hai đường thẳng chuyển động luôn song song với nhau, $\Delta_1$ qua $A_1$, $\Delta_2$ qua $A_2$. $\Delta_1, \Delta_2$ cắt $(\Gamma)$ tại $B_1, C_1$ và $B_2, C_2$. Chứng minh $\dfrac{\overline{A_1B_1} \cdot \overline{A_1C_1}}{\overline{A_2B_2} \cdot \overline{A_2C_2}} = \text{không đổi}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/248/figures/fig-05-maclaurin.svg' | relative_url }}" alt="Minh họa bài toán Mac-Laurin">
  <figcaption>Hình vẽ bài toán Mac-Laurin</figcaption>
</figure>

**Giải.** $\Delta_1, \Delta_2$ cùng hợp với trục tiêu góc $\alpha$. Ta có:
$$\wp_{A_1}/(\Gamma) = \overline{A_1B_1} \cdot \overline{A_1C_1}(1 - e^2\cos^2\alpha), \qquad \wp_{A_2}/(\Gamma) = \overline{A_2B_2} \cdot \overline{A_2C_2}(1 - e^2\cos^2\alpha).$$

Vì $\wp_{A_1}/(\Gamma)$; $\wp_{A_2}/(\Gamma)$ là các số không đổi nên:
$$\frac{\overline{A_1B_1} \cdot \overline{A_1C_1}(1 - e^2\cos^2\alpha)}{\overline{A_2B_2} \cdot \overline{A_2C_2}(1 - e^2\cos^2\alpha)} = \text{không đổi}, \quad \text{do đó } \frac{\overline{A_1B_1} \cdot \overline{A_1C_1}}{\overline{A_2B_2} \cdot \overline{A_2C_2}} = \text{không đổi}.$$

### d) Bài toán C. Michel + Cliffort
Cho cô-nic $(\Gamma)$ có tâm là $O$. $A$ là một điểm cố định. Một đường thẳng $\Delta$ chuyển động luôn qua $A$ cắt $(\Gamma)$ ở $B$ và $C$; $d$ là một đường kính của $(\Gamma)$ song song với $\Delta$ cắt $(\Gamma)$ ở $B_0$ và $C_0$. Chứng minh $\dfrac{\overline{AB} \cdot \overline{AC}}{\overline{OB_0}^2} = \text{không đổi}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/248/figures/fig-05-michel-cliffort.svg' | relative_url }}" alt="Minh họa bài toán C. Michel và Cliffort">
  <figcaption>Hình vẽ bài toán C. Michel + Cliffort</figcaption>
</figure>

**Giải.** $\Delta$ và $d$ cùng hợp với trục tiêu góc $\alpha$. Ta có:
$$\wp_A/(\Gamma) = \overline{AB} \cdot \overline{AC}(1 - e^2\cos^2\alpha) \quad \text{và} \quad \wp_O/(\Gamma) = \overline{OB_0} \cdot \overline{OC_0}(1 - e^2\cos^2\alpha) = -\overline{OB_0}^2(1 - e^2\cos^2\alpha).$$

Do đó:
$$\frac{\overline{AB} \cdot \overline{AC}}{\overline{OB_0}^2} = -\frac{\wp_A/(\Gamma)}{\wp_O/(\Gamma)} = \text{không đổi}.$$

### e) Bài toán Michel
Cho cô-nic $(\Gamma)$, tâm $O$, không phải là hypebol vuông góc, $A$ là một điểm cố định, $d_1$ và $d_2$ là hai đường thẳng chuyển động luôn qua $A$ và luôn vuông góc với nhau cắt $(\Gamma)$ theo thứ tự ở $B_1, C_1$ và $B_2, C_2$. Chứng minh:
$$\frac{1}{\overline{AB_1} \cdot \overline{AC_1}} + \frac{1}{\overline{AB_2} \cdot \overline{AC_2}} = \text{không đổi}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/248/figures/fig-05-michel.svg' | relative_url }}" alt="Minh họa bài toán Michel">
  <figcaption>Hình vẽ bài toán Michel</figcaption>
</figure>

**Giải.** Ta có:
$$\wp_A/(\Gamma) = \overline{AB_1} \cdot \overline{AC_1}(1 - e^2\cos^2\alpha) \qquad (1)$$
với $\alpha$ là góc hợp bởi $d_1$ và trục tiêu.

Do $d_1 \perp d_2$ nên $d_2$ hợp với trục tiêu góc $\left(\dfrac{\pi}{2} - \alpha\right)$, ta có:
$$\wp_A/(\Gamma) = \overline{AB_2} \cdot \overline{AC_2}(1 - e^2\sin^2\alpha). \qquad (2)$$

Từ $(1)$ và $(2)$ ta được:
$$\frac{1}{\overline{AB_1} \cdot \overline{AC_1}} + \frac{1}{\overline{AB_2} \cdot \overline{AC_2}} = \frac{1 - e^2\cos^2\alpha + 1 - e^2\sin^2\alpha}{\wp_A/(\Gamma)} = \frac{2 - e^2}{\wp_A/(\Gamma)} = \text{không đổi}.$$

Ta được đpcm với điều kiện $e \ne \sqrt{2}$, tức $(\Gamma)$ không phải là hypebol vuông góc.
