---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/208 – Bài T10/208 và L1/208 – L2/208)"
slug: "02-giai-bai-ky-truoc-208"
section: "Giải bài kì trước"
author: "Tòa soạn"
issue: 212
month: "2"
year: 1995
magazine_pages: "3–9"
pages: "3–9"
lang: vi
permalink: /thtt/212/02-giai-bai-ky-truoc-208/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kì trước">
</figure>

## Bài T1/208

**Đề bài:** Cho các số nguyên $a, b, c$ thỏa mãn $a^2 = b + 1$. Xét dãy số $\{u_n\}_{n=0}^{\infty}$ được xác định bởi: $u_0 = 0$, $u_{n+1} = a u_n + \sqrt{b u_n^2 + c^2}$, $\forall n \in \mathbb{N}$. Chứng minh rằng dãy $\{u_n\}$ là dãy các số nguyên.

### Lời giải

**Cách 1** *(của Phạm Huy Tùng, 9A THCS Bế Văn Đàn, Hà Nội cùng 7 bạn khác tại Hà Nội, Thanh Hóa, Vinh, Nghệ An)*:

Từ $u_n = a u_{n-1} + \sqrt{b u_{n-1}^2 + c^2}$ ($\forall n \in \mathbb{N}^*$) suy ra:
$$u_n^2 - 2a u_{n-1} u_n + a^2 u_{n-1}^2 = b u_{n-1}^2 + c^2, \quad \forall n \in \mathbb{N}^*$$
$$\Rightarrow (a^2 - b) u_n^2 - 2a u_{n-1} u_n + u_{n-1}^2 = c^2 \quad (\text{vì } a^2 = b + 1)$$
$$\Rightarrow (a u_n - u_{n-1})^2 = b u_n^2 + c^2, \quad \forall n \in \mathbb{N}^*.$$

Do đó, với mọi $n \in \mathbb{N}^*$ ta có:
$$u_{n+1} = a u_n + |a u_n - u_{n-1}|. \tag{1}$$

Vì $u_0 = 0 \in \mathbb{Z}$ và $u_1 = a u_0 + \sqrt{b u_0^2 + c^2} = |c| \in \mathbb{Z}$, nên từ $(1)$ suy ra $u_n \in \mathbb{Z}$ với mọi $n \in \mathbb{N}$ (đpcm).

**Cách 2** *(của Trần Thị Ngọc Hải, 9T Lê Khiết, Quảng Ngãi và nhiều bạn khác)*:

Từ các giả thiết của bài toán dễ thấy:
$$u_{n+2}^2 - 2a u_{n+2} u_{n+1} + u_{n+1}^2 - c^2 = 0, \quad \forall n \in \mathbb{N}, \tag{2}$$
$$u_n^2 - 2a u_{n+1} u_n + u_{n+1}^2 - c^2 = 0, \quad \forall n \in \mathbb{N}. \tag{3}$$

Lấy $(2)$ trừ $(3)$ vế theo vế, ta được:
$$(u_{n+2} - u_n)(u_{n+2} + u_n - 2a u_{n+1}) = 0, \quad \forall n \in \mathbb{N}.$$

Suy ra với mọi $n \in \mathbb{N}$: nếu $u_n \in \mathbb{Z}$ và $u_{n+1} \in \mathbb{Z}$ thì $u_{n+2} \in \mathbb{Z}$ $(*)$. Vì $u_0 = 0 \in \mathbb{Z}$ và $u_1 = |c| \in \mathbb{Z}$ nên từ $(*)$ suy ra $u_n \in \mathbb{Z}$ với mọi $n \in \mathbb{N}$ (đpcm).

**Nhận xét:**
1. Tòa soạn nhận được lời giải của 105 bạn, trong đó có 40 bạn cho lời giải sai do mắc một trong hai suy luận sai lầm sau:
   - i) $a_n \cdot b_n = 0\;\forall n \iff [a_n = 0\;\forall n \text{ hoặc } b_n = 0\;\forall n]$.
   - ii) Từ $(2)$ và $(3) \Rightarrow u_n$ và $u_{n+2}$ là hai nghiệm của phương trình (ẩn $x$): $x^2 - 2a u_{n+1} x + u_{n+1}^2 - c^2 = 0 \;(4) \Rightarrow u_{n+2} + u_n = 2a u_{n+1}$ (theo định lí Vi-ét) $(5)$. *(Lưu ý: chỉ có $(5)$ khi tập hợp $\{u_{n+2}, u_n\}$ là tập nghiệm của phương trình $(4)$!)*
2. Có thể chứng minh được rằng: Nếu $a \le 0$ thì $u_{n+2} = u_n\;\forall n \in \mathbb{N}$; còn nếu $a > 0$ thì $u_{n+2} + u_n = 2a u_{n+1}\;\forall n \in \mathbb{N}$.

*— Nguyễn Khắc Minh*

---

## Bài T2/208

