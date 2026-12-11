---
layout: thtt_article
title: "Lời giải đề thi quốc gia chọn học sinh giỏi toán PTTH năm học 1995 – 1996 (Bảng B)"
slug: "06-loi-giai-de-thi-quoc-gia-chon-hoc-sinh-gioi-toan-ptth-1995-1996-bang-b"
section: "Các kì thi toán"
author: "Nguyễn Khắc Minh"
issue: 234
month: "12"
year: 1996
magazine_pages: "14–15, Bìa 4"
pages: "14–15, Bìa 4"
lang: vi
permalink: /thtt/234/06-loi-giai-de-thi-quoc-gia-chon-hoc-sinh-gioi-toan-ptth-1995-1996-bang-b/
---

## I — Đề thi

**Bài 1:** Hãy biện luận số nghiệm thực của hệ phương trình với ẩn $x, y$:
$$\begin{cases} x^3 y - y^4 = a^2 \\ x^2 y + 2xy^2 + y^3 = b^2 \end{cases}$$
theo các tham số thực $a, b$.

**Bài 2:** Cho hình tứ diện $ABCD$ nội tiếp trong mặt cầu tâm $O$ và $AB = AC = AD$. Gọi $G$ là trọng tâm tam giác $ACD$, gọi $E$ là trung điểm của $BG$ và $F$ là trung điểm của $AE$.
Chứng minh rằng $OF$ vuông góc với $BG$ khi và chỉ khi $OD$ vuông góc với $AC$.

**Bài 3:** Cho $n$ số ($n > 4$) đôi một khác nhau $a_1, a_2, \dots, a_n$. Hỏi có tất cả bao nhiêu hoán vị của $n$ số đó, mà trong mỗi hoán vị không có ba số nào trong bốn số $a_1, a_2, a_3, a_4$ nằm ở ba vị trí liên tiếp?

**Bài 4:** Hãy xác định tất cả các hàm số $f : \mathbb{Z} \to \mathbb{Z}$ thỏa mãn đồng thời hai điều kiện sau:
(1) $f(1995) = 1996$.
(2) Với mọi $n \in \mathbb{Z}$, nếu $f(n) = m$ thì $f(m) = n$ và $f(m + 3) = n - 3$.
($\mathbb{Z}$ là tập hợp các số nguyên.)

**Bài 5:** Xét các tam giác $ABC$ có độ dài cạnh $BC$ bằng $1$ và số đo góc $BAC$ bằng $\alpha$ cho trước $\left(\alpha > \dfrac{\pi}{3}\right)$. Hỏi tam giác nào có khoảng cách từ tâm đường tròn nội tiếp đến trọng tâm bé nhất? Hãy tính khoảng cách bé nhất đó theo $\alpha$.

**Bài 6:** Cho ba số thực không âm $x, y, z$ thỏa mãn điều kiện $xy + yz + zx + xyz = 4$. Chứng minh rằng:
$$x + y + z \ge xy + yz + zx.$$
Hỏi dấu bằng xảy ra khi nào?

---

## II — Lời giải

### Bài 1
Điều kiện có nghĩa của hệ: $x, y \in \mathbb{R}$. Viết lại hệ đã cho dưới dạng:
$$\begin{cases} y(x^3 - y^3) = a^2 & (1) \\ y(x + y)^2 = b^2 & (2) \end{cases}$$

Xét các trường hợp sau:

- **Trường hợp 1: $b = 0$.** Khi đó, $(2) \Leftrightarrow \left[\begin{array}{l} y = 0 \\ y = -x \end{array}\right.$ và do vậy hệ đã cho tương đương với:
  $$\begin{cases} y = 0 \\ y(x^3 - y^3) = a^2 \end{cases} \quad (I) \qquad \text{hoặc} \qquad \begin{cases} y = -x \\ y(x^3 - y^3) = a^2 \end{cases} \quad (II)$$
  Có $(II) \Leftrightarrow \begin{cases} y = -x \\ -2x^4 = a^2. \end{cases}$
  Từ đó:
  - Nếu $a \ne 0$ thì $(I)$ và $(II)$ cùng vô nghiệm, dẫn tới hệ đã cho vô nghiệm.
  - Nếu $a = 0$ thì $(I)$ có vô số nghiệm dạng $(x \in \mathbb{R}, y = 0)$, còn $(II)$ có duy nhất nghiệm $(x = 0, y = 0)$. Vì thế hệ đã cho sẽ có vô số nghiệm.

- **Trường hợp 2: $b \ne 0$.** Khi đó, từ $(1)$ và $(2)$ dễ thấy, nếu $(x, y)$ là nghiệm của hệ đã cho thì phải có $x, y > 0$. Vì thế:
  $$(2) \Leftrightarrow x = \frac{|b|}{\sqrt{y}} - y. \qquad (3)$$
  Thế $(3)$ vào $(1)$ ta được:
  $$y\left[\left(\frac{|b|}{\sqrt{y}} - y\right)^3 - y^3\right] = a^2. \qquad (4)$$
  Đặt $\sqrt{y} = t > 0$. Từ $(4)$ ta có phương trình sau (ẩn $t$):
  $$t^2\left[\left(\frac{|b|}{t} - t^2\right)^3 - t^6\right] = a^2 \Leftrightarrow \frac{(|b| - t^3)^3}{t} - t^8 = a^2$$
  $$\Leftrightarrow t^9 - (|b| - t^3)^3 + a^2 t = 0. \qquad (5)$$
  Xét hàm số $f(t) = t^9 - (|b| - t^3)^3 + a^2 t$ xác định trên $[0, +\infty)$ có:
  $$f'(t) = 9t^8 + 9(|b| - t^3)^2 t^2 + a^2 \ge 0 \quad \forall t \in [0, +\infty).$$
  Suy ra, hàm $f(t)$ đồng biến trên $[0, +\infty)$, và vì thế phương trình $(5)$ có tối đa một nghiệm trong $[0, +\infty)$. Mà $f(0) = -|b|^3 < 0$ và $f(\sqrt[3]{|b|}) = |b|^3 + \sqrt[3]{|b|}\,a^2 > 0$, nên phương trình $(5)$ có duy nhất nghiệm, kí hiệu là $t_0$, trong $(0, +\infty)$. Suy ra, hệ đã cho có duy nhất nghiệm $\left(x = \dfrac{|b|}{t_0} - t_0^2,\ y = t_0^2\right)$.

**Vậy, tóm lại:**
- Nếu $a = b = 0$ thì hệ đã cho có vô số nghiệm.
- Nếu $a$ tùy ý, $b \ne 0$ thì hệ đã cho có duy nhất nghiệm.
- Nếu $a \ne 0, b = 0$ thì hệ đã cho vô nghiệm.

---

### Bài 2 *(Bạn đọc tự vẽ hình)*
Gọi $R$ là bán kính mặt cầu ngoại tiếp tứ diện $ABCD$. Đặt $\overrightarrow{OA} = \vec{a}$, $\overrightarrow{OB} = \vec{b}$, $\overrightarrow{OC} = \vec{c}$ và $\overrightarrow{OD} = \vec{d}$. Ta có:
$$|\vec{a}| = |\vec{b}| = |\vec{c}| = |\vec{d}| = R. \qquad (6)$$

Từ $AB = AC = AD$ (gt) dễ dàng suy ra $\triangle AOB = \triangle AOC = \triangle AOD$. Kéo theo $\widehat{AOB} = \widehat{AOC} = \widehat{AOD}$. Kết hợp điều này với $(6)$ ta được:
$$\vec{a} \cdot \vec{b} = \vec{a} \cdot \vec{c} = \vec{a} \cdot \vec{d}. \qquad (7)$$

Từ các giả thiết về vị trí của $G, E, F$ dễ thấy có:
$$3\overrightarrow{BG} = \overrightarrow{BA} + \overrightarrow{BC} + \overrightarrow{BD} = \overrightarrow{OA} - \overrightarrow{OB} + \overrightarrow{OC} - \overrightarrow{OB} + \overrightarrow{OD} - \overrightarrow{OB} = \vec{a} + \vec{c} + \vec{d} - 3\vec{b}. \qquad (8)$$
$$4\overrightarrow{OF} = 2(\overrightarrow{OA} + \overrightarrow{OE}) = 2\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OG} = 2\overrightarrow{OA} + \overrightarrow{OB} + \frac{1}{3}(\overrightarrow{OA} + \overrightarrow{OC} + \overrightarrow{OD})$$
$$\Rightarrow 12\overrightarrow{OF} = 7\overrightarrow{OA} + 3\overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD} = 7\vec{a} + 3\vec{b} + \vec{c} + \vec{d}. \qquad (9)$$

