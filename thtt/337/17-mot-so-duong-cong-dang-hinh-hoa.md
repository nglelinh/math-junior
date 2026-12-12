---
layout: thtt_article
title: "Một số đường cong dạng hình hoa"
slug: "17-mot-so-duong-cong-dang-hinh-hoa"
section: "Tìm hiểu sâu thêm"
author: "Trần Đình Viện (Hà Nội)"
issue: 337
month: "07"
year: 2005
magazine_pages: "Bìa 3 & tr. 30"
pages: "Bìa 3 & tr. 30"
lang: vi
permalink: /thtt/337/17-mot-so-duong-cong-dang-hinh-hoa/
---

Tạp chí TH&TT số 305 tháng 11.2002 và số 332 tháng 2.2005 đã giới thiệu với bạn đọc đường cong *Hoa hồng nhiều cánh* có phương trình (PT) tham số đối với hệ tọa độ Đề-Các vuông góc $Oxy$ trong mặt phẳng:

$$\begin{cases} x = 2a\sin(mt)\cos t \\ y = 2a\sin(mt)\sin t \end{cases} \qquad (1)$$

trong đó $a$ là hằng số dương, $m$ là số tự nhiên ($m \ge 2$) cho trước, $t$ là tham số.

Đường cong này có hình dạng một bông hoa $m$ cánh đều nhau nếu $m$ lẻ, hoặc $2m$ cánh đều nhau nếu $m$ chẵn.

Từ đường cong *Hoa hồng nhiều cánh* ta xét một số đường cong tương tự cũng có dạng hình hoa. Để tiện sắp xếp và phân loại chúng, ta gọi đường có PT $(1)$ nói trên là đường *Hoa đơn 1*, kí hiệu là $\mathscr{D}_1$. Dưới đây xin giới thiệu với bạn đọc đường cong *Hoa đơn 2*.

### Đường cong Hoa đơn 2

#### 1. Phương trình

Trong mặt phẳng với hệ tọa độ Đề-Các vuông góc $Oxy$, đường cong có PT tham số:

$$\begin{cases} x = a(1 + \sin(mt))\cos t \\ y = a(1 + \sin(mt))\sin t \end{cases} \qquad (2)$$

trong đó $a$ là hằng số dương, $m$ là số tự nhiên ($m \ge 2$) cho trước, $t$ là tham số, gọi là đường cong *Hoa đơn 2*, kí hiệu là $\mathscr{D}_2$.

Từ PT $(2)$ của đường cong, ta suy ra:
- Chu kì của đường cong $\mathscr{D}_2$ là $T = 2\pi$ (không phân biệt $m$ chẵn hay lẻ).
- $\mathscr{D}_2$ nhận trục tung $Oy$ làm trục đối xứng.

#### 2. Tính chất và hình dạng của đường cong $\mathscr{D}_2$

Trước hết từ $(2)$ ta thấy $x, y$ đồng thời triệt tiêu khi và chỉ khi $1 + \sin(mt) = 0 \Leftrightarrow mt = -\dfrac{\pi}{2} + 2k\pi$ ($k \in \mathbb{Z}$).

Suy ra, đường cong $\mathscr{D}_2$ đi qua gốc tọa độ $O$ ứng với các giá trị tham số

$$t = -\frac{\pi}{2m} + \frac{2\pi}{m}k, \quad (k \in \mathbb{Z}). \qquad (3)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/337/figures/duong-cong-hoa-hinh-1.svg' | relative_url }}" alt="Hình 1 — Đường cong Hoa đơn 2 với m = 5 và vòng tròn lượng giác C">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $\mathscr{C}$ là vòng tròn lượng giác tâm $O$, bán kính $2a$, với điểm đầu là $A(2a; 0)$. Trên $\mathscr{C}$ ta lấy các điểm $A_i$ ($i = 1, 2, \dots, m$) (xem hình 1) sao cho

$$\widehat{AA_i} = -\frac{\pi}{2m} + \frac{2\pi}{m}i. \qquad (4)$$