**Đề bài:** Cho ba số dương $x, y, z$ thỏa mãn $x + y + z = xyz$. Chứng minh rằng:
$$\frac{\sqrt{(1+y^2)(1+z^2)} - \sqrt{1+y^2} - \sqrt{1+z^2}}{yz} + \frac{\sqrt{(1+z^2)(1+x^2)} - \sqrt{1+z^2} - \sqrt{1+x^2}}{zx} + \frac{\sqrt{(1+x^2)(1+y^2)} - \sqrt{1+x^2} - \sqrt{1+y^2}}{xy} = 0.$$

### Lời giải

**Cách 1** *(của Nguyễn Việt Cường, 8H Nga Sơn, Thanh Hóa)*:

Đặt $x_0 = \dfrac{1}{x}$, $y_0 = \dfrac{1}{y}$, $z_0 = \dfrac{1}{z}$. Bài toán quy về chứng minh đẳng thức:
$$\sqrt{(1+x_0^2)(1+y_0^2)} + \sqrt{(1+y_0^2)(1+z_0^2)} + \sqrt{(1+z_0^2)(1+x_0^2)} = (x_0+y_0)\sqrt{1+z_0^2} + (y_0+z_0)\sqrt{1+x_0^2} + (z_0+x_0)\sqrt{1+y_0^2}$$
nếu $x_0 y_0 + y_0 z_0 + z_0 x_0 = 1$.

Thật vậy:
$$1 + x_0^2 = x_0 y_0 + y_0 z_0 + z_0 x_0 + x_0^2 = (x_0 + y_0)(x_0 + z_0).$$
Tương tự $1 + y_0^2 = (x_0 + y_0)(z_0 + y_0)$ và $1 + z_0^2 = (x_0 + z_0)(z_0 + y_0)$. Vậy:
$$\sqrt{(1+x_0^2)(1+y_0^2)} = (x_0 + y_0)\sqrt{(x_0+z_0)(z_0+y_0)} = (x_0 + y_0)\sqrt{1+z_0^2}.$$
Tương tự $\sqrt{(1+y_0^2)(1+z_0^2)} = (y_0 + z_0)\sqrt{1+x_0^2}$ và $\sqrt{(1+z_0^2)(1+x_0^2)} = (z_0 + x_0)\sqrt{1+y_0^2}$. Cộng lại ta có điều phải chứng minh.

**Cách 2** *(của đa số các bạn)*:

Đặt $x = \tan\alpha$, $y = \tan\beta$, $z = \tan\gamma$ trong đó $\alpha, \beta, \gamma \in \left(0, \dfrac{\pi}{2}\right)$. Từ điều kiện $\tan\alpha + \tan\beta + \tan\gamma = \tan\alpha\tan\beta\tan\gamma$ suy ra $\alpha + \beta + \gamma = \pi$. Thay vào và biến đổi lượng giác đơn giản ta dẫn đến vế trái bằng:
$$\frac{(\sin\alpha + \sin\beta + \sin\gamma) - \sin(\alpha+\beta) - \sin(\beta+\gamma) - \sin(\gamma+\alpha)}{\sin\alpha\sin\beta\sin\gamma} = 0$$
do điều kiện $\alpha + \beta + \gamma = \pi$.

**Nhận xét:**
1. Hoan nghênh nhiều bạn học sinh lớp 8–9 đã giải đúng bài này mà không dùng phép đặt lượng giác; lời giải của bạn Cường ở trên vừa sơ cấp vừa ngắn gọn.
2. Một vài bạn mắc sai lầm trong suy luận khi cho rằng vì $\tan A + \tan B + \tan C = \tan A\tan B\tan C$ (với $A, B, C$ là ba góc tam giác) nên phải có $x = \tan A, y = \tan B, z = \tan C$.

*— Đặng Hùng Thắng*

---

## Bài T3/208

**Đề bài:** Chứng minh rằng tam giác $ABC$ đều khi và chỉ khi:
$$\frac{1}{\sin^2 A} + \frac{1}{\sin^2 B} + \frac{1}{\sin^2 C} = \frac{1}{2\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}}.$$

### Lời giải *(dựa theo Vũ Minh Giang, 11B1 PTTH Bỉm Sơn, Thanh Hóa)*

Nhân cả hai vế với $\sin A \sin B \sin C$, ta được:
$$\frac{\sin B \sin C}{\sin A} + \frac{\sin C \sin A}{\sin B} + \frac{\sin A \sin B}{\sin C} = 4\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}. \tag{1}$$

Mà:
$$4\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2} = 2\left(\cos\frac{A+B}{2} + \cos\frac{A-B}{2}\right)\cos\frac{C}{2} = 2\sin\frac{C}{2}\cos\frac{C}{2} + 2\cos\frac{A-B}{2}\cos\frac{C}{2} = \sin C + \sin A + \sin B. \tag{2}$$

Vậy vế trái của $(1)$ bằng vế phải của $(2)$. Áp dụng định lí hàm số sin, ta có đẳng thức tương đương:
$$\frac{bc}{a} + \frac{ca}{b} + \frac{ab}{c} = a + b + c$$
$$\iff 2(b^2c^2 + c^2a^2 + a^2b^2) = 2a^2bc + 2b^2ca + 2c^2ab$$
$$\iff (ab - bc)^2 + (bc - ca)^2 + (ca - ab)^2 = 0$$
$$\iff a = b = c \iff \triangle ABC \text{ đều (đpcm).}$$

