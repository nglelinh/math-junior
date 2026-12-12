---
layout: thtt_article
title: "Một số lưu ý khi giải đề thi tuyển sinh Đại học khối A năm 2002 (Tiếp theo kì trước)"
slug: "05-mot-so-luu-y-khi-giai-de-thi-tuyen-sinh-dh-khoi-a-2002-tiep"
section: "Chuẩn bị thi vào Đại học"
author: "Đặng Thanh Hải – Nguyễn Anh Dũng"
issue: 302
month: "08"
year: 2002
magazine_pages: "5–7, 9"
pages: "5–7, 9"
lang: vi
permalink: /thtt/302/05-mot-so-luu-y-khi-giai-de-thi-tuyen-sinh-dh-khoi-a-2002-tiep/
---

## Câu IV

### 1) Hình học không gian

Cho hình chóp tam giác đều $SABC$ đỉnh $S$, có độ dài cạnh đáy bằng $a$. Gọi $M$ và $N$ lần lượt là các trung điểm của các cạnh $SB$ và $SC$. Tính theo $a$ diện tích tam giác $AMN$, biết rằng mặt phẳng $(AMN)$ vuông góc với mặt phẳng $(SBC)$.

**Hướng dẫn giải.** Vì $SABC$ là hình chóp tam giác đều nên $\triangle SAB = \triangle SAC \implies AM = AN$. Gọi $F$ là trung điểm của $BC$, $SF$ cắt $MN$ tại $E$ (h.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/302/figures/hinh-1-hinh-chop-sabc.svg' | relative_url }}" alt="Hình 1: Hình chóp tam giác đều SABC">
  <figcaption>Hình 1</figcaption>
</figure>

Ta có $MN$ là đường trung bình của $\triangle SBC$ cân và $E$ là trung điểm của $MN$. Vì $\triangle AMN$ cân với đáy $MN$ nên $AE \perp MN$. Lại do $\text{mp}(AMN) \perp \text{mp}(SBC)$, suy ra $AE \perp SF$ (1). Mặt khác $\dfrac{SE}{SF} = \dfrac{SM}{SB} = \dfrac{1}{2}$ (2). Từ (1), (2) suy ra $SA = AF = \dfrac{a\sqrt{3}}{2}$.

Xét $\triangle SBF$ vuông có $SF^2 = SB^2 - BF^2 = SA^2 - BF^2 = \dfrac{a^2}{2} \implies SF = \dfrac{a}{\sqrt{2}} \implies SE = \dfrac{a}{2\sqrt{2}}$.

Xét $\triangle SAE$ vuông có $AE^2 = SA^2 - SE^2 = \dfrac{3a^2}{4} - \dfrac{a^2}{8} = \dfrac{5a^2}{8} \implies AE = \dfrac{a\sqrt{10}}{4}$.

- *Cách 1 (tính theo công thức $S_\triangle = ah_a/2$):*
$$S_{AMN} = \frac{MN \cdot AE}{2} = \frac{1}{2} \cdot \frac{a}{2} \cdot \frac{a\sqrt{10}}{4} = \frac{a^2\sqrt{10}}{16} \text{ (đvdt)}.$$
- *Cách 2 (tính theo công thức hình chiếu $S' = S\cos\alpha$):* Gọi $H$ là tâm $\triangle ABC$ đều và $M_1, N_1$ lần lượt là trung điểm của $HB, HC$. Khi đó $\triangle AM_1 N_1$ là hình chiếu của $\triangle AMN$ lên $\text{mp}(ABC)$. Qua $A$ kẻ đường thẳng $d \parallel BC \implies d \parallel MN$ thì $d$ là giao tuyến của hai mặt phẳng $(ABC)$ và $(AMN)$, mà $AE \perp d$ và $AF \perp d$ nên góc $\widehat{EAF}$ là góc phẳng nhị diện tạo bởi 2 mặt phẳng $(ABC)$ và $(AMN)$. Theo công thức tính diện tích hình chiếu ta có:
$$S_{AM_1 N_1} = S_{AMN} \cdot \cos\widehat{EAF} = S_{AMN} \cdot \frac{AE}{AF} \implies S_{AMN} = \frac{AF}{AE} \cdot \frac{M_1 N_1}{2} \cdot AK = \frac{2\sqrt{3}}{\sqrt{10}} \cdot \frac{a}{4} \cdot \frac{5a\sqrt{3}}{12} = \frac{a^2\sqrt{10}}{16} \text{ (đvdt)}.$$

### 2) Hình học giải tích trong không gian

Trong không gian với hệ tọa độ Đêcac vuông góc $Oxyz$ cho hai đường thẳng:
$$\Delta_1 : \begin{cases} x - 2y + z - 4 = 0 \\ x + 2y - 2z + 4 = 0 \end{cases} \quad \text{và} \quad \Delta_2 : \begin{cases} x = 1 + t \\ y = 2 + t \\ z = 1 + 2t. \end{cases}$$
a) Viết phương trình mặt phẳng $(P)$ chứa đường thẳng $\Delta_1$ và song song với đường thẳng $\Delta_2$.
b) Cho điểm $M(2; 1; 4)$. Tìm tọa độ điểm $H$ thuộc đường thẳng $\Delta_2$ sao cho đoạn thẳng $MH$ có độ dài nhỏ nhất.

