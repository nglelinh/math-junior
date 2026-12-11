---
layout: thtt_article
title: "Ứng dụng tích vô hướng vào việc giải một số bài toán đại số"
slug: "05-ung-dung-tich-vo-huong-vao-viec-giai-mot-so-bai-toan-dai-so"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Phạm Bảo"
issue: 204
month: "6"
year: 1994
magazine_pages: "12–13"
pages: "12–13"
lang: vi
permalink: /thtt/204/05-ung-dung-tich-vo-huong-vao-viec-giai-mot-so-bai-toan-dai-so/
---

Ta đã biết với hai vectơ $\vec{u}, \vec{v} \ne \vec{0}$, tích vô hướng được định nghĩa như sau:

$$\vec{u}\cdot\vec{v} = |\vec{u}|\cdot|\vec{v}|\cdot\cos(\vec{u}, \vec{v}). \qquad \text{(I)}$$

Từ đó có thể vận dụng để chứng minh hai đường thẳng hoặc là song song hoặc là vuông góc hoặc tính góc làm bởi hai đường thẳng. Tuy nhiên, nếu dừng ở đó thì chưa thấy hết được ứng dụng của nó. Chỉ cần chú ý rằng $\cos(\vec{u}, \vec{v}) \le 1$ thì từ (I) có thể suy ra các bất đẳng thức:

$$\vec{u}\cdot\vec{v} \le |\vec{u}|\cdot|\vec{v}| \qquad \text{(II)}$$

$$|\vec{u}\cdot\vec{v}| \le |\vec{u}|\cdot|\vec{v}| \qquad \text{(III)}$$

Trong hệ tọa độ Đề các vuông góc với $\vec{u}(x_1, y_1, z_1)$ và $\vec{v}(x_2, y_2, z_2)$ thì biểu thức giải tích của (II) và (III) là:

$$x_1 x_2 + y_1 y_2 + z_1 z_2 \le \sqrt{x_1^2 + y_1^2 + z_1^2}\cdot\sqrt{x_2^2 + y_2^2 + z_2^2} \qquad \text{(II')}$$

$$|x_1 x_2 + y_1 y_2 + z_1 z_2| \le \sqrt{x_1^2 + y_1^2 + z_1^2}\cdot\sqrt{x_2^2 + y_2^2 + z_2^2} \qquad \text{(III')}$$

(II) trở thành đẳng thức khi $\vec{u}$ và $\vec{v}$ cùng hướng, còn (III) trở thành đẳng thức khi $\vec{u}$ và $\vec{v}$ cùng phương, tức là $\vec{u} = \lambda\vec{v}$ hay:

$$\begin{cases} x_1 = \lambda x_2 \\ y_1 = \lambda y_2 \\ z_1 = \lambda z_2 \end{cases} \qquad \text{(IV)}$$

với $\lambda \ne 0$ ($\lambda > 0$ khi $\vec{u}, \vec{v}$ cùng hướng, $\lambda < 0$ khi $\vec{u}, \vec{v}$ cùng phương khác hướng).

Các bất đẳng thức (II'), (III') gợi ý cho ta có thể vận dụng chúng để giải một số bài toán: chứng minh bất đẳng thức, giải bất phương trình, phương trình, hệ phương trình hoặc bài toán cực trị. Sau đây ta hãy xét một số ví dụ.

---

### Ví dụ 1

*Chứng minh rằng với mọi số $a, b, c$ ta có $abc(a + b + c) \le a^4 + b^4 + c^4$.*

**Giải:** Khai triển vế trái thành $a^2 bc + ab^2 c + abc^2$ và xét các vectơ $\vec{u}(ab, bc, ca)$ và $\vec{v}(ca, ab, bc)$, ta có:

$$|\vec{u}| = \sqrt{a^2 b^2 + b^2 c^2 + c^2 a^2}, \qquad |\vec{v}| = \sqrt{c^2 a^2 + a^2 b^2 + b^2 c^2}.$$

Áp dụng (II) ta được:

$$abc(a + b + c) \le a^2 b^2 + b^2 c^2 + c^2 a^2.$$

Lại xét các vectơ $\vec{x}(a^2, b^2, c^2)$ và $\vec{y}(b^2, c^2, a^2)$ và áp dụng (II) một lần nữa ta được:

$$a^2 b^2 + b^2 c^2 + c^2 a^2 \le a^4 + b^4 + c^4.$$

Theo (IV), dễ thấy bất đẳng thức trở thành đẳng thức khi $a = b = c$.

---

### Ví dụ 2

*Chứng minh rằng nếu $a > c$, $b > c$ và $c > 0$ thì:*

$$\sqrt{c(a - c)} + \sqrt{c(b - c)} \le \sqrt{ab}.$$

**Giải:** Xét các vectơ $\vec{u}(\sqrt{c}, \sqrt{b - c})$ và $\vec{v}(\sqrt{a - c}, \sqrt{c})$, ta có: $|\vec{u}| = \sqrt{b}$, $|\vec{v}| = \sqrt{a}$. Áp dụng (II') ta được điều cần chứng minh, và theo (IV) bất đẳng thức trở thành đẳng thức khi:

$$\begin{cases} \sqrt{c} = \lambda\sqrt{a - c} \\ \sqrt{b - c} = \lambda\sqrt{c} \end{cases} \Rightarrow c = \frac{ab}{a + b}.$$

---

### Ví dụ 3

*Gọi $\alpha, \beta, \gamma$ là ba góc tạo bởi đường chéo của một hình hộp chữ nhật với $3$ cạnh phát xuất từ cùng một đỉnh. Chứng minh:*
1. $\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1$.
2. $\sqrt{4\cos^2\alpha + 1} + \sqrt{4\cos^2\beta + 1} + \sqrt{4\cos^2\gamma + 1} \le \sqrt{21}$.

*(Đề 54 câu I, Bộ đề thi tuyển sinh vào Đại học)*

**Giải:**

1) Lấy đường chéo của hình hộp chữ nhật làm vectơ đơn vị $\vec{e}$, ba cạnh phát xuất từ cùng một đỉnh của hộp làm ba trục tọa độ thì $\cos\alpha, \cos\beta, \cos\gamma$ là các tọa độ của $\vec{e}$, do đó:

$$\cos^2\alpha + \cos^2\beta + \cos^2\gamma = |\vec{e}|^2 = 1.$$

2) Xét các vectơ $\vec{u}\big(\sqrt{4\cos^2\alpha + 1},\; \sqrt{4\cos^2\beta + 1},\; \sqrt{4\cos^2\gamma + 1}\big)$ và $\vec{v}(1, 1, 1)$, ta có:

$$|\vec{u}| = \sqrt{4\cos^2\alpha + 1 + 4\cos^2\beta + 1 + 4\cos^2\gamma + 1} = \sqrt{7}, \qquad |\vec{v}| = \sqrt{3}.$$

Theo (II') ta có điều cần chứng minh; và từ (IV), bất đẳng thức trở thành đẳng thức khi

$$\sqrt{4\cos^2\alpha + 1} = \sqrt{4\cos^2\beta + 1} = \sqrt{4\cos^2\gamma + 1} \Rightarrow \cos\alpha = \cos\beta = \cos\gamma = \frac{1}{\sqrt{3}}.$$

---

### Ví dụ 4

*Giải bất phương trình:*

$$\sqrt{x - 1} + x - 3 \ge \sqrt{2(x - 3)^2 + 2x - 2}. \qquad (1)$$

*(Đề 109 câu II$_1$, Bộ đề thi tuyển sinh vào đại học)*

**Giải:** Với $x \ge 1$ xét các vectơ $\vec{u}(\sqrt{x - 1},\; x - 3)$ và $\vec{e}(1, 1)$, ta có $|\vec{u}| = \sqrt{x - 1 + (x - 3)^2}$ và $|\vec{e}| = \sqrt{2}$. Theo (II') bất phương trình $(1)$ chỉ có thể lấy dấu "$=$" và nhờ (IV) ta được:

$$\sqrt{x - 1} = x - 3 \Rightarrow x = 5.$$

---

### Ví dụ 5

*Giải bất phương trình:*

$$\sqrt{x + 1} + \sqrt{2x - 3} + \sqrt{50 - 3x} \le 12. \qquad (2)$$

**Giải:** Tập xác định của vế trái là $\dfrac{3}{2} \le x \le \dfrac{50}{3}$.

Xét các vectơ $\vec{u}(\sqrt{x + 1},\; \sqrt{2x - 3},\; \sqrt{50 - 3x})$ và $\vec{v}(1, 1, 1)$, ta có $|\vec{u}| = \sqrt{48} = 4\sqrt{3}$ và $|\vec{v}| = \sqrt{3}$. Theo (II') bất phương trình $(2)$ luôn thành bất đẳng thức đúng. Vậy nghiệm của $(2)$ là $\dfrac{3}{2} \le x \le \dfrac{50}{3}$.

---

### Ví dụ 6

*Cho $\alpha, \beta, \gamma$ là ba góc dương có $\alpha + \beta + \gamma = \dfrac{\pi}{2}$. Tìm giá trị lớn nhất của*

$$g = \sqrt{1 + \operatorname{tg}\alpha\operatorname{tg}\beta} + \sqrt{1 + \operatorname{tg}\beta\operatorname{tg}\gamma} + \sqrt{1 + \operatorname{tg}\gamma\operatorname{tg}\alpha}.$$

*(Đề 144 câu II$_2$, Bộ đề thi tuyển sinh vào đại học)*

**Giải:** Từ $\alpha + \beta = \dfrac{\pi}{2} - \gamma$ ta có

$$\operatorname{tg}(\alpha + \beta) = \operatorname{tg}\left(\frac{\pi}{2} - \gamma\right), \quad \text{hay} \quad \frac{\operatorname{tg}\alpha + \operatorname{tg}\beta}{1 - \operatorname{tg}\alpha\operatorname{tg}\beta} = \frac{1}{\operatorname{tg}\gamma}$$

$$\Rightarrow \operatorname{tg}\alpha\operatorname{tg}\beta + \operatorname{tg}\beta\operatorname{tg}\gamma + \operatorname{tg}\gamma\operatorname{tg}\alpha = 1.$$

Xét các vectơ $\vec{u}\big(\sqrt{1 + \operatorname{tg}\alpha\operatorname{tg}\beta},\; \sqrt{1 + \operatorname{tg}\beta\operatorname{tg}\gamma},\; \sqrt{1 + \operatorname{tg}\gamma\operatorname{tg}\alpha}\big)$ và $\vec{v}(1, 1, 1)$, ta có $|\vec{u}| = 2$ và $|\vec{v}| = \sqrt{3}$.

Theo (II') ta được

$$g = \sqrt{1 + \operatorname{tg}\alpha\operatorname{tg}\beta} + \sqrt{1 + \operatorname{tg}\beta\operatorname{tg}\gamma} + \sqrt{1 + \operatorname{tg}\gamma\operatorname{tg}\alpha} \le 2\sqrt{3},$$

từ đó $\max(g) = 2\sqrt{3}$ khi $\operatorname{tg}\alpha = \operatorname{tg}\beta = \operatorname{tg}\gamma$, tức $\alpha = \beta = \gamma = \dfrac{\pi}{6}$.

---

### Ví dụ 7

*Giải phương trình*

$$\sin x + \sqrt{2 - \sin^2 x} + \sin x\sqrt{2 - \sin^2 x} = 3. \qquad (3)$$

*(Đề 146 câu III$_1$, Bộ đề thi tuyển sinh vào Đại học)*

**Giải:** Xét vectơ $\vec{u}(\sin x,\; 1,\; \sqrt{2 - \sin^2 x})$ và $\vec{v}(1,\; \sqrt{2 - \sin^2 x},\; \sin x)$. Ta có $|\vec{u}| = |\vec{v}| = \sqrt{3}$.

Theo (III') ta có $|\vec{u}\cdot\vec{v}| = |\vec{u}|\cdot|\vec{v}| = 3$ và từ (IV) ta có hệ:

$$\begin{cases} \sin x = \lambda \\ 1 = \lambda\sqrt{2 - \sin^2 x} \\ \sqrt{2 - \sin^2 x} = \lambda\sin x \end{cases} \Rightarrow \lambda = 1 \text{ và } \sin x = 1 \Rightarrow x = \frac{\pi}{2} + 2k\pi \quad (k \in \mathbb{Z}).$$

---

### Ví dụ 8

*Chứng minh rằng hệ sau đây vô nghiệm:*

$$\begin{cases} x^4 + y^4 + z^4 = 1 \\ x^2 + y^2 + 2z^2 = \sqrt{7} \end{cases}$$

**Giải:** Xét các vectơ $\vec{u}(x^2, y^2, z^2)$ và $\vec{v}(1, 1, 2)$, ta có $|\vec{u}| = 1$, $|\vec{v}| = \sqrt{6}$. Theo hệ trên, ta có $\vec{u}\cdot\vec{v} = x^2 + y^2 + 2z^2 = \sqrt{7}$ và $|\vec{u}|\cdot|\vec{v}| = \sqrt{6}$; do đó $\vec{u}\cdot\vec{v} > |\vec{u}|\cdot|\vec{v}|$, điều này mâu thuẫn với (II). Vậy hệ trên vô nghiệm.

---

### Bài tập luyện tập

Qua các ví dụ trên rõ ràng ta thấy sự phong phú, tính hiệu quả, ngắn gọn của việc sử dụng tích vô hướng để giải một số bài toán thường gặp. Sau đây là một số đề toán để luyện tập:

1. Chứng minh bất đẳng thức: $\sin x \sin y \sin z + \cos x \cos y \cos z \le 1$.
2. Cho $a, b, c$ là $3$ số không âm và $a + b + c = 1$. Tìm giá trị lớn nhất của biểu thức: $F = \sqrt{a + b} + \sqrt{b + c} + \sqrt{c + a}$. *(Đáp số: $\sqrt{6}$.)*
3. Tìm giá trị lớn nhất của hàm số: $y = \sqrt{x - 1} + 2\sqrt{3 - x}$. *(Đáp số: $\sqrt{10}$.)*
4. Giải phương trình: $x\sqrt{x + 1} + \sqrt{3 - x} = 2\sqrt{x^2 + 1}$. *(Đáp số: $1$; $1 + \sqrt{2}$.)*
5. Giải hệ phương trình:

$$\begin{cases} x + y + z = 3 \\ x^2 + y^2 + z^2 = 3 \\ x^5 + y^5 + z^5 = 3. \end{cases}$$

*(Đáp số: $(1; 1; 1)$.)*