**Nhận xét:** Có 129 bài giải gửi về tòa soạn, tất cả đều giải đúng (nhiều lời giải tốt từ các trường PTTH ở Thanh Hóa, Hà Nội, Hải Phòng, Ninh Bình, Đắk Lắk...).

*— Đặng Viễn*

---

## Bài T4/208

**Đề bài:** Cho năm điểm phân biệt $A, B, C, D, E$ và một đường thẳng $d$ cùng nằm trong một mặt phẳng. Gọi $O$ là điểm sao cho $\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD} + \overrightarrow{OE} = \vec{0}$ (tức $O$ là trọng tâm của hệ điểm $\{A, B, C, D, E\}$) và $A', B', C', D', E', O'$ lần lượt là hình chiếu vuông góc trên $d$ của các điểm $A, B, C, D, E$ và $O$. Chứng minh rằng:
$$\overrightarrow{OO'} = \frac{1}{5}\left(\overrightarrow{AA'} + \overrightarrow{BB'} + \overrightarrow{CC'} + \overrightarrow{DD'} + \overrightarrow{EE'}\right).$$

### Lời giải *(dựa theo Vương Vũ Thắng, 10A chuyên toán ĐHTH Hà Nội và một số bạn khác)*

Ta giải bài toán tổng quát cho trường hợp $n$ điểm phân biệt $\{A_1, A_2, \dots, A_n\}$ có trọng tâm là $O$, nghĩa là:
$$\sum_{i=1}^{n} \overrightarrow{OA_i} = \vec{0}. \tag{1}$$

Qua $O$ dựng đường thẳng $\Delta$ vuông góc với $d$ (ở $O'$) và gọi $A_i''$ là hình chiếu vuông góc trên $\Delta$ của $A_i$ ($i = 1, 2, \dots, n$). Đặt:
$$\vec{s} = \sum_{i=1}^{n} \overrightarrow{OA_i}, \qquad \vec{s}' = \sum_{i=1}^{n} \overrightarrow{O'A_i'}, \qquad \vec{s}'' = \sum_{i=1}^{n} \overrightarrow{OA_i''}.$$

Vì $\overrightarrow{OA_i} = \overrightarrow{O'A_i'} + \overrightarrow{OA_i''}$ ($i = 1, 2, \dots, n$) nên $\vec{s} = \vec{s}' + \vec{s}''$, trong đó $\vec{s}'$ có phương của $d$, còn $\vec{s}''$ có phương của $\Delta \perp d$. Do đó $\vec{s} = \vec{0} \iff \vec{s}' = \vec{0}$ (và $\vec{s}'' = \vec{0}$), nghĩa là:
$$\sum_{i=1}^{n} \overrightarrow{OA_i} = \vec{0} \iff \sum_{i=1}^{n} \overrightarrow{O'A_i'} = \vec{0}. \tag{2}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/figures/fig-10-t4-208.svg' | relative_url }}" alt="Hình minh họa Bài T4/208 — Hình chiếu hệ điểm lên hai trục vuông góc">
  <figcaption>Hình minh họa Bài T4/208</figcaption>
</figure>

Lại vì $\overrightarrow{OA_i} = \overrightarrow{OO'} + \overrightarrow{O'A_i'} + \overrightarrow{A_i'A_i} = \overrightarrow{O'A_i'} + \overrightarrow{OO'} - \overrightarrow{A_iA_i'}$, nên:
$$\sum_{i=1}^{n} \overrightarrow{OA_i} = \sum_{i=1}^{n} \overrightarrow{O'A_i'} + \sum_{i=1}^{n} \left(\overrightarrow{OO'} - \overrightarrow{A_iA_i'}\right) = \sum_{i=1}^{n} \overrightarrow{O'A_i'} + n\overrightarrow{OO'} - \sum_{i=1}^{n} \overrightarrow{A_iA_i'}.$$

Từ $(1)$ và $(2)$ ta được $n\overrightarrow{OO'} - \sum_{i=1}^{n} \overrightarrow{A_iA_i'} = \vec{0}$, hay là:
$$\overrightarrow{OO'} = \frac{1}{n} \sum_{i=1}^{n} \overrightarrow{A_iA_i'}. \tag{3}$$
Đó là điều phải chứng minh.

**Nhận xét:**
1. Có 103 bạn tham gia giải bài toán này.
2. Kết quả không thay đổi khi thay hình chiếu vuông góc bởi hình chiếu song song hoặc thay hệ điểm phẳng bởi hệ điểm trong không gian và đường thẳng $d$ bởi mặt phẳng $\delta$.
3. Ý tưởng cơ bản là thiết lập hệ thức $(2)$ (có thể dùng chiếu véctơ, tích vô hướng hoặc phép đối xứng qua $d$).

*— Nguyễn Đăng Phát*

---

## Bài T5/208

**Đề bài:** Gọi $R$ là bán kính mặt cầu ngoại tiếp, $m_a, m_b, m_c, m_d$ là độ dài các trọng tuyến xuất phát lần lượt từ các đỉnh $A, B, C, D$ của một tứ diện $ABCD$. Chứng minh bất đẳng thức:
$$R \ge \frac{3}{16}(m_a + m_b + m_c + m_d).$$
Khi nào thì xảy ra đẳng thức?

### Lời giải

Gọi $O, G$ lần lượt là tâm mặt cầu ngoại tiếp và trọng tâm tứ diện $ABCD$, ta có:
$$4R^2 = OA^2 + OB^2 + OC^2 + OD^2 = (\overrightarrow{OG} + \overrightarrow{GA})^2 + (\overrightarrow{OG} + \overrightarrow{GB})^2 + (\overrightarrow{OG} + \overrightarrow{GC})^2 + (\overrightarrow{OG} + \overrightarrow{GD})^2$$
$$= 4OG^2 + 2\overrightarrow{OG}(\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD}) + GA^2 + GB^2 + GC^2 + GD^2 = 4OG^2 + \frac{9}{16}(m_a^2 + m_b^2 + m_c^2 + m_d^2).$$

