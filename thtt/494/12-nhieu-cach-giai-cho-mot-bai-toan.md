---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 15 & Bài toán 17)"
slug: 12-nhieu-cach-giai-cho-mot-bai-toan
section: "Nhiều cách giải cho một bài toán"
author: "Thái Nhật Phượng, Nguyễn Anh Vũ, Lê Mai (Hà Nội) & Nguyễn Đức Tấn"
issue: 494
month: "08"
year: 2018
magazine_pages: "44–45"
pages: [48, 49]
lang: vi
permalink: /thtt/494/12-nhieu-cach-giai-cho-mot-bai-toan/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/494/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Mục Nhiều cách giải cho một bài toán">
</figure>

**BÀI TOÁN 15.** *Tìm các số tự nhiên $x, y$ thỏa mãn: $(x + y)^2 = 3(xy + x + y)$.*

**Lời giải.** $(x + y)^2 = 3(xy + x + y)$. $(*)$

### Cách 1. Sử dụng tính chất chia hết

Vì $x, y$ có vai trò như nhau nên có thể giả sử $x \ge y \ge 0$.

- Nếu $y = 0$ thì $x = 0$ hoặc $x = 3$.
- Xét $x \ge y > 0$. Từ $(*) \Rightarrow (x + y)^2 \;\vdots\; 3 \Rightarrow (x + y) \;\vdots\; 3$ và $(x + y)^2 \;\vdots\; 9 \Rightarrow (xy + x + y) \;\vdots\; 3 \Rightarrow xy \;\vdots\; 3$. Do đó $x \;\vdots\; 3$ và $y \;\vdots\; 3$.

Đặt $x = 3a, y = 3b$ ($a, b \in \mathbb{N}^*, a \ge b$). Phương trình $(*)$ trở thành

$$(3a + 3b)^2 = 3(9ab + 3a + 3b) \Leftrightarrow (a + b)^2 = 3ab + a + b \Rightarrow ab + a + b = a^2 + b^2 \ge 2ab \Rightarrow ab \le a + b \Rightarrow (a - 1)(b - 1) \le 1.$$

- Nếu $b > 2$ thì $(a - 1)(b - 1) > 1$ (loại).
- Nếu $b = 1$ thì $a + a + 1 = a^2 + 1 \Rightarrow a = 2 \Rightarrow x = 6, y = 3$.
- Nếu $b = 2$ thì $2a + a + 2 = a^2 + 4 \Leftrightarrow a^2 - 3a + 2 = 0 \Leftrightarrow \left[\begin{aligned} &a = 1 \text{ (loại)} \\ &a = 2 \end{aligned}\right. \Rightarrow x = y = 6$.

Vậy các bộ $(x; y)$ cần tìm là $(0; 0), (0; 3), (3; 0), (6; 3), (3; 6), (6; 6)$.

### Cách 2. Tìm điều kiện để phương trình bậc 2 có nghiệm

Phương trình $(*) \Leftrightarrow x^2 - (y + 3)x + y^2 - 3y = 0$.

Phương trình bậc hai theo $x$ có nghiệm khi và chỉ khi

$$\Delta \ge 0 \Leftrightarrow (y + 3)^2 - 4(y^2 - 3y) \ge 0 \Leftrightarrow y^2 - 6y - 3 \le 0 \Leftrightarrow (y - 3)^2 \le 12 \Leftrightarrow y \in \{0; 1; 2; 3; 4; 5; 6\}.$$

Từ đó $x$ tương ứng bằng $0$ hoặc $3$; $2 + \sqrt{6}$ (loại); $\dfrac{5 + \sqrt{33}}{2}$ (loại); $0$ hoặc $6$; $\dfrac{7 \pm \sqrt{33}}{2}$ (loại); $4 \pm \sqrt{6}$ (loại); $3$ hoặc $6$. Vậy các bộ $(x; y)$ cần tìm là $(0; 0), (0; 3), (3; 0), (6; 3), (3; 6), (6; 6)$.

### Cách 3. Biến đổi về dạng $A^2 = B \ge 0$

Phương trình $(*) \Leftrightarrow x^2 - (y + 3)x = 3y - y^2$

$$\Leftrightarrow x^2 - 2x \cdot \frac{y + 3}{2} + \left(\frac{y + 3}{2}\right)^2 = 3y - y^2 + \left(\frac{y + 3}{2}\right)^2 \Leftrightarrow \left(x - \frac{y + 3}{2}\right)^2 = \frac{-3y^2 + 18y + 9}{4} \ge 0$$

$$\Rightarrow y^2 - 6y - 3 \le 0 \Leftrightarrow (y - 3)^2 \le 12.$$

Đến đây ta tiếp tục giải như cách 2.

### Cách 4. Biến đổi về dạng $A^2 + B^2 + C^2 = d$ ($d$ là hằng số)

Giả sử $x \ge y \ge 0$.

- Nếu $y = 0$ thì $x = 0, x = 3$.
- Xét $x \ge y > 0$, phương trình $(*)$ tương đương với $2(x + y)^2 - 6(xy + x + y) + 18 = 18 \Leftrightarrow (x - y)^2 + (x - 3)^2 + (y - 3)^2 = 18$.

Kết hợp với điều kiện thì ta có các trường hợp:

- *Trường hợp 1:* $0^2 + 3^2 + 3^2 = 18$:
  - a) Nếu $x - y = 0$ thì $x - 3 = 3, y - 3 = 3 \Leftrightarrow x = y = 6$.
  - b) Nếu $x - y = 3$ thì $x - 3 = 3, y - 3 = 0 \Leftrightarrow x = 6, y = 3$.
