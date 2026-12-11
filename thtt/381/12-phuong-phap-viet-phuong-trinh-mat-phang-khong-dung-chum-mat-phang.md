---
layout: thtt_article
title: "Phương pháp viết phương trình mặt phẳng khi không dùng phương trình chùm mặt phẳng"
slug: "12-phuong-phap-viet-phuong-trinh-mat-phang-khong-dung-chum-mat-phang"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Văn Quí (GV THPT chuyên Bến Tre)"
issue: 381
month: "03"
year: 2009
magazine_pages: "28–30"
pages: "28–30"
lang: vi
permalink: /thtt/381/12-phuong-phap-viet-phuong-trinh-mat-phang-khong-dung-chum-mat-phang/
---

Kể từ năm học 2008 – 2009 sách giáo khoa Hình học 12 có những thay đổi. Phần *Phương pháp tọa độ trong không gian* giờ đây đã cắt bỏ phần phương trình tổng quát của đường thẳng và phương trình chùm mặt phẳng. Trong bài viết này chúng tôi giới thiệu một phương pháp tổng quát để giải quyết các bài toán viết phương trình mặt phẳng $(P)$ chứa một đường thẳng $d$ cho trước mà không cần dùng chùm mặt phẳng.

### A. Phương pháp

Giả sử yêu cầu của đề bài là viết phương trình mặt phẳng $(P)$, biết rằng $(P)$ chứa đường thẳng $d$ (và thỏa mãn thêm một giả thiết khác). Ta thực hiện theo các bước:

1. Tìm một điểm $M(x_0; y_0; z_0) \in d$.
2. Tìm một vectơ chỉ phương (VTCP) của $d$, giả sử là $\vec{v} = (a; b; c)$.
3. Phương trình mặt phẳng $(P)$ có dạng:

$$A(x - x_0) + B(y - y_0) + C(z - z_0) = 0 \qquad (A^2 + B^2 + C^2 \neq 0). \qquad (1)$$

4. Dùng điều kiện $\vec{v} \perp \vec{n}$ với $\vec{n} = (A; B; C)$, ta được

$$aA + bB + cC = 0. \qquad (2)$$

Từ $(2)$ rút một hệ số theo hai hệ số còn lại rồi thay vào $(1)$, sau đó sử dụng giả thiết còn lại để xác định chúng.

### B. Các bài toán minh họa

#### Bài toán 1

*Lập phương trình của mặt phẳng $(P)$ đi qua đường thẳng $d: \dfrac{x - 13}{-1} = \dfrac{y + 1}{1} = \dfrac{z}{4}$ và tiếp xúc với mặt cầu $(S): x^2 + y^2 + z^2 - 2x - 4y - 6z - 67 = 0$.*

**Lời giải.**

**Cách giải cũ (dùng chùm mặt phẳng).** Mặt cầu $(S)$ có phương trình $(x - 1)^2 + (y - 2)^2 + (z - 3)^2 = 81$, tâm $I(1; 2; 3)$, bán kính $R = 9$. Phương trình tổng quát của $d$ là $\begin{cases} x + y - 12 = 0 \\ 4x + z - 52 = 0. \end{cases}$ Phương trình $(P)$ chứa $d$ có dạng:

$$\lambda(x + y - 12) + \mu(4x + z - 52) = 0 \iff (\lambda + 4\mu)x + \lambda y + \mu z - 12\lambda - 52\mu = 0 \qquad (\lambda^2 + \mu^2 \neq 0).$$

Điều kiện $d(I, (P)) = 9$:

$$\frac{|-9\lambda - 45\mu|}{\sqrt{2\lambda^2 + 17\mu^2 + 8\lambda\mu}} = 9 \iff -\lambda^2 + 2\lambda\mu + 8\mu^2 = 0.$$

Chọn $\lambda = 1$, tìm được $\mu = -\dfrac{1}{2}$ hoặc $\mu = \dfrac{1}{4}$, thu được hai mặt phẳng tiếp diện:

$$(P_1): -2x + 2y - z + 28 = 0; \qquad (P_2): 8x + 4y + z - 100 = 0. \quad \square$$

**Cách giải không dùng chùm mặt phẳng.** Đường thẳng $d$ đi qua $M(13; -1; 0)$ và có VTCP $\vec{v} = (-1; 1; 4)$. Mặt phẳng $(P)$ qua $M$ có dạng $A(x - 13) + B(y + 1) + Cz = 0$ ($A^2 + B^2 + C^2 \neq 0$). Điều kiện $\vec{v} \perp \vec{n} \iff -A + B + 4C = 0 \iff A = B + 4C$. Thay vào $(P)$ được $(B + 4C)x + By + Cz - 12B - 52C = 0$.