Mà $m_a^2 + m_b^2 + m_c^2 + m_d^2 \ge \dfrac{1}{4}(m_a + m_b + m_c + m_d)^2$ (theo bất đẳng thức Bu-nhi-a-cốp-xki). Do đó:
$$4R^2 \ge \frac{9}{64}(m_a + m_b + m_c + m_d)^2 \implies R \ge \frac{3}{16}(m_a + m_b + m_c + m_d).$$

Dấu đẳng thức xảy ra khi và chỉ khi $G \equiv O$ (và $m_a = m_b = m_c = m_d$, vốn tự động thỏa mãn khi $G \equiv O$ vì $GA = GB = GC = GD = R$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/figures/fig-11-t5-208.svg' | relative_url }}" alt="Hình minh họa Bài T5/208 — Tứ diện ABCD với trọng tâm G và các trung điểm I, J">
  <figcaption>Hình minh họa Bài T5/208</figcaption>
</figure>

Gọi $I, J$ là các trung điểm tương ứng của $AB, CD$, ta có $G$ là trung điểm của $IJ$. Nếu $G \equiv O$ thì từ các tam giác cân $GAB, GCD$, ta có $GI \perp AB$, $GJ \perp CD$, nên các tam giác vuông $GIA, GIB, GIC, GID$ bằng nhau, suy ra $AB = CD$. Tương tự, ta cũng có $BC = DA$ và $CA = BD$. Vậy tứ diện $ABCD$ gần đều. Đảo lại, nếu tứ diện $ABCD$ gần đều thì $G \equiv O$.

Vậy đẳng thức xảy ra khi và chỉ khi tứ diện $ABCD$ gần đều.

**Nhận xét:** Trừ một vài bạn thu hẹp phạm vi xảy ra đẳng thức với tứ diện đều, còn lại các bạn đều giải đúng.

*— Đặng Viễn*

---

## Bài T6/208

**Đề bài:** Tìm số có 3 chữ số chia hết cho 9 sao cho thương số trong phép chia số ấy cho 9 bằng tổng bình phương các chữ số của số ấy.

### Lời giải *(theo Nguyễn Đăng Thắng, 9NK Thuận Thành, Hà Bắc)*

Gọi số phải tìm là $\overline{abc}$ ($0 < a \le 9$, $0 \le b, c \le 9$). Theo đầu bài ta có:
$$\overline{abc} = 9(a^2 + b^2 + c^2) \tag{1}$$
hay $9(11a + b) + (a + b + c) = 9(a^2 + b^2 + c^2)$ $(2)$.

Vì $\overline{abc} \;\vdots\; 9$ nên suy ra $a + b + c \;\vdots\; 9$. Vậy $a + b + c \in \{9, 18, 27\}$.

1. Nếu $a + b + c = 27$ suy ra $a = b = c = 9$. Ta thấy ngay $(1)$ không được thỏa mãn.
2. Nếu $a + b + c = 18$, ta có $c = 18 - (a + b)$ và $(2) \Rightarrow 11a + b + 2 = a^2 + b^2 + c^2$ $(3)$. Thay $c$ vào $(3)$:
   $$a + b = 2(a^2 + b^2 + ab - 23a - 18b + 161). \tag{4}$$
   Vậy $a + b$ là số chẵn, từ đó suy ra $c$ cũng là số chẵn. Đặt $c = 2n$ ($n \in \mathbb{N}$), thay $c = 2n$ và $b = 18 - (a + c)$ vào $(4)$ ta có phương trình bậc hai đối với $a$:
   $$a^2 - (23 - 2n)a + (4n^2 - 35n + 152) = 0,$$
   có $\Delta = -12(n^2 - 4n + 4) - 31 < 0$. Phương trình vô nghiệm, nghĩa là không tồn tại $\overline{abc}$.
3. Nếu $a + b + c = 9$, ta có $c = 9 - (a + b)$ và $(2) \Rightarrow 11a + b + 1 = a^2 + b^2 + c^2$ $(5)$. Thay $c$ vào $(5)$:
   $$a + b = 2(a^2 + b^2 + ab - 14a - 9b). \tag{6}$$
   Vậy $a + b$ là số chẵn, suy ra $c$ là số lẻ. Đặt $c = 2m + 1$ ($m \in \mathbb{N}$), suy ra $b = 8 - 2m - a$. Thay vào $(5)$ ta được phương trình bậc hai đối với $a$:
   $$a^2 + (2m - 13)a + (4m^2 - 13m + 28) = 0. \tag{7}$$
   Ta có $\Delta = (2m - 13)^2 - 4(4m^2 - 13m + 28) = 57 - 12m^2$. Phương trình $(7)$ có nghiệm khi và chỉ khi $\Delta \ge 0 \iff 57 - 12m^2 \ge 0 \implies m \in \{0, 1, 2\}$. Để $(7)$ có nghiệm nguyên thì $\Delta$ phải là số chính phương; chỉ có $m = 2$ cho $\Delta = 57 - 48 = 9 = 3^2$.
   - Với $m = 2$, $a = \dfrac{9 \pm 3}{2} \implies a = 6$ hoặc $a = 3$.
   - Nếu $a = 6$ thì $c = 5 \Rightarrow b = -2$ (loại).
   - Nếu $a = 3$ thì $c = 5 \Rightarrow b = 1$.

Vậy số phải tìm là $315$. Thử lại: $315 = 9(3^2 + 1^2 + 5^2)$.

**Nhận xét:** Rất nhiều bạn học sinh THCS trên cả nước (Hà Bắc, Hà Nội, Thái Bình, Thanh Hóa, Hà Tĩnh, Quảng Ngãi...) đã giải đúng bài này.

*— Tố Nguyên*

---

## Bài T7/208

**Đề bài:** Cho $a_1, a_2, \dots, a_n$ là các số dương lẻ *(phân biệt)*, tất cả đều không có ước nguyên tố lớn hơn $5$. Chứng minh rằng:
$$\frac{1}{a_1} + \frac{1}{a_2} + \dots + \frac{1}{a_n} < \frac{15}{8}.$$

### Lời giải *(của nhiều bạn)*

*Lưu ý:* Đề ra thiếu điều kiện «các số $a_1, \dots, a_n$ là phân biệt» (nếu thiếu có thể lấy $a_1 = a_2 = 1$). Đa số các bạn gửi lời giải đã phát hiện ra điều thiếu sót này.

Theo giả thiết, với mỗi $i$ ta có $a_i = 3^{\alpha_i} 5^{\beta_i}$ trong đó $\alpha_i, \beta_i \in \mathbb{N}$ và cặp $(\alpha_i, \beta_i) \ne (\alpha_j, \beta_j)$ nếu $i \ne j$.

Gọi $m = \max\{\alpha_i, \beta_i\}_{i=1}^{n}$, thì:
$$\frac{1}{a_1} + \dots + \frac{1}{a_n} < \left(1 + \frac{1}{3} + \dots + \frac{1}{3^m}\right)\left(1 + \frac{1}{5} + \dots + \frac{1}{5^m}\right) < \frac{3}{2} \cdot \frac{5}{4} = \frac{15}{8}$$
(vì $1 + a + \dots + a^m = \dfrac{1 - a^{m+1}}{1 - a} < \dfrac{1}{1 - a}$ với $0 < a < 1$).

**Nhận xét:** Một số bạn có lời giải sai khi cho rằng $a_i$ chỉ có dạng $3^k$ hoặc $5^t$.

*— Đặng Hùng Thắng*

---

## Bài T8/208

**Đề bài:** Chứng minh rằng nếu $r$ và $s$ là hai số thực cho trước thỏa mãn điều kiện $s^2 + r^3 > 0$ thì phương trình $x^3 + 3rx - 2s = 0$ có nghiệm số thực duy nhất là:
$$x = \sqrt[3]{s + \sqrt{s^2 + r^3}} + \sqrt[3]{s - \sqrt{s^2 + r^3}}. \tag{*}$$
Hãy áp dụng kết quả đó để giải các phương trình $x^3 + x + 1 = 0$ và $20x^3 - 15x^2 - 1 = 0$.

*(L.T.S.: Do sơ suất nên trong Đề bài đã in nhầm một dấu «$+$» ở $(*)$ thành dấu «$-$». Hầu hết các bạn gửi lời giải tới Tòa soạn đã chỉ ra thiếu sót nói trên và sửa lại cho đúng. Tòa soạn thành thật xin lỗi và chân thành cảm ơn các bạn.)*

### Lời giải *(của nhiều bạn)*

- Đặt $a = \sqrt[3]{s + \sqrt{s^2 + r^3}}$ và $b = \sqrt[3]{s - \sqrt{s^2 + r^3}}$, ta có $a^3 + b^3 = 2s$ và $ab = -r$. Viết lại phương trình đã cho dưới dạng:
  $$x^3 - 3abx - (a^3 + b^3) = 0 \iff x^3 - (a+b)^3 - 3ab[x - (a+b)] = 0$$
  $$\iff [x - (a+b)][x^2 + (a+b)x + a^2 - ab + b^2] = 0 \iff \begin{cases} x = a + b, \text{ hoặc} \\ x^2 + (a+b)x + a^2 - ab + b^2 = 0. \quad (1) \end{cases}$$
  Phương trình $(1)$ có $\Delta = (a+b)^2 - 4(a^2 - ab + b^2) = -3(a-b)^2 < 0$ (vì $a \ne b$ do $s^2 + r^3 > 0$) nên vô nghiệm. Từ đó suy ra phương trình đã cho có duy nhất nghiệm thực:
  $$x = a + b = \sqrt[3]{s + \sqrt{s^2 + r^3}} + \sqrt[3]{s - \sqrt{s^2 + r^3}}.$$

- Xét $x^3 + x + 1 = 0$ $(2) \iff x^3 + 3 \cdot \dfrac{1}{3} x - 2 \cdot \left(-\dfrac{1}{2}\right) = 0$. Vì $\left(\dfrac{1}{3}\right)^3 + \left(-\dfrac{1}{2}\right)^2 = \dfrac{31}{108} > 0$ nên phương trình $(2)$ có duy nhất nghiệm thực:
  $$x = \sqrt[3]{-\frac{1}{2} + \sqrt{\frac{31}{108}}} + \sqrt[3]{-\frac{1}{2} - \sqrt{\frac{31}{108}}}.$$

- Vì $x = 0$ không phải là nghiệm của phương trình $20x^3 - 15x^2 - 1 = 0$ $(3)$ nên $(3) \iff \left(\dfrac{1}{x}\right)^3 + 3 \cdot 5 \cdot \dfrac{1}{x} - 2 \cdot 10 = 0$ $(4)$. Đặt $t = \dfrac{1}{x}$, ta có $t^3 + 3 \cdot 5t - 2 \cdot 10 = 0$ $(5)$. Vì $10^2 + 5^3 = 225 = 15^2 > 0$ nên $(5)$ có duy nhất nghiệm thực:
  $$t = \sqrt[3]{10 + 15} + \sqrt[3]{10 - 15} = \sqrt[3]{25} - \sqrt[3]{5}.$$
  Từ đó phương trình $(3)$ có duy nhất nghiệm thực:
  $$x = \frac{1}{\sqrt[3]{25} - \sqrt[3]{5}} = \frac{5 + 5\sqrt[3]{5} + \sqrt[3]{25}}{20}.$$

**Nhận xét:** Phần lớn các bạn dùng khảo sát hàm số để chứng minh tính duy nhất nghiệm; một số bạn THCS (Minh Hải, Quảng Ngãi, Hà Nội, Hà Bắc) có lời giải đại số rất gọn gàng.

*— Nguyễn Khắc Minh*

---

## Bài T9/208

**Đề bài:** Cho tam giác $ABC$, vẽ các phân giác trong $AA_1, BB_1, CC_1$. Giả sử $AA_1$ cắt $B_1C_1$ tại $K$, $BB_1$ cắt $C_1A_1$ tại $E$, $CC_1$ cắt $A_1B_1$ tại $F$. Chứng minh rằng nếu $AK = BE = CF$ thì $ABC$ là tam giác đều.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/figures/fig-12-t9-208.svg' | relative_url }}" alt="Hình minh họa Bài T9/208 — Tam giác ABC và các phân giác AA1, BB1, CC1">
  <figcaption>Hình minh họa Bài T9/208</figcaption>
</figure>

### Lời giải

Theo tính chất đường phân giác ta dễ dàng có:
$$BA_1 = \frac{ac}{b+c}, \qquad BC_1 = \frac{ac}{a+b}.$$

Từ công thức tính đường phân giác $l_b = \dfrac{2ac\cos\frac{B}{2}}{a+c}$, áp dụng cho tam giác $BA_1C_1$ suy ra:
$$BE = \frac{2\,BC_1 \cdot BA_1 \cdot \cos\frac{B}{2}}{BC_1 + BA_1} = \frac{2ac}{a + 2b + c} \cos\frac{B}{2}.$$

Tương tự:
$$AK = \frac{2bc}{2a + b + c} \cos\frac{A}{2}.$$

Nếu $a > b$ thì $\dfrac{2ac}{a + 2b + c} > \dfrac{2bc}{2a + b + c}$ và $\widehat{A} > \widehat{B}$ tức $\cos\dfrac{B}{2} > \cos\dfrac{A}{2}$. Vậy $BE > AK$. Tương tự nếu $b > a$ thì $AK > BE$.

Mà $AK = BE$ nên $b = a$. Tương tự $BE = CF$ nên $a = c$. Suy ra $\triangle ABC$ đều.

**Nhận xét:** Nhiều học sinh từ các trường chuyên và PTTH trên cả nước (Hà Nội, Quảng Ninh, Hòa Bình, Vĩnh Phú, Hải Hưng, Thái Bình, Nam Hà, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Trị, Quảng Ngãi, Bình Định, Ninh Thuận, Long An, Vĩnh Long) đã gửi lời giải tốt cho bài toán này.

*— VKT*

---

## Bài T10/208

**Đề bài:** Cho tam giác $ABC$ không vuông có độ dài các cạnh $BC = a$, $CA = b$ và $AB = c$. Tìm trong mặt phẳng của tam giác một điểm $M$ sao cho các khoảng cách $x, y$ và $z$ từ $M$ lần lượt đến các đường thẳng chứa các cạnh $BC, CA$ và $AB$ tỉ lệ với độ dài các cạnh đó: $x : y : z = a : b : c$. Hãy chỉ rõ vị trí hình học của những điểm tìm được và tính khoảng cách từ những điểm đó đến các cạnh của tam giác đã cho.

### Lời giải

**a)** Trước hết, bằng định lí Ta-lét, ta dễ dàng chứng minh các mệnh đề:
1. Quỹ tích những điểm mà tỉ số khoảng cách đến hai cạnh của một góc $xOy$ bằng $k$ cho trước là một tia $Oz$ nằm trong góc đó ($Oz$ là tia phân giác khi $k = 1$).
2. Quỹ tích những điểm mà tỉ số khoảng cách đến hai đường thẳng cắt nhau $x'Ox, y'Oy$ (hoặc song song) bằng $k$ cho trước là hai đường thẳng đi qua $O$ (hoặc hai đường thẳng song song với hai đường thẳng song song đã cho).