- *Trường hợp 2:* $(\pm 1)^2 + (\pm 1)^2 + 4^2 = 18$:
  - a) Nếu $x - y = 1$ thì $y - 3 = \pm 1, x - 3 = 4$ (không thỏa mãn).
  - b) Nếu $x - y = 4$ thì $x - 3 = 1, y - 3 = \pm 1$ (không thỏa mãn).

Các bộ $(x; y)$ cần tìm là $(0; 0), (0; 3), (3; 0), (6; 3), (3; 6), (6; 6)$.

### Cách 5. Sử dụng bất đẳng thức

Giả sử $x \ge y \ge 0$.

$$\text{PT}(*) \Leftrightarrow xy + 3(x + y) = x^2 + y^2 \ge 2xy \Rightarrow xy - 3(x + y) \le 0 \Leftrightarrow (x - 3)(y - 3) \le 9.$$

Kết hợp với điều kiện suy ra $y$ bằng $0; 1; 2; 3; 4; 5; 6$. Đến đây tiếp tục giải như cách 2.

### Cách 6. Sử dụng bất đẳng thức với biến đổi khác

Giả sử $x \ge y \ge 0$.

$$\text{PT}(*) \Leftrightarrow xy + \frac{9}{2} = \left(x - \frac{3}{2}\right)^2 + \left(y - \frac{3}{2}\right)^2.$$

- Nếu $y = 0$ thì $x = 0; x = 3$.
- Nếu $y = 1$ thì $x^2 - 4x - 2 = 0 \Rightarrow x = 2 + \sqrt{6}$ (loại).
- Nếu $y \ge 2$ thì $x - \dfrac{3}{2} > 0, y - \dfrac{3}{2} > 0$. Do đó

$$xy + \frac{9}{2} = \left(x - \frac{3}{2}\right)^2 + \left(y - \frac{3}{2}\right)^2 \ge 2\left(x - \frac{3}{2}\right)\left(y - \frac{3}{2}\right) \Rightarrow (x - 3)(y - 3) \le 9 \Rightarrow y \in \{2; 3; 4; 5; 6\}.$$

Đến đây tiếp tục giải như cách 2.

### Cách 7. Đặt ẩn phụ

Đặt $x = 3 - z, y = 3 - t$ ($z, t \in \mathbb{Z}$ và $z, t \le 3$). Phương trình $(*)$ trở thành

$$(6 - z - t)^2 = 3[(3 - z)(3 - t) + 6 - z - t] \Leftrightarrow z^2 + t^2 - zt = 9 \Leftrightarrow 4z^2 + 4t^2 - 4zt = 36 \Leftrightarrow (2t - z)^2 + 3z^2 = 36.$$

$\Rightarrow (2t - z) \;\vdots\; 3 \Rightarrow (2t - z)^2 \;\vdots\; 9$ và $z \;\vdots\; 3$. Mặt khác $3z^2 \le 36 \Leftrightarrow z^2 \le 12$ nên $z \in \{0; -3; 3\}$.

- Nếu $z = 0$ thì $(2t - z)^2 = 36 \Leftrightarrow 2t - z = \pm 6 \Rightarrow t = \pm 3$. Do đó $x = 3, y = 0$ hoặc $y = 6$.
- Nếu $z = -3$ thì $(2t - z)^2 = 9 \Leftrightarrow 2t - z = \pm 3$. Suy ra $t = 0, t = -3 \Rightarrow x = 6, y = 3$ hoặc $y = 6$.
- Nếu $z = 3$ thì $(2t - z)^2 = 9 \Leftrightarrow 2t - z = \pm 3$. Suy ra $t = 3, t = 0$. Do đó $x = 0, y = 0$ hoặc $y = 3$.

Các bộ số $(x; y)$ cần tìm là $(0; 0), (0; 3), (3; 0), (6; 3), (3; 6), (6; 6)$.

*THÁI NHẬT PHƯỢNG (GV THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)*

**Nhận xét.** Trên đây là 7 cách giải của bạn *Thái Nhật Phượng*, tác giả của đề toán. Bạn *Nguyễn Anh Vũ* (GV THPT Nguyễn Bỉnh Khiêm, Hoài Ân, Bình Định) gửi về Tòa soạn 9 cách giải cho Bài toán 15. Nhiều cách của bạn *Vũ* có hướng tương tự như các cách mà bạn *Phượng* giới thiệu ở trên. Tòa soạn xin giới thiệu thêm 2 cách giải nữa của bạn *Vũ*:

