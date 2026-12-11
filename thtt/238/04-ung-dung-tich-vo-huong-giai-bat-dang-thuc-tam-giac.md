---
layout: thtt_article
title: "Ứng dụng tích vô hướng để giải một số dạng toán về bất đẳng thức trong tam giác"
slug: "04-ung-dung-tich-vo-huong-giai-bat-dang-thuc-tam-giac"
section: "Phương pháp giải toán"
author: "Trần Tuấn Diệp – Đỗ Mạnh Môn (Hà Nội)"
issue: 238
month: "04"
year: 1997
magazine_pages: "12–13"
pages: "12–13"
lang: vi
permalink: /thtt/238/04-ung-dung-tich-vo-huong-giai-bat-dang-thuc-tam-giac/
---

Bài viết giới thiệu một số ví dụ tiêu biểu minh họa cách sử dụng bình phương vô hướng của tổng các véctơ đơn vị vuông góc với các cạnh tam giác (hoặc các mặt tứ diện) để chứng minh nhiều bất đẳng thức lượng giác và hình học một cách ngắn gọn, thống nhất.

### Bài toán 1

Chứng minh rằng với mọi tam giác $ABC$, ta luôn có:
$$\cos A + \cos B + \cos C \le \frac{3}{2} \quad (1)$$

**Giải.** Bất đẳng thức $(1)$ tương đương với $\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} \le \dfrac{1}{8}$, vốn có nhiều cách chứng minh quen thuộc. Sau đây là cách dùng tích vô hướng.

Đặt $BC = a, AC = b, AB = c$. Từ một điểm $I$ tùy ý trong mặt phẳng $(ABC)$, dựng ba véctơ đơn vị $\vec{v_1}, \vec{v_2}, \vec{v_3}$ lần lượt vuông góc và hướng ra ngoài (hoặc cùng hướng vào trong) ba cạnh $BC, AC, AB$. Theo tính chất của tích vô hướng:
$$0 \le (\vec{v_1} + \vec{v_2} + \vec{v_3})^2 = \vec{v_1}^2 + \vec{v_2}^2 + \vec{v_3}^2 + 2(\vec{v_1}\cdot\vec{v_2} + \vec{v_2}\cdot\vec{v_3} + \vec{v_3}\cdot\vec{v_1}).$$

Do $|\vec{v_1}| = |\vec{v_2}| = |\vec{v_3}| = 1$ và:
$$\vec{v_1}\cdot\vec{v_2} = \cos(\vec{v_1}, \vec{v_2}) = -\cos C, \qquad \vec{v_2}\cdot\vec{v_3} = -\cos A, \qquad \vec{v_1}\cdot\vec{v_3} = -\cos B,$$
ta thu được:
$$0 \le 3 - 2(\cos A + \cos B + \cos C) \implies \cos A + \cos B + \cos C \le \frac{3}{2}.$$

### Bài toán 2

Chứng minh rằng với mọi tam giác $ABC$, ta luôn có:
$$\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2} \le \frac{3}{2} \quad (2)$$

**Giải.** Bất đẳng thức $(2)$ tương đương với:
$$\cos\frac{B + C}{2} + \cos\frac{A + C}{2} + \cos\frac{A + B}{2} \le \frac{3}{2}.$$
Đặt $\alpha = \dfrac{B + C}{2}$, $\beta = \dfrac{A + C}{2}$, $\gamma = \dfrac{A + B}{2}$. Vì $\alpha, \beta, \gamma > 0$ và $\alpha + \beta + \gamma = \pi$, chúng là ba góc của một tam giác. Do đó Bài toán 2 quy về Bài toán 1.

### Bài toán 3

Chứng minh rằng với mọi tam giác $ABC$ và mọi bộ ba số thực $x, y, z$, ta luôn có:
$$x^2 + y^2 + z^2 \ge 2xy\cos C + 2xz\cos B + 2yz\cos A \quad (3)$$

**Giải.** Chọn ba véctơ đơn vị $\vec{v_1}, \vec{v_2}, \vec{v_3}$ như ở Bài toán 1 và xét bình phương vô hướng của véctơ $x\vec{v_1} + y\vec{v_2} + z\vec{v_3}$:
$$0 \le (x\vec{v_1} + y\vec{v_2} + z\vec{v_3})^2 = x^2 + y^2 + z^2 - 2(xy\cos C + xz\cos B + yz\cos A).$$
Từ đó suy ra ngay điều phải chứng minh.

### Bài toán 4

Chứng minh rằng với mọi tam giác $ABC$ và ba số dương $m, n, p$ tùy ý, ta luôn có:
$$m\sin\frac{A}{2} + n\sin\frac{B}{2} + p\sin\frac{C}{2} \le \frac{mnp}{2}\left(\frac{1}{m^2} + \frac{1}{n^2} + \frac{1}{p^2}\right) \quad (4)$$