Nhân vô hướng vế theo vế của $(8)$ và $(9)$, với chú ý tới $(7)$, ta được:
$$36\overrightarrow{BG} \cdot \overrightarrow{OF} = (\vec{a} + \vec{c} + \vec{d} - 3\vec{b})(7\vec{a} + 3\vec{b} + \vec{c} + \vec{d})$$
$$= 7\vec{a}^2 - 9\vec{b}^2 + \vec{c}^2 + \vec{d}^2 - 2\vec{a} \cdot \vec{d} + 2\vec{c} \cdot \vec{d}$$
$$= 7R^2 - 9R^2 + R^2 + R^2 + 2\vec{d}(\vec{c} - \vec{a}) = 2\overrightarrow{OD} \cdot \overrightarrow{AC}.$$

Do đó: $\overrightarrow{BG} \cdot \overrightarrow{OF} = 0 \Leftrightarrow \overrightarrow{OD} \cdot \overrightarrow{AC} = 0$, hay $BG \perp OF \perp OD \perp AC$ (tức $BG \perp OF \Leftrightarrow OD \perp AC$, đ.p.c.m.). $\blacksquare$

---

### Bài 3
Gọi $H$ là tập gồm tất cả các hoán vị của $(a_1, a_2, \dots, a_n)$; $H'$ là tập gồm tất cả các hoán vị thỏa yêu cầu đề bài. Kí hiệu:
- $H_1 = \{h \in H \mid \text{trong } h \text{ có đúng } 3 \text{ trong } 4 \text{ số } a_1, a_2, a_3, a_4 \text{ nằm ở } 3 \text{ vị trí liên tiếp}\}$.
- $H_2 = \{h \in H \mid \text{trong } h \text{ có } 4 \text{ số } a_1, a_2, a_3, a_4 \text{ nằm ở } 4 \text{ vị trí liên tiếp}\}$.

Hiển nhiên, có $H' = H \setminus (H_1 \cup H_2)$, $(H_1 \cup H_2) \subset H$ và $H_1 \cap H_2 = \varnothing$. Suy ra:
$$|H'| = |H| - |H_1| - |H_2|. \qquad (10)$$

- **Tìm $|H_1|$.** Lấy $i, j, k$ đôi một khác nhau mà $i, j, k \in \{1, 2, 3, 4\}$. Kí hiệu $a_l$ là số khác với $a_i, a_j, a_k$ và $a_l \in \{a_1, a_2, a_3, a_4\}$. Khi đó, sẽ có $(n - 2)!$ hoán vị của $a_i, a_l, a_5, \dots, a_n$, và dễ thấy có $2(n - 3)!$ hoán vị của $n - 2$ số nói trên mà trong mỗi hoán vị đều thấy $a_i$ và $a_l$ nằm ở $2$ vị trí liên tiếp. Suy ra, có $(n - 2)! - 2(n - 3)!$ hoán vị của $a_i, a_l, a_5, \dots, a_n$ mà trong mỗi hoán vị đều thấy $a_i$ và $a_l$ không nằm ở $2$ vị trí liên tiếp. Mỗi hoán vị loại này sẽ cho ta $3!$ hoán vị của $a_1, a_2, \dots, a_n$ mà trong mỗi hoán vị có đúng $3$ số $a_i, a_j, a_k$ trong $4$ số $a_1, a_2, a_3, a_4$ nằm ở $3$ vị trí liên tiếp. Từ đây, và do cách chọn $i, j, k$ ở trên, ta được:
  $$|H_1| = 3!\left[(n - 2)! - 2(n - 3)!\right] \cdot C_4^3 = 4!\left[(n - 2)! - 2(n - 3)!\right]. \qquad (11)$$

- **Tìm $|H_2|$.** Dễ dàng chứng minh được:
  $$|H_2| = 4!(n - 3)!. \qquad (12)$$

Thay $(11), (12)$ vào $(10)$, và với lưu ý $|H| = n!$, ta sẽ được:
$$|H'| = n! - 4!\left[(n - 2)! - (n - 3)!\right] = (n - 4)(n^2 + n - 18)(n - 3)!. \quad \blacksquare$$

---

### Bài 4
Viết lại điều kiện (2) của đề bài dưới dạng:
$$f(f(n)) = n \quad \text{và} \quad f(f(n) + 3) = n - 3 \quad \forall n \in \mathbb{Z}.$$