### Cách 8

- Với $y = 0$, ta có $x^2 = 3x \Leftrightarrow x = 0$ hoặc $x = 3$.
- Với $y \neq 0$, ta đặt $x = ty, t \in \mathbb{Q}, t \ge 0$ ($\mathbb{Q}$ là tập số hữu tỉ). Khi đó,

$$(x + y)^2 = 3(xy + x + y) \Leftrightarrow (ty + y)^2 = 3(ty^2 + ty + y) \Leftrightarrow y(t + 1)^2 = 3ty + 3(t + 1) \Leftrightarrow y = \frac{3(t + 1)}{t^2 - t + 1} \Rightarrow x = \frac{3t(t + 1)}{t^2 - t + 1}.$$

Tiếp theo, sử dụng điều kiện có nghiệm của PT bậc hai hoặc sử dụng đạo hàm ta thu được

$$3 \le y = \frac{3(t + 1)}{t^2 - t + 1} \le 3 + 2\sqrt{3}, \quad \forall t \ge 0.$$

Mà $y$ là số tự nhiên, nên suy ra $y \in \{3; 4; 5; 6\}$.

- Với $y = 3$, ta có $3 = \dfrac{3(t + 1)}{t^2 - t + 1} \Leftrightarrow \left[\begin{aligned} &t = 0 \\ &t = 2 \end{aligned}\right. \Rightarrow \left[\begin{aligned} &x = 0 \\ &x = 6. \end{aligned}\right.$
- Với $y = 4$, ta có $4 = \dfrac{3(t + 1)}{t^2 - t + 1} \Leftrightarrow 4t^2 - 7t + 1 = 0$ không có nghiệm hữu tỉ.
- Với $y = 5$, ta có $5 = \dfrac{3(t + 1)}{t^2 - t + 1} \Leftrightarrow 5t^2 - 8t + 2 = 0$ không có nghiệm hữu tỉ.
- Với $y = 6$, ta có $6 = \dfrac{3(t + 1)}{t^2 - t + 1} \Leftrightarrow \left[\begin{aligned} &t = 1 \\ &t = \frac{1}{2} \end{aligned}\right. \Rightarrow \left[\begin{aligned} &x = 6 \\ &x = 3. \end{aligned}\right.$

Các bộ số $(x; y)$ cần tìm là $(0; 0), (3; 0), (0; 3), (3; 6), (6; 3), (6; 6)$.

### Cách 9

Đặt $x = y + t, t \in \mathbb{Z}$, khi đó phương trình $(*)$ tương đương với

$$y^2 + (t - 6)y + t^2 - 3t = 0 \Leftrightarrow 4y^2 + 4(t - 6)y + 4t^2 - 12t = 0 \Leftrightarrow (2y + t - 6)^2 = 36 - 3t^2.$$

$\Rightarrow 36 - 3t^2 \ge 0$ và $36 - 3t^2$ là số chính phương. Từ hai điều kiện này suy ra $t \in \{-3; 0; 3\}$.

- Với $t = -3 \Rightarrow x = y - 3$ và ta có $y^2 - 9y + 18 = 0 \Leftrightarrow \left[\begin{aligned} &y = 3 \\ &y = 6 \end{aligned}\right. \Rightarrow \begin{cases} x = 0 \\ y = 3 \end{cases} \text{ hoặc } \begin{cases} x = 3 \\ y = 6. \end{cases}$
- Với $t = 0 \Rightarrow x = y \Rightarrow y^2 - 6y = 0 \Rightarrow \left[\begin{aligned} &y = 0 \\ &y = 6 \end{aligned}\right.$ suy ra $\begin{cases} x = 0 \\ y = 0 \end{cases} \text{ hoặc } \begin{cases} x = 6 \\ y = 6. \end{cases}$
- Với $t = 3 \Rightarrow x = y + 3$ và ta có $y^2 - 3y = 0 \Leftrightarrow \left[\begin{aligned} &y = 0 \\ &y = 3 \end{aligned}\right. \Rightarrow \begin{cases} x = 3 \\ y = 0 \end{cases} \text{ hoặc } \begin{cases} x = 6 \\ y = 3. \end{cases}$

Các bộ số $(x; y)$ cần tìm là $(0; 0), (3; 0), (0; 3), (3; 6), (6; 3), (6; 6)$.

*LÊ MAI (Hà Nội)*

---

## BÀI TOÁN ĐỀ NGHỊ

*Mời các bạn gửi lời giải Bài toán 17 sau đây về Tòa soạn Tạp chí TH&TT trước ngày 30.9.2018.*

**BÀI TOÁN 17.** *Cho tam giác nhọn $ABC$, các đường cao $AD, BE, CF$ cắt nhau tại $H$. Gọi $K$ là trung điểm của $AH$, $I$ là giao điểm của $EF$ và $AD$. Chứng minh rằng $I$ là trực tâm của tam giác $KBC$.*

*NGUYỄN ĐỨC TẤN (TP. Hồ Chí Minh)*