**Giải.** Biến đổi vế phải của $(4)$:
$$\frac{mnp}{2}\left(\frac{1}{m^2} + \frac{1}{n^2} + \frac{1}{p^2}\right) = \frac{1}{2}\left(\frac{np}{m} + \frac{mp}{n} + \frac{mn}{p}\right) = \frac{n^2p^2 + m^2p^2 + m^2n^2}{2mnp}.$$
Nhân hai vế của $(4)$ với $2mnp > 0$, ta đưa $(4)$ về bất đẳng thức tương đương:
$$m^2n^2 + m^2p^2 + n^2p^2 \ge 2mnp\left(m\sin\frac{A}{2} + n\sin\frac{B}{2} + p\sin\frac{C}{2}\right) \quad (4')$$

Đặt $x = mn, y = mp, z = np$, khi đó $(4')$ trở thành:
$$x^2 + y^2 + z^2 \ge 2\left(xy\cos\frac{B + C}{2} + xz\cos\frac{A + C}{2} + yz\cos\frac{A + B}{2}\right) = 2(xy\cos\alpha + xz\cos\beta + yz\cos\gamma),$$
trong đó $\alpha = \dfrac{B + C}{2}$, $\beta = \dfrac{A + C}{2}$, $\gamma = \dfrac{A + B}{2}$ là ba góc của một tam giác. Như vậy Bài toán 4 đã được đưa về Bài toán 3.

### Bài toán 5

*(Đề số 2, sách Đề thi tuyển sinh — Bộ GD và ĐT)*

Chứng minh rằng với mọi tam giác $ABC$ và mọi số thực $x$, luôn có:
$$1 + \frac{1}{2}x^2 \ge \cos A + x(\cos B + \cos C) \quad (5)$$

**Giải.** Ngoài cách chuyển vế để xét dấu tam thức bậc hai $f(x) = \dfrac{x^2}{2} - (\cos B + \cos C)x + 1 - \cos A$, ta có thể chọn ba véctơ đơn vị $\vec{v_1}, \vec{v_2}, \vec{v_3}$ như ở Bài toán 1 và xét bình phương vô hướng của $\vec{v} = x\vec{v_1} + \vec{v_2} + \vec{v_3}$:
$$0 \le \vec{v}^2 = (x\vec{v_1} + \vec{v_2} + \vec{v_3})^2 = x^2 + 2x(\vec{v_1}\cdot\vec{v_2} + \vec{v_1}\cdot\vec{v_3}) + 2\vec{v_2}\cdot\vec{v_3} + \vec{v_2}^2 + \vec{v_3}^2$$
$$\iff 0 \le x^2 - 2x(\cos C + \cos B) - 2\cos A + 2$$
$$\iff x^2 + 2 \ge 2\cos A + 2x(\cos B + \cos C) \iff 1 + \frac{x^2}{2} \ge \cos A + x(\cos B + \cos C) \quad \text{(đpcm)}.$$

### Bài toán 6

Chứng minh rằng tổng các côsin của $6$ nhị diện tạo bởi $4$ mặt của một tứ diện bất kì luôn nhỏ hơn hoặc bằng $2$.

**Giải.** Gọi $\alpha_1, \alpha_2, \alpha_3, \alpha_4, \alpha_5, \alpha_6$ là các góc phẳng của $6$ nhị diện của tứ diện. Từ một điểm $I$ tùy ý bên trong tứ diện, dựng $4$ véctơ đơn vị $\vec{v_1}, \vec{v_2}, \vec{v_3}, \vec{v_4}$ lần lượt vuông góc và hướng ra ngoài $4$ mặt của tứ diện. Khi đó góc giữa hai véctơ $\vec{v_i}, \vec{v_j}$ bù với góc nhị diện tương ứng, nên tích vô hướng của chúng bằng $-\cos\alpha_k$.

Xét bình phương vô hướng của $\vec{v} = \vec{v_1} + \vec{v_2} + \vec{v_3} + \vec{v_4}$:
$$0 \le (\vec{v_1} + \vec{v_2} + \vec{v_3} + \vec{v_4})^2 = 4 - 2(\cos\alpha_1 + \cos\alpha_2 + \cos\alpha_3 + \cos\alpha_4 + \cos\alpha_5 + \cos\alpha_6).$$
Từ đó có ngay:
$$\sum_{i=1}^6 \cos\alpha_i \le 2 \quad (6)$$

Dễ dàng nghiệm lại rằng khi tứ diện đều (mỗi góc nhị diện có $\cos\alpha_i = \dfrac{1}{3}$), dấu bằng xảy ra: $\sum_{i=1}^6 \cos\alpha_i = 2$.
