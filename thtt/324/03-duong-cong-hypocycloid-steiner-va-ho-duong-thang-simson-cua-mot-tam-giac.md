---
layout: thtt_article
title: "Đường cong Hypocycloid Steiner và họ đường thẳng Simson của một tam giác"
slug: "03-duong-cong-hypocycloid-steiner-va-ho-duong-thang-simson-cua-mot-tam-giac"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Trần Đình Viện (Hà Nội)"
issue: 324
month: "06"
year: 2004
magazine_pages: "3–4"
pages: "3–4"
lang: vi
permalink: /thtt/324/03-duong-cong-hypocycloid-steiner-va-ho-duong-thang-simson-cua-mot-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/324/photos/banner-tim-hieu-sau.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm toán học sơ cấp">
</figure>

Bạn đọc Lê Đức Anh, học sinh lớp 11T, THPT Lam Sơn Thanh Hóa viết thư hỏi tôi cách chứng minh một định lí được nêu trong bài *"Jacob Steiner — nhà toán học lớn"* của tác giả Nguyễn Văn Thiêm đăng trong THTT số tháng 2–2002.

*Đường cong Hy-pô-xy-clô-it Stây-ne* $(\mathscr{H})$ là quỹ tích của điểm $M$ xác định trên đường tròn bán kính $r$ khi đường tròn này lăn không trượt mà luôn luôn tiếp xúc trong với đường tròn cố định tâm $O$ bán kính $R = 3r$.

**Định lí:** *Đường cong Hy-pô-xy-clô-it Stây-ne tiếp xúc với tất cả các đường thẳng Sim-sơn của một tam giác đều nội tiếp trong đường tròn bán kính $R_1 = 2r$.*

