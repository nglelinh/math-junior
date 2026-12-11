---
layout: thtt_article
title: "Một số bài toán về bất đẳng thức và giá trị lớn nhất – nhỏ nhất"
slug: "05-mot-so-bai-toan-ve-bat-dang-thuc-va-gia-tri-lon-nhat-nho-nhat"
section: "Dành cho các bạn chuẩn bị thi đại học"
author: "Trần Đức Chiến (GV trường CĐSP Quảng Ninh)"
issue: 278
month: "08"
year: 2000
magazine_pages: "6–7"
pages: "6–7"
lang: vi
permalink: /thtt/278/05-mot-so-bai-toan-ve-bat-dang-thuc-va-gia-tri-lon-nhat-nho-nhat/
---

### 1. Đại học Bách khoa Hà Nội (Khối A+D)

a) *Cho $a + b \ge 0$. Chứng minh rằng:* $\dfrac{a^3 + b^3}{2} \ge \left(\dfrac{a + b}{2}\right)^3$.

Mời bạn tự chứng minh. Đây chính là câu gợi ý cho câu sau.

b) *Cho $\triangle ABC$. Tìm giá trị lớn nhất của*

$$P = \frac{\sqrt[3]{\sin A} + \sqrt[3]{\sin B} + \sqrt[3]{\sin C}}{\sqrt[3]{\cos\dfrac{A}{2}} + \sqrt[3]{\cos\dfrac{B}{2}} + \sqrt[3]{\cos\dfrac{C}{2}}}.$$

**Giải.** Vì $\cos\dfrac{A - B}{2} \le 1$ và $\sin\dfrac{A + B}{2} = \cos\dfrac{C}{2} > 0$ nên $\sin A + \sin B \le 2\cos\dfrac{C}{2}$.

Áp dụng câu a, ta có:

$$\left(\frac{\sqrt[3]{\sin A} + \sqrt[3]{\sin B}}{2}\right)^3 \le \frac{\sin A + \sin B}{2} \le \cos\frac{C}{2} \Rightarrow \frac{\sqrt[3]{\sin A} + \sqrt[3]{\sin B}}{2} \le \sqrt[3]{\cos\frac{C}{2}}.$$

Tương tự ta có 2 bất đẳng thức nữa và từ đó suy ra $P \le 1$.

$\max P = 1 \Leftrightarrow \triangle ABC$ là tam giác đều.

### 2. Đại học Quốc gia Hà Nội (Khối A)

*Cho $a + b + c = 0$. Chứng minh rằng:* $8^a + 8^b + 8^c \ge 2^a + 2^b + 2^c$.

**Giải.** Đặt $2^a = x;\; 2^b = y;\; 2^c = z$. Thì có $xyz = 1;\; x, y, z > 0$. Ta chứng minh $x^3 + y^3 + z^3 \ge x + y + z$.

Giả sử $x \ge y \ge z$. Xét:

$$(x - y)(x^2 - y^2) + (y - z)(y^2 - z^2) + (z - x)(z^2 - x^2) \ge 0$$
$$\Leftrightarrow 2(x^3 + y^3 + z^3) \ge xy^2 + xz^2 + yx^2 + yz^2 + zx^2 + zy^2 \qquad (1)$$

Cộng hai vế của (1) với $x^3 + y^3 + z^3$ và biến đổi có:

$$3(x^3 + y^3 + z^3) \ge (x + y + z)(x^2 + y^2 + z^2) \ge (x + y + z) \cdot 3\sqrt[3]{(xyz)^2} \Leftrightarrow x^3 + y^3 + z^3 \ge x + y + z.$$

Đẳng thức xảy ra $\Leftrightarrow x = y = z = 1 \Leftrightarrow a = b = c = 0$.

### 3. Học viện Ngân hàng và ĐH Quốc gia Hà Nội (Khối D)

*Cho $a, b, c > 0$ và $ab + bc + ca = abc$. Chứng minh rằng:*

$$\frac{\sqrt{a^2 + 2b^2}}{ab} + \frac{\sqrt{b^2 + 2c^2}}{bc} + \frac{\sqrt{c^2 + 2a^2}}{ca} \ge \sqrt{3}.$$

**Giải.** Đặt $\dfrac{1}{a} = x;\; \dfrac{1}{b} = y;\; \dfrac{1}{c} = z$. Ta có $x, y, z > 0$ và $x + y + z = 1$. Ta phải chứng minh:

$$\sqrt{x^2 + (\sqrt{2}\,y)^2} + \sqrt{y^2 + (\sqrt{2}\,z)^2} + \sqrt{z^2 + (\sqrt{2}\,x)^2} \ge \sqrt{3}.$$

Xét $\vec{u} = (x, \sqrt{2}\,y);\; \vec{v} = (y, \sqrt{2}\,z);\; \vec{t} = (z, \sqrt{2}\,x)$ thì $\vec{u} + \vec{v} + \vec{t} = (x + y + z;\; \sqrt{2}\,y + \sqrt{2}\,z + \sqrt{2}\,x) = (1; \sqrt{2})$. Vì $|\vec{u}| + |\vec{v}| + |\vec{t}| \ge |\vec{u} + \vec{v} + \vec{t}|$ nên ta có đpcm.