**b)** Áp dụng mệnh đề thứ hai vào bài toán:
- Quỹ tích những điểm mà tỉ số khoảng cách đến hai đường thẳng $AB$ và $AC$ bằng $k_1 = \dfrac{c}{b}$ là hai đường thẳng đi qua $A$: $AX$ và $AX'$; trong đó $AX$ nằm trong góc $\widehat{BAC}$ và góc đối đỉnh với nó, còn $AX'$ là tiếp tuyến tại $A$ của đường tròn ngoại tiếp tam giác $ABC$.
- Quỹ tích những điểm mà tỉ số khoảng cách đến $BC$ và $BA$ bằng $k_2 = \dfrac{a}{c}$ là hai đường thẳng qua $B$: $BY$ và $BY'$ ($BY'$ là tiếp tuyến tại $B$ của đường tròn $(ABC)$).
- Quỹ tích những điểm mà tỉ số khoảng cách đến $CA$ và $CB$ bằng $k_3 = \dfrac{b}{a}$ là hai đường thẳng qua $C$: $CZ$ và $CZ'$ ($CZ'$ là tiếp tuyến tại $C$ của đường tròn $(ABC)$).

Từ đó suy ra điểm phải tìm là giao điểm của một trong hai đường thẳng $AX, AX'$ với một trong hai đường thẳng $BY, BY'$ (hoặc $CZ, CZ'$). Các bộ ba đường thẳng $(AX, BY, CZ)$, $(AX, BY', CZ')$, $(BY, CZ', AX')$, $(CZ, AX', BY')$ đồng quy lần lượt tại:
$$M_0 = AX \cap BY \cap CZ, \qquad M_1 = BY' \cap CZ', \qquad M_2 = CZ' \cap AX', \qquad M_3 = AX' \cap BY'.$$

Vì tam giác $ABC$ không vuông nên ta tìm được đúng 4 điểm $M_0, M_1, M_2, M_3$ thỏa mãn đề bài.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/figures/fig-13-t10-208.svg' | relative_url }}" alt="Hình minh họa Bài T10/208 — Điểm Lemoine M0 và giao điểm tiếp tuyến M1, M2, M3">
  <figcaption>Hình minh họa Bài T10/208</figcaption>
</figure>

Ngoài ra ta có các nhận xét thêm:
- $1^\circ$) Các điểm $M_1, M_2, M_3$ là giao điểm các tiếp tuyến tại $A, B, C$ với đường tròn ngoại tiếp $\triangle ABC$, còn $M_0$ là điểm đồng quy của ba đường đối trung (điểm Lemoine) của $\triangle ABC$.
- $2^\circ$) Gọi $A_i, B_i, C_i$ là hình chiếu của $M_i$ trên $BC, CA, AB$ thì $M_i B_i A_i C_i$ là hình bình hành với $i = 1, 2, 3$, còn $M_0$ là trọng tâm tam giác $A_0 B_0 C_0$.