Từ đó $f(n - 3) = f(f(f(n) + 3)) = f(n) + 3\ \forall n \in \mathbb{Z}$, hay $f(n) = f(n - 3) - 3\ \forall n \in \mathbb{Z}$. Suy ra:
$$f(n) = \begin{cases} f(0) - 3k & \text{nếu } n = 3k,\ k \in \mathbb{Z} \\ f(1) - 3k & \text{nếu } n = 3k + 1,\ k \in \mathbb{Z} \\ f(2) - 3k & \text{nếu } n = 3k + 2,\ k \in \mathbb{Z}. \end{cases} \qquad (III)$$

Vì $1995 \vdots 3$ nên từ $f(1995) = 1996 \Rightarrow f(0) - 1995 = 1996 \Rightarrow f(0) = 3991\ (13) \Rightarrow 0 = f(3991)$.

Mà $3991 = 3 \times 1330 + 1$ nên $0 = f(1) - 3990 \Rightarrow f(1) = 3990\ (14)$.

Nhận thấy, nếu $f(2) = 3t,\ t \in \mathbb{Z}$ thì $2 = f(3t) = f(0) - 3t = 3991 - 3t \Rightarrow 3989 = 3t$, hay $3989 \vdots 3$. Điều vô lí đó cho thấy $f(2) \ne 3t\ \forall t \in \mathbb{Z}$.

Nếu $f(2) = 3t + 1,\ t \in \mathbb{Z}$ thì $2 = f(3t + 1) = f(1) - 3t = 3990 - 3t \Rightarrow 3988 = 3t$, hay $3988 \vdots 3$. Mâu thuẫn vừa nhận được cho thấy $f(2) \ne 3t + 1\ \forall t \in \mathbb{Z}$.

Như vậy, chỉ có thể $f(2) = 3t + 2,\ t \in \mathbb{Z}\ (15)$.

Thay $(13), (14), (15)$ vào $(III)$ ta được:
$$f(n) = \begin{cases} 3991 - n & \text{nếu } n \ne 3k + 2,\ k \in \mathbb{Z} \\ 3t + 4 - n & \text{nếu } n = 3k + 2,\ k \in \mathbb{Z} \end{cases}$$
với $t$ là số nguyên tùy ý.

Bằng cách thử trực tiếp, sẽ thấy tất cả các hàm vừa nhận được ở trên thỏa tất cả các điều kiện của đề bài. Vậy đó chính là tất cả các hàm số cần tìm. $\blacksquare$

---

### Bài 5 *(Bạn đọc tự vẽ hình)*
Coi $B$ và $C$ cố định. Vì các $\triangle ABC$ thỏa đề bài đối xứng từng cặp qua đường thẳng $BC$ nên chỉ cần xét các $\triangle ABC$ thỏa đề bài và nằm trong cùng một nửa mặt phẳng có bờ là đường thẳng $BC$.

Vì $\widehat{BAC} = \alpha$ nên $A$ chạy trên cung tròn $\mathcal{C}$ chứa góc $\alpha$ vẽ trên đoạn $BC$. Khi đó, trọng tâm $G$ của $\triangle ABC$ sẽ vạch nên cung tròn $\mathcal{C}_1$ — ảnh của cung tròn $\mathcal{C}$ qua phép vị tự tâm $M$ tỉ số $\dfrac{1}{3}$ ($M$ là trung điểm của $BC$), còn tâm $I$ đường tròn nội tiếp $\triangle ABC$ sẽ vạch nên cung tròn $\mathcal{C}_2$ chứa góc $\dfrac{\alpha + \pi}{2}$ vẽ trên đoạn $BC$. Vì $G, I$ nằm trong $\triangle ABC$ nên suy ra cung $\mathcal{C}_1$ và cung $\mathcal{C}_2$ nằm trong hình viên phân giới hạn bởi cung tròn $\mathcal{C}$ và đoạn $BC$.

Gọi $A_0, G_0, I_0$ lần lượt là điểm chính giữa của các cung $\mathcal{C}, \mathcal{C}_1, \mathcal{C}_2$. Ta có $A_0, G_0, I_0, M$ thẳng hàng (do cùng nằm trên đường trung trực của đoạn $BC$). Hơn nữa, dễ thấy $\triangle BA_0C$ cân tại $A_0$ và nhận $G_0, I_0$ tương ứng làm trọng tâm, tâm đường tròn nội tiếp. Từ đó suy ra:
$$\frac{MI_0}{I_0 A_0} = \frac{MB}{BA_0} = \sin\frac{\alpha}{2} > \frac{1}{2} \quad \left(\text{do } \frac{\pi}{3} < \alpha < \pi\right) \Rightarrow 2MI_0 > I_0 A_0 \Rightarrow MI_0 > \frac{1}{3}MA_0, \quad \text{hay } MI_0 > MG_0.$$