Hoặc theo bất đẳng thức Bunhiacốpxki:
$$\sqrt{3(x^2 + y^2 + y^2)} \ge x + y + y;\quad \sqrt{3(y^2 + z^2 + z^2)} \ge y + z + z;\quad \sqrt{3(z^2 + x^2 + x^2)} \ge z + x + x,$$
từ đó cũng có đpcm.

### 4. ĐH Nông nghiệp 1

*Cho $a, b, c > 0$ và $abc = 1$. Tìm $\min P$ với*

$$P = \frac{bc}{a^2b + a^2c} + \frac{ca}{b^2a + b^2c} + \frac{ab}{c^2a + c^2b}.$$

**Giải.** Trước hết ta có: Nếu $x, y, z > 0$ thì:

$$\frac{x}{y + z} + 1 + \frac{y}{z + x} + 1 + \frac{z}{x + y} + 1 = \frac{1}{2}(x + y + y + z + z + x)\left(\frac{1}{x + y} + \frac{1}{y + z} + \frac{1}{z + x}\right) \ge \frac{9}{2}$$

hay $\dfrac{x}{y + z} + \dfrac{y}{z + x} + \dfrac{z}{x + y} \ge \dfrac{3}{2}$ (bất đẳng thức Nesbitt). Đẳng thức xảy ra $\Leftrightarrow x = y = z$.

Đặt $\dfrac{1}{a} = x;\; \dfrac{1}{b} = y;\; \dfrac{1}{c} = z$. Ta có $x, y, z > 0;\; xyz = 1$ và:

$$P = \frac{x^2}{y + z} + \frac{y^2}{z + x} + \frac{z^2}{x + y} = (x + y + z)\left(\frac{x}{y + z} + \frac{y}{z + x} + \frac{z}{x + y} - 1\right) \ge \frac{x + y + z}{2} \ge \frac{3\sqrt[3]{xyz}}{2} = \frac{3}{2}.$$

Vậy $\min P = \dfrac{3}{2}$ đạt được $\Leftrightarrow x = y = z = 1 \Leftrightarrow a = b = c = 1$.

### 5. Đại học Mỏ – Địa chất

*$\triangle ABC$ có $0 < A \le B \le C < 90^\circ$. Chứng minh rằng:*

$$\frac{2\cos 3C - 4\cos 2C + 1}{\cos C} \ge 2 \qquad (*)$$

**Giải.** Vì $C \ge 60^\circ$ nên đặt $x = \cos C$ thì $0 < x \le \dfrac{1}{2}$. Từ đó:

$$(*) \Leftrightarrow y = 8x^3 - 8x^2 - 8x + 5 \ge 0, \quad \text{với } 0 < x \le \frac{1}{2}.$$

Lập bảng biến thiên của $y$ sẽ có đpcm. Cũng có thể viết: $8x^3 - 8x^2 - 8x + 5 = (2x - 1)(4x^2 - 2x - 5) \ge 0$ với $0 < x \le \dfrac{1}{2}$.

### 6. Đại học Lâm nghiệp

*Cho $x \in \left(0; \dfrac{\pi}{2}\right)$. Chứng minh rằng:* $\operatorname{tg}^7 x + \operatorname{cotg}^7 x \ge \operatorname{tg} x + \operatorname{cotg} x \quad (1)$.

**Giải.** $(1) \Leftrightarrow (\operatorname{tg}^3 x + \operatorname{cotg}^3 x)(\operatorname{tg}^4 x + \operatorname{cotg}^4 x) - 2(\operatorname{tg} x + \operatorname{cotg} x) \ge 0$.

Đặt $\operatorname{tg} x + \operatorname{cotg} x = t \ge 2$. $(1) \Leftrightarrow t^6 - 7t^4 + 14t^2 - 8 \ge 0$. Đặt $t^2 = u \ge 4$. Ta chứng minh $f(u) = u^3 - 7u^2 + 14u - 8 \ge 0$ với $u \ge 4$.

Lập bảng biến thiên của $f(u)$ hoặc viết $f(u) = (u - 1)(u - 2)(u - 4)$ để suy ra đpcm.

### 7. Đại học Ngoại thương (TP HCM)

*Cho tam giác $ABC$. Giả sử $M$ là một điểm thay đổi trên cạnh $BC$. Gọi $R_1, R_2$ lần lượt là bán kính vòng tròn ngoại tiếp các tam giác $ABM$ và $ACM$. Hãy xác định vị trí của điểm $M$ sao cho $R_1 + R_2$ là nhỏ nhất.*

**Giải.** Áp dụng định lí hàm số sin cho các tam giác $ABM$ và $ACM$ ta có:

$$R_1 = \frac{AB}{2\sin\angle AMB};\quad R_2 = \frac{AC}{2\sin\angle AMC}.$$

Do $\sin\angle AMB = \sin\angle AMC$ nên:

$$R_1 + R_2 = \frac{1}{2}(AB + AC) \cdot \frac{1}{\sin\angle AMC} \ge \frac{1}{2}(AB + AC).$$

Đẳng thức xảy ra $\Leftrightarrow \sin\angle AMC = 1 \Leftrightarrow AM \perp BC$. Khi đó $\min(R_1 + R_2) = \dfrac{1}{2}(AB + AC)$.