Kí hiệu $D_i$ là trung điểm của các cung $\overset{\frown}{A_{i-1}A_i}$ ($i = 1, 2, \dots, m$; coi $A_0$ trùng với $A_m$) ta có

$$\widehat{AD_i} = -\frac{\pi}{2m} + \frac{\pi}{m}(2i - 1), \quad (i = 1, 2, \dots, m). \qquad (5)$$

Từ đó suy ra một số tính chất của $\mathscr{D}_2$:

**a)** Trong một chu kì $[0, 2\pi)$, đường cong $\mathscr{D}_2$ đi qua điểm gốc $m$ lần ứng với các giá trị tham số

$$t_i = -\frac{\pi}{2m} + \frac{2\pi}{m}i \quad (i = 1, 2, \dots, m) \qquad (6)$$

đồng thời tiếp xúc với bán kính $OA_i$ của vòng tròn $\mathscr{C}$ tại $O$.

*(Tiếp trang 30)* Thực vậy, từ $(2)$ lấy đạo hàm bậc nhất theo $t$ (xét $a = 1$) được:

$$\begin{cases} x'(t) = m\cos(mt)\cos t - \sin t\cdot(1 + \sin mt) \\ y'(t) = m\cos(mt)\sin t + \cos t\cdot(1 + \sin mt) \end{cases} \qquad (7)$$

$$\begin{cases} x'(t_i) = m\cos(mt_i)\cos t_i \\ y'(t_i) = m\cos(mt_i)\sin t_i \end{cases} \qquad (7')$$

Vậy phương tiếp tuyến của $\mathscr{D}_2$ tại $O$ ứng với $t_i$ là phương của $\overrightarrow{OA_i} = (2a\cos t_i;\ 2a\sin t_i)$.

**b)** Đường cong $\mathscr{D}_2$ tiếp xúc với vòng tròn $\mathscr{C}$ tại các điểm $D_i$ ứng với các giá trị tham số:

$$d_i = -\frac{\pi}{2m} + \frac{\pi}{m}(2i - 1), \quad (i = 1, 2, \dots, m). \qquad (8)$$

Từ $(7)$ dễ dàng chứng minh được véctơ tiếp tuyến của $\mathscr{D}_2$ tại $D_i(x'(d_i); y'(d_i))$ vuông góc với $\overrightarrow{OD_i} = (2a\cos d_i;\ 2a\sin d_i)$.

**c)** Đường cong $\mathscr{D}_2$ được chia thành $m$ cung con $\mathscr{C}_1, \mathscr{C}_2, \dots, \mathscr{C}_m$ ứng với các giá trị tham số trong các khoảng con $\alpha_i$ của $[0; 2\pi)$ ($i = 1, \dots, m$) với

$$\alpha_i = \left[-\frac{\pi}{2m} + \frac{2\pi}{m}(i - 1);\ -\frac{\pi}{2m} + \frac{2\pi}{m}i\right) \quad (i = 1, \dots, m). \qquad (9)$$

- Mỗi cung $\mathscr{C}_i$ nhận bán kính $OD_i$ làm trục đối xứng và nội tiếp trong hình quạt tròn $OA_{i-1}A_i$ của vòng tròn $\mathscr{C}$.
  *Cách chứng minh:* Trên cung $\mathscr{C}_i$ lấy điểm $M(t_1)$, $t_1 \in \alpha_i$, ta sẽ tìm được điểm $N(t_2)$ cũng thuộc cung $\mathscr{C}_i$, $t_2 \in \alpha_i$, sao cho $M$ và $N$ đối xứng với nhau qua bán kính $OD_i$ (xem hình 1). Trước hết chọn $t_2$ sao cho $t_1 + t_2 = 2d_i$ (nghĩa là góc $\widehat{MON}$ nhận $OD_i$ làm đường phân giác). Sau đó chỉ cần chứng minh $\overrightarrow{MN} \perp \overrightarrow{OD_i}$, tức là $\overrightarrow{OD_i}\cdot\overrightarrow{MN} = 0$.