Kết hợp điều này với quan hệ giữa $\mathcal{C}$ và $\mathcal{C}_1$ (đã nêu ở trên) suy ra cung $\mathcal{C}_1$ nằm trong hình viên phân giới hạn bởi cung tròn $\mathcal{C}_2$ và đoạn $BC$. Từ đó, dễ dàng chứng minh được rằng với $P$ bất kì $\in \mathcal{C}_1$ và $Q$ bất kì $\in \mathcal{C}_2$ ta luôn có $PQ \ge G_0 I_0$, dấu "$=$" xảy ra $\Leftrightarrow P \equiv G_0$ và $Q \equiv I_0$. Vì thế, trong các $\triangle ABC$ thỏa đề bài chỉ có $\triangle$ cân $BA_0C$ là $\triangle$ có khoảng cách từ tâm đường tròn nội tiếp đến trọng tâm bé nhất.

Gọi $f(\alpha)$ là khoảng cách bé nhất vừa nói trên, ta có:
$$f(\alpha) = G_0 I_0 = MI_0 - MG_0 = \frac{1}{2}\cot\left(\frac{\alpha}{4} + \frac{\pi}{4}\right) - \frac{1}{6}\cot\frac{\alpha}{2}. \quad \blacksquare$$

---

### Bài 6
Từ giả thiết của đề bài:
$$xy + yz + zx + xyz = 4 \qquad (16)$$
ta có thể viết lại bất đẳng thức cần chứng minh dưới dạng tương đương:
$$x + y + z \ge 4 - xyz. \qquad (17)$$

Hơn thế, $(16)$ còn cho thấy trong $3$ số không âm $x, y, z$ chỉ có thể có tối đa một số bằng $0$.

Không mất tổng quát, giả sử $z = \min\{x, y, z\}$. Khi đó $x, y > 0$ và vì thế $(16) \Leftrightarrow z = \dfrac{4 - xy}{x + y + xy}$. Do đó:
$$(17) \Leftrightarrow x + y + \frac{4 - xy}{x + y + xy} \ge 4 - xy\cdot\frac{4 - xy}{x + y + xy}$$
$$\Leftrightarrow (x + y)^2 + xy(x + y) + 4 - xy \ge 4(x + y) + 4xy - 4xy + x^2 y^2$$
$$\Leftrightarrow (x + y - 2)^2 \ge xy(1 - x)(1 - y). \qquad (18)$$

- **Nếu $(1 - x)(1 - y) \le 0$** thì hiển nhiên $(18)$ là bất đẳng thức đúng. Dấu "$=$" ở $(18)$ xảy ra $\Leftrightarrow (x + y - 2)^2 = xy(1 - x)(1 - y) = 0 \Leftrightarrow x = y = 1$. Kết hợp với $(16)$ suy ra, dấu "$=$" ở $(17)$ xảy ra $\Leftrightarrow x = y = z = 1$.

- **Xét trường hợp $(1 - x)(1 - y) > 0$.** Khi đó, do $(x + y - 2)^2 \ge 4(1 - x)(1 - y) > 0\ (19)$ và $4 \ge xy > 0\ (20)$ (suy ra từ $(16)$) nên $(x + y - 2)^2 \ge xy(1 - x)(1 - y)$. Bất đẳng thức $(18)$ được chứng minh, và dấu "$=$" xảy ra $\Leftrightarrow$ dấu "$=$" đồng thời xảy ra ở $(19)$ và $(20) \Leftrightarrow x = y = 2$. Kết hợp với $(16)$ ta có, dấu "$=$" ở $(17)$ xảy ra $\Leftrightarrow x = y = 2,\ z = 0$.

Vậy, tóm lại bất đẳng thức của bài ra được chứng minh và dấu "$=$" ở bất đẳng thức đó xảy ra khi và chỉ khi hoặc $x = y = z = 1$ hoặc trong $3$ số $x, y, z$ có một số bằng $0$, còn $2$ số còn lại mỗi số bằng $2$.

**Chú ý:** Bằng cách vận dụng bất đẳng thức Côsi cho hai số, cũng như các định lí cơ bản về dấu của tam thức bậc hai các bạn còn có thể giải bài toán trên theo các cách khác khá đơn giản và ngắn gọn.