**Hướng dẫn giải.**

a) *Cách 1 (sử dụng chùm mặt phẳng):* Vì $\text{mp}(P)$ đi qua $\Delta_1$ nên có dạng $\lambda(x - 2y + z - 4) + \mu(x + 2y - 2z + 4) = 0$ ($\lambda^2 + \mu^2 \ne 0$), hay $(\lambda + \mu)x + (-2\lambda + 2\mu)y + (\lambda - 2\mu)z - 4\lambda + 4\mu = 0$. Vectơ pháp tuyến $\vec{n} = (\lambda + \mu,\; -2\lambda + 2\mu,\; \lambda - 2\mu)$. Đường thẳng $\Delta_2$ có vectơ chỉ phương $\vec{u} = (1, 1, 2)$. Do $\Delta_2 \parallel \text{mp}(P)$ nên $\vec{n} \cdot \vec{u} = 0 \implies \lambda = \mu \ne 0$, ta được $2x - z = 0$ (1).

*Lưu ý 1:* Ta cần kiểm tra $\Delta_2 \not\subset \text{mp}(P)$: thay $x = 1 + t,\; z = 1 + 2t$ vào vế trái (1) được $2(1 + t) - (1 + 2t) = 1 \ne 0\; (\forall t)$, chứng tỏ $\Delta_2 \parallel \text{mp}(P)$. Vậy $\text{mp}(P): 2x - z = 0$.

*Cách 2:* $\Delta_1$ đi qua $A\left(\dfrac{4}{3}, 0, \dfrac{8}{3}\right)$ và có VTCP $\vec{v} = (2, 3, 4)$. $\Delta_2$ đi qua $B(1, 2, 1)$ và có VTCP $\vec{u} = (1, 1, 2)$. Khi đó $\vec{m} = [\vec{u}, \vec{v}] = (-2, 0, 1)$, $[\vec{u}, \vec{v}] \cdot \overrightarrow{AB} = -1 \ne 0$ nên $\Delta_1, \Delta_2$ chéo nhau. Mặt phẳng $(P)$ qua $A$ nhận $\vec{m}$ làm VTPT có PT $2x - z = 0$.

b) *Cách 1:* $MH$ nhỏ nhất $\iff MH \perp \Delta_2$. Dựng $\text{mp}(Q)$ qua $M(2, 1, 4)$ vuông góc $\Delta_2$ có PT $x + y + 2z - 11 = 0$. Giao điểm $H$ của $\Delta_2$ và $(Q)$ là $H(2, 3, 3)$, $\min MH = \sqrt{5}$.

*Cách 2:* Do $H \in \Delta_2$ nên $H(1 + t,\; 2 + t,\; 1 + 2t)$, từ đó $MH^2 = (t - 1)^2 + (t + 1)^2 + (2t - 3)^2 = 6t^2 - 12t + 11 \ge 5 \implies MH \ge \sqrt{5}$. Đẳng thức xảy ra $\iff t = 1$, lúc đó $H(2, 3, 3)$.

## Câu V

### 1) Hình học giải tích phẳng

Trong mặt phẳng với hệ tọa độ Đêcac vuông góc $Oxy$, xét tam giác $ABC$ vuông tại $A$, phương trình đường thẳng $BC$ là $\sqrt{3}x - y - \sqrt{3} = 0$, các đỉnh $A$ và $B$ thuộc trục hoành và bán kính đường tròn nội tiếp bằng $2$. Tìm tọa độ trọng tâm $G$ của tam giác $ABC$.