**c)** Tính khoảng cách (gọi $S$ là diện tích tam giác $ABC$):
- Với điểm $M_0$:
  $$\frac{x}{a} = \frac{y}{b} = \frac{z}{c} = \frac{ax + by + cz}{a^2 + b^2 + c^2} = \frac{2S}{a^2 + b^2 + c^2} \implies x = \frac{2aS}{a^2+b^2+c^2},\; y = \frac{2bS}{a^2+b^2+c^2},\; z = \frac{2cS}{a^2+b^2+c^2}.$$
- Với điểm $M_1$:
  $$\frac{x}{a} = \frac{y}{b} = \frac{z}{c} = \frac{\pm(by + cz - ax)}{\pm(b^2 + c^2 - a^2)} = \frac{2S}{\pm(b^2 + c^2 - a^2)} \implies x = \frac{2aS}{\pm(b^2+c^2-a^2)},\; y = \frac{2bS}{\pm(b^2+c^2-a^2)},\; z = \frac{2cS}{\pm(b^2+c^2-a^2)},$$
  dấu $+$ hay $-$ tùy theo góc $A$ nhọn hay tù. Tương tự cho $M_2$ và $M_3$ (các mẫu số $b^2+c^2-a^2$, $c^2+a^2-b^2$, $a^2+b^2-c^2$ đều khác $0$ vì $\triangle ABC$ không vuông).