Dưới đây xin trình bày chứng minh định lí nêu trên. Hình minh họa ở bìa 1.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/324/figures/bia1-hypocycloid-steiner.svg' | relative_url }}" alt="Đường cong Hypocycloid Steiner và đường thẳng Simson của tam giác đều ABC">
  <figcaption>Minh họa đường cong Hypocycloid Steiner $(\mathscr{H})$ nội tiếp đường tròn $(\mathscr{C}')$ bán kính $3r$ và đường thẳng Simson $EFG$ của điểm $D$ trên đường tròn $(\mathscr{C})$ ngoại tiếp tam giác đều $ABC$ bán kính $2r$ (Hình bìa 1)</figcaption>
</figure>

### 1. Phương trình đường cong $(\mathscr{H})$

Trong mặt phẳng với hệ trục tọa độ Đề-các vuông góc $Oxy$ kí hiệu $(\mathscr{C})$ là đường tròn tâm $O$ bán kính $2r$. $(\mathscr{C})$ cắt $Ox$ tại $A$. Tam giác đều $ABC$ nội tiếp trong $(\mathscr{C})$ có các đỉnh $A(2r; 0)$, $B(-r; r\sqrt{3})$, $C(-r; -r\sqrt{3})$. Điểm $D(x_1, y_1)$ trên đường tròn ngoại tiếp $\triangle ABC$ có tọa độ

$$\begin{cases} x_1 = 2r\cos t \\ y_1 = 2r\sin t \end{cases} \qquad (1)$$

với $t \in \mathbb{R}$ là số đo (bằng rad) của góc $(\overrightarrow{OA}, \overrightarrow{OD})$. Gọi $E, F, G$ theo thứ tự là hình chiếu vuông góc của $D$ lên các cạnh $BC, CA, AB$ thì $E, F, G$ thẳng hàng. Khi đó đường thẳng qua $E, F, G$ là đường thẳng Sim-sơn của tam giác $ABC$ ứng với $D$. Khi $D$ chạy trên $(\mathscr{C})$ ta được một họ đường thẳng Sim-sơn của tam giác với $t$ là tham số, kí hiệu là $(S_D)$. Kí hiệu $(\mathscr{C}')$ là đường tròn tâm $O$ bán kính $R = 3r$. $(\mathscr{C}')$ cắt trục $Ox$ tại $A'(3r; 0)$.

Đường cong Hy-pô-xy-clô-it Stây-ne $(\mathscr{H})$ đã định nghĩa ở trên nội tiếp trong $(\mathscr{C}')$ có phương trình theo tham số $t \in \mathbb{R}$ là (xem THTT số 320 tháng 2/2004):

$$\begin{cases} x = r(2\cos t + \cos 2t) \\ y = r(2\sin t - \sin 2t) \end{cases} \qquad (2)$$

Ba đỉnh của $(\mathscr{H})$ là

$$A'(3r; 0), \quad B'\left(-\frac{3r}{2}; \frac{3r\sqrt{3}}{2}\right), \quad C'\left(-\frac{3r}{2}; -\frac{3r\sqrt{3}}{2}\right).$$

Mỗi giá trị của tham số $t$ xác định một điểm $M(x(t); y(t))$ thuộc đường cong $(\mathscr{H})$ và một điểm $D(x_1(t); y_1(t))$ trên đường tròn ngoại tiếp $\triangle ABC$, nghĩa là mỗi điểm $D$ tương ứng với một điểm $M$ và ngược lại.

Khi $t = 2k\pi$ thì $D$ trùng với điểm $A$, $M$ trùng với điểm $A'$ và lúc đó đường thẳng Sim-sơn là trục hoành $OA$, tiếp xúc với đường cong $(\mathscr{H})$. Sau đây ta xét $t \ne 2k\pi$.

### 2. Phương trình đường thẳng Sim-sơn của $D$ đối với tam giác $ABC$

Ta tìm được tọa độ của $E(e_1, e_2)$, $F(f_1, f_2)$, $G(g_1, g_2)$ là:

$$\begin{cases} e_1 = -r \\ e_2 = y_1 \end{cases} \qquad \begin{cases} f_1 = \dfrac{2r + 3x_1 + \sqrt{3}y_1}{4} \\[6pt] f_2 = \dfrac{\sqrt{3}}{3}(f_1 - 2r) \end{cases} \qquad \begin{cases} g_1 = \dfrac{2r + 3x_1 - \sqrt{3}y_1}{4} \\[6pt] g_2 = -\dfrac{\sqrt{3}}{3}(g_1 - 2r) \end{cases}$$

Suy ra phương trình đường thẳng Sim-sơn $(S_D)$ của $D$ ($D$ khác $A$) đối với tam giác $ABC$ là:

$$(1 - \cos t)(x + r) + \sin t (y - 2r\sin t) = 0 \qquad (3)$$

### 3. Phương trình tiếp tuyến của $(\mathscr{H})$ tại $M$

Nếu tại điểm $M(x_t, y_t)$ ứng với giá trị $t$ là điểm thuộc $(\mathscr{H})$ mà $x_t = x(t)$, $y_t = y(t)$ thỏa mãn $(2)$ có đạo hàm $x'(t)$, $y'(t)$ và các giá trị đạo hàm này không đồng thời bằng không thì vectơ chỉ phương của tiếp tuyến với đường cong tại $M$ là $\vec{v}(x'(t); y'(t))$.

Suy ra phương trình tiếp tuyến của $(\mathscr{H})$ tại $M(t)$ với $t \ne 2k\pi$ là:

$$(\cos t - \cos 2t)(x - x_t) + (\sin t + \sin 2t)(y - y_t) = 0 \qquad (4)$$

với $\begin{cases} x_t = x(t) \\ y_t = y(t) \end{cases}$ thỏa mãn $(2)$.

Qua một số phép biến đổi lượng giác ta chứng minh được (với $t \ne 2k\pi$):

$$\frac{1 - \cos t}{\cos t - \cos 2t} = \frac{\sin t}{\sin t + \sin 2t} \qquad (5)$$

Thay $(5)$ vào $(4)$ và biến đổi ta được $(3)$.

Như vậy định lí nêu trên đã được chứng minh.

**Cách phát biểu khác của định lí:**

*Bao hình của họ đường thẳng Sim-sơn của tam giác đều $ABC$ nội tiếp trong đường tròn tâm $O$ bán kính $2r$ là đường Hy-pô-xy-clô-it Stây-ne $(\mathscr{H})$ có phương trình $(2)$.*

### Các trường hợp đặc biệt

- Khi $t = \pm \dfrac{2\pi}{3} + 2k\pi$, điểm $D$ trùng với đỉnh của tam giác, đường thẳng Sim-sơn của tam giác $ABC$ ứng với $D$ chính là các đường phân giác trong của góc ở đỉnh $B, C$; các đường thẳng này tiếp xúc với $(\mathscr{H})$ tại các đỉnh $B', C'$ tương ứng.
- Khi $t = \dfrac{\pi}{3} + 2k\pi$, các cạnh của tam giác $ABC$ là các đường thẳng Sim-sơn của tam giác và tiếp xúc với $(\mathscr{H})$ tại trung điểm của mỗi cạnh.

*Câu hỏi mở:* Các bạn hãy tìm xem có tồn tại tam giác nào nội tiếp trong đường tròn tâm $O$ bán kính $R$ mà tất cả các đường thẳng Sim-sơn của nó tiếp xúc với đường cong Hy-pô-xy-clô-it Stây-ne của điểm $M$ chạy trên đường tròn bán kính $r$ lăn không trượt và luôn tiếp xúc trong với đường tròn cố định tâm $O$ bán kính $R = 3r$?