**Hướng dẫn giải.** *Cách 1:* Vì $B$ là giao điểm của $BC$ với trục hoành nên $B(1, 0)$. Đường thẳng $BC$ có PT $y = \sqrt{3}x - \sqrt{3}$ với hệ số góc $\sqrt{3}$ suy ra trong $\triangle ABC$ thì $\widehat{B} = 60^\circ,\; \widehat{C} = 30^\circ,\; \widehat{A} = 90^\circ$. Giả sử $A(a, 0) \implies C(a, \sqrt{3}a - \sqrt{3})$ (h.2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/302/figures/hinh-2-tam-giac-vuong-oxy.svg' | relative_url }}" alt="Hình 2: Tam giác vuông ABC trong mặt phẳng Oxy">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có $AB = r\left(\cot\dfrac{A}{2} + \cot\dfrac{B}{2}\right)$ hay $|a - 1| = 2(1 + \sqrt{3})$.
- Với $a - 1 = 2(1 + \sqrt{3})$ thì $A(2\sqrt{3} + 3, 0),\; B(1, 0),\; C(2\sqrt{3} + 3, 6 + 2\sqrt{3})$, suy ra $G_1\left(\dfrac{7 + 4\sqrt{3}}{3},\; \dfrac{6 + 2\sqrt{3}}{3}\right)$.
- Với $a - 1 = -2(1 + \sqrt{3})$ thì $A(-2\sqrt{3} - 1, 0),\; B(1, 0),\; C(-2\sqrt{3} - 1, -6 - 2\sqrt{3})$, suy ra $G_2\left(\dfrac{-1 - 4\sqrt{3}}{3},\; \dfrac{-6 - 2\sqrt{3}}{3}\right)$.

*Cách 2:* Lập PT đường phân giác trong góc $A$ ($y = -x + a$) và góc $B$ ($y = \dfrac{\sqrt{3}}{3}x - \dfrac{\sqrt{3}}{3}$) để tìm tâm đường tròn nội tiếp $I\left(\dfrac{1 + \sqrt{3}a}{1 + \sqrt{3}},\; \dfrac{a - 1}{1 + \sqrt{3}}\right)$, rồi dùng $d(I, Ox) = 2$ tìm được $a$.

### 2) Nhị thức Niu-tơn

Cho khai triển nhị thức
$$\left(2^{\frac{x - 1}{2}} + 2^{-\frac{x}{3}}\right)^n = C_n^0 \left(2^{\frac{x - 1}{2}}\right)^n + C_n^1 \left(2^{\frac{x - 1}{2}}\right)^{n-1}\left(2^{-\frac{x}{3}}\right) + \dots + C_n^n \left(2^{-\frac{x}{3}}\right)^n$$
($n$ là số nguyên dương). Biết rằng trong khai triển đó $C_n^3 = 5C_n^1$ và số hạng thứ tư bằng $20n$, tìm $n$ và $x$.

**Hướng dẫn giải.** Từ $C_n^3 = 5C_n^1 \implies \dfrac{(n - 1)(n - 2)}{6} = 5 \implies n = 7$. Từ điều kiện số hạng thứ tư:
$$C_7^3 \left(2^{\frac{x - 1}{2}}\right)^4 \left(2^{-\frac{x}{3}}\right)^3 = 140 \iff 2^{x - 2} = 4 \iff x = 4.$$
Vậy $n = 7,\; x = 4$.

## Bài tập luyện tập thêm

**BT1.** Cho hình chóp tam giác đều $SABC$ đỉnh $S$ có các góc phẳng tại đỉnh $S$ đều bằng $\alpha$ ($0 < \alpha < 90^\circ$), cạnh bên hình chóp bằng $b$. Gọi $M, N$ lần lượt là trung điểm của $SB, SC$. Tính diện tích tam giác $AMN$ theo $b$ và $\alpha$.
*(ĐS: $S_{AMN} = \dfrac{b^2\sqrt{(9 - 7\cos\alpha)(1 - \cos\alpha)}}{8}$. Cho $\cos\alpha = \dfrac{1}{3}$ và $b = \dfrac{a\sqrt{3}}{2}$ ta có kết quả câu IV.1).*

**BT2.** Cho hình chóp tam giác đều $SABC$, cạnh đáy bằng $a$, các cạnh bên nghiêng đều trên đáy một góc $\alpha$. Một mặt phẳng qua $A$, song song với $BC$, tạo với $\text{mp}(ABC)$ một góc $\beta$ ($0 < \beta < \alpha$) cắt $SB, SC$ tại $M, N$. Tính diện tích tam giác $AMN$ theo $a, \alpha, \beta$.
*(Gợi ý giải: $S_{AM_1 N_1} = S_{AMN} \cdot \cos\beta$; theo ĐL Ta-lét $\dfrac{M_1 N_1}{BC} = \dfrac{SE}{SF} = \dfrac{S_{ASE}}{S_{ASF}} = \dfrac{AE\sin(\alpha - \beta)}{AF\sin\alpha} = \dfrac{\sin\widehat{AFE}}{\sin\widehat{AEF}} \cdot \dfrac{\sin(\alpha - \beta)}{\sin\alpha} = \dfrac{\sin(\alpha - \beta)}{\sin(\alpha + \beta)}$).*

**BT3.** Cho hình chóp tứ giác đều $SABCD$, cạnh đáy bằng $a$. Các mặt bên nghiêng đều trên đáy một góc $\alpha$. Một mặt phẳng $(P)$ qua $AB$ và tạo với $\text{mp}(ABCD)$ một góc $\beta$ ($0 < \beta < \alpha$) cắt $SC, SD$ lần lượt tại $M$ và $N$.
a) Hãy xác định dạng của tứ giác $ABMN$.
b) Tìm diện tích tứ giác $ABMN$ theo $a, \alpha, \beta$.
*(ĐS: a) $ABMN$ là hình thang cân; b) $S_{ABMN} = \dfrac{a^2\sin^2\alpha \cos\beta}{\sin^2(\alpha + \beta)}$).*