**Nhận xét:** Ít bạn có lời giải hoàn chỉnh chỉ rõ vị trí hình học bằng phép dựng hình (trừ bạn Lê Huy Khanh). Nhiều bạn tính gọn khoảng cách nhờ hệ thức $S(ABC) = |S(M_1CA) + S(M_1AB) - S(M_1BC)|$.

*— Nguyễn Đăng Phát*

---

## Bài L1/208

**Đề bài:** Một vật chuyển động chậm dần đều; xét 3 đoạn đường liên tiếp bằng nhau trước khi dừng lại thì đoạn ở giữa nó đi trong $1\text{ s}$. Tìm thời gian vật đi 3 đoạn đường bằng nhau kể trên.

### Hướng dẫn

Áp dụng công thức về chuyển động chậm dần đều. Gọi $v_1, v_2, v_3$ là vận tốc của vật ở đầu đoạn đường thứ nhất, đầu đoạn đường thứ hai và đầu đoạn đường thứ ba:
$$-v_1^2 = 6as, \qquad -v_2^2 = 4as, \qquad -v_3^2 = 2as, \qquad t_2 = \frac{v_3 - v_2}{a} = 1.$$

Từ đó suy ra:
$$t_3 = \sqrt{2} + 1, \qquad t_1 = (\sqrt{3} - \sqrt{2})(\sqrt{2} + 1), \qquad t = t_1 + t_2 + t_3 = \sqrt{3} + \sqrt{6} \text{ (s)}.$$