Điều kiện $(P)$ tiếp xúc $(S)$:

$$d(I, (P)) = 9 \iff |B + 5C| = \sqrt{2B^2 + 8BC + 17C^2} \iff B^2 - 2BC - 8C^2 = 0 \iff \left[\begin{array}{l} B = 4C \\ B = -2C. \end{array}\right.$$

Thay lại vào $(P)$ ta cũng được $(P_1): -2x + 2y - z + 28 = 0$ và $(P_2): 8x + 4y + z - 100 = 0$. $\square$

#### Bài toán 2

*Viết phương trình mặt phẳng $(P)$ chứa giao tuyến $d$ của hai mặt phẳng $(Q): x + y + z - 3 = 0$ và $(R): 2x + y + z - 4 = 0$, và tạo với $\text{mp}(Oxy)$ một góc $60^\circ$.*

**Lời giải.** Dễ thấy $d$ đi qua $M(1; 1; 1)$ và có VTCP $\vec{v} = (0; 1; -1)$. Mặt phẳng $(P)$ đi qua $M$ có dạng $A(x - 1) + B(y - 1) + C(z - 1) = 0$. Do $\vec{v} \perp \vec{n}$ nên $B - C = 0 \iff B = C$. Vậy $(P): A(x - 1) + B(y - 1) + B(z - 1) = 0$.

Mặt phẳng $(Oxy)$ có VTPT $\vec{k} = (0; 0; 1)$. Theo giả thiết:

$$\cos 60^\circ = |\cos(\vec{n}, \vec{k})| \iff \frac{1}{2} = \frac{|B|}{\sqrt{A^2 + 2B^2}} \iff A^2 - 2B^2 = 0 \iff A = \pm\sqrt{2}B.$$

Vậy tìm được hai mặt phẳng:

$$(P_1): \sqrt{2}x + y + z - \sqrt{2} - 2 = 0; \qquad (P_2): \sqrt{2}x - y - z - \sqrt{2} + 2 = 0. \quad \square$$

#### Bài toán 3

*Viết phương trình mặt phẳng $(R)$ đi qua đường thẳng $d: \begin{cases} x = -t \\ y = -1 + 2t \\ z = 2 + t \end{cases}$ ($t \in \mathbb{R}$) và tạo với mặt phẳng $(P): 2x - y - 2z - 2 = 0$ một góc nhỏ nhất.*

**Lời giải.** Đường thẳng $d$ đi qua $M(0; -1; 2)$ và có VTCP $\vec{v} = (-1; 2; 1)$. Mặt phẳng $(R)$ qua $M$ có dạng $A(x - 0) + B(y + 1) + C(z - 2) = 0$. Điều kiện $\vec{v} \perp \vec{n} \iff -A + 2B + C = 0 \iff A = 2B + C$.

Gọi $\alpha$ là góc tạo bởi $(R)$ và $(P)$, ta có

$$\cos\alpha = \frac{|B|}{\sqrt{5B^2 + 4BC + 2C^2}}.$$

- Nếu $B = 0$ thì $\alpha = 90^\circ$.
- Nếu $B \neq 0$, đặt $m = \dfrac{C}{B}$, ta có

$$\cos\alpha = \frac{1}{\sqrt{2m^2 + 4m + 5}} = \frac{1}{\sqrt{2(m + 1)^2 + 3}} \le \frac{1}{\sqrt{3}}.$$

$\alpha$ nhỏ nhất $\iff \cos\alpha = \dfrac{1}{\sqrt{3}} \iff m = -1 \iff B = -C$. Chọn $B = 1, C = -1 \Rightarrow A = 1$.

Vậy phương trình mặt phẳng $(R)$ là $x + y - z + 3 = 0$. $\square$

**Nhận xét.**

1. Phương pháp trên có tính tổng quát, dùng được cho mọi dạng phương trình của $d$ (tham số, chính tắc hoặc giao tuyến hai mặt phẳng).
2. Nếu vẫn muốn dùng tư tưởng chùm mặt phẳng (ví dụ cho Bài toán 2), có thể xét phương trình $m(x + y + z - 3) + n(2x + y + z - 4) = 0$ ($m^2 + n^2 \neq 0$) rồi chứng minh trực tiếp đó là phương trình một mặt phẳng chứa $d$, sau đó chọn $m, n$ thích hợp.