- Thực hiện phép quay tâm $O$, góc quay $\varphi = \dfrac{2\pi}{m}$ $(10)$ thì cung $\mathscr{C}_i$ biến thành $\mathscr{C}_{i+1}$ ($i = 1, \dots, m - 1$). Suy ra các cung con $\mathscr{C}_i$ đều có hình dạng, kích thước như nhau. Mỗi cung $\mathscr{C}_i$ có hình dạng một cánh hoa. Từ đó ta suy ra hình dạng của $\mathscr{D}_2$.

**d)** Đường cong $\mathscr{D}_2$ có hình dạng một bông hoa $m$ cánh hoa đều nhau (không phân biệt $m$ chẵn hay lẻ). Mỗi cánh hoa $\mathscr{C}_i$ có trục đối xứng là bán kính $OD_i$ của vòng tròn $\mathscr{C}$.

#### 3. Sự giống nhau và khác nhau giữa hai đường cong $\mathscr{D}_1$ và $\mathscr{D}_2$

- **a) Giống nhau:** Hai đường cong đều có dạng một bông hoa có các cánh đều nhau. Mỗi cánh hoa đều nội tiếp trong một hình quạt tròn của vòng tròn $\mathscr{C}$ tâm $O$, bán kính $2a$. Mỗi cánh hoa đều có một trục đối xứng. Chúng là ảnh của nhau qua một phép quay tâm $O$.
- **b) Khác nhau:**
  - Với cùng một giá trị $m$ trong phương trình $(1)$ và $(2)$, số cánh hoa của $\mathscr{D}_1$ là $m$ hoặc $2m$ tùy thuộc $m$ lẻ hay chẵn tương ứng, còn số cánh hoa của $\mathscr{D}_2$ là $m$ không phân biệt $m$ chẵn hay lẻ.
  - Mỗi cánh hoa của $\mathscr{D}_2$ *mập hơn* mỗi cánh hoa của $\mathscr{D}_1$.

#### 4. Các ví dụ

Để so sánh hai đường cong $\mathscr{D}_1$ và $\mathscr{D}_2$, chúng tôi trình bày hình ảnh của hai loại đường cong này với cùng một giá trị $m$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/337/figures/duong-cong-hoa-hinh-2ab.svg' | relative_url }}" alt="Hình 2a và 2b — Đường cong D1 (4 cánh) và D2 (2 cánh) ứng với m = 2">
  <figcaption>Hình 2a ($\mathscr{D}_1$, $m=2$) và Hình 2b ($\mathscr{D}_2$, $m=2$)</figcaption>
</figure>

- Với $m = 2$, $\mathscr{D}_2$ có 2 cánh (hình 2b), còn $\mathscr{D}_1$ có 4 cánh (hình 2a).
- Với $m = 3$, $\mathscr{D}_2$ có 3 cánh (hình 3b), còn $\mathscr{D}_1$ có 3 cánh (hình 3a).
- Với $m = 4$, $\mathscr{D}_2$ có 4 cánh (hình 4b) và $\mathscr{D}_1$ có 8 cánh (hình 4a).
- Với $m = 7$, $\mathscr{D}_2$ có 7 cánh (hình 5).
- Với $m = 10$, $\mathscr{D}_2$ có 10 cánh (hình 6).
- Với $m = 15$, $\mathscr{D}_2$ có 15 cánh (hình 7).

Các hình 3ab, 4ab, 5, 6, 7 được vẽ trên bìa 1 của số tạp chí này:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/337/figures/duong-cong-hoa-bia1.svg' | relative_url }}" alt="Các đường cong dạng hình hoa Hình 3a, 3b, 4a, 4b, 5, 6, 7 trên Bìa 1">
  <figcaption>Hình 3a, 3b, 4a, 4b, 5, 6, 7 (minh họa trên Bìa 1)</figcaption>
</figure>