Cũng có thể dựa vào đồ thị vận tốc – thời gian để giải.

**Nhận xét:** Nhiều học sinh từ Quảng Bình, Quảng Nam – Đà Nẵng, Hà Nội, Thái Bình, Nghệ An, Đắk Lắk, Nam Hà, Huế đã gửi lời giải tốt.

*— OK*

---

## Bài L2/208

**Đề bài:** Trên vỏ của một quạt điện có các kí hiệu $\sim 110\text{ V} - 60\text{ W} - 50\text{ Hz}$. Khi nối hai đầu dây của quạt vào 2 cực của chiếc pin có suất điện động $1{,}5\text{ V}$ và điện trở trong nhỏ không đáng kể thì cường độ dòng điện chạy qua quạt là $0{,}025\text{ A}$.
1. Tìm điện trở $R_0$ và hệ số công suất định mức của quạt điện.
2. Muốn dùng quạt điện trên ở ổ điện xoay chiều $220\text{ V} - 50\text{ Hz}$ người ta mắc nối tiếp cho nó một tụ điện. Tìm điện dung thích hợp của tụ điện.

### Hướng dẫn giải

1. Điện trở thuần của quạt:
   $$R_0 = \frac{E}{I} = \frac{1{,}5}{0{,}025} = 60\,\Omega.$$
   Hệ số công suất định mức:
   $$k = \cos\varphi = \frac{P}{UI} = \frac{P R_0}{U^2 \cos\varphi} \implies \cos\varphi = \frac{\sqrt{P R_0}}{U} = \frac{\sqrt{60 \cdot 60}}{110} = \frac{6}{11}.$$

2. Tổng trở và cảm kháng của quạt:
   $$Z = \frac{R_0}{\cos\varphi} = 110\,\Omega \implies Z_L = \sqrt{Z^2 - R_0^2} = 10\sqrt{85}\,\Omega.$$
   Cường độ dòng điện định mức:
   $$I = \frac{P_{\text{đm}}}{U_{\text{đm}} \cos\varphi} = 1\text{ A}.$$
   Khi mắc nối tiếp tụ điện ở nguồn $U_0 = 220\text{ V}$, điện áp trên điện trở là $U_{R_0} = I R_0 = 60\text{ V}$:
   $$|U_L - U_C| = \sqrt{U_0^2 - U_{R_0}^2} = 80\sqrt{7}\text{ V} \implies |Z_L - Z_C| = 80\sqrt{7}\,\Omega.$$
   Vì $Z_L = 10\sqrt{85} < 80\sqrt{7}\,\Omega$ nên $Z_C - Z_L = 80\sqrt{7}\,\Omega$, suy ra:
   $$C = \frac{1}{\omega Z_C} = \frac{1}{100\pi (10\sqrt{85} + 80\sqrt{7})} \approx 10{,}48\,\mu\text{F}.$$

**Nhận xét:** Lời giải đúng và tốt gồm có Đạo Lý (Thái Bình), Phan Hoàng Việt (Bình Định), Vũ Ngọc Thắng (Hà Nội – Amsterdam).

*— OK*
