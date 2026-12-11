---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/213 – Bài T10/213 và L1/213 – L2/213)"
slug: "03-giai-bai-ky-truoc-213"
section: "Giải bài kì trước"
author: "Ban Biên tập Toán học và Tuổi trẻ"
issue: 217
month: "7"
year: 1995
magazine_pages: "3–9"
pages: "3–9"
lang: vi
permalink: /thtt/217/03-giai-bai-ky-truoc-213/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/217/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

### Bài T1/213

**Đề bài.** Tìm các chữ số khác không $a, b, c$ thỏa mãn $\overline{abbc} = \overline{ab} \times \overline{ac} \times 7$.

**Lời giải** *(của các bạn Trần Thị Ngọc Hải, Lương Tuấn Anh, Mai Thịnh Hiệp, Mai Vinh Quang, Phạm Thu Hương)*.

Ta có:

$$\overline{abbc} = \overline{ab}\cdot\overline{ac}\cdot 7 \iff 100\overline{ab} + \overline{bc} = 7(\overline{ab})(\overline{ac}) \iff \overline{ab}(7\overline{ac} - 100) = \overline{bc}$$

$$\iff 7\overline{ac} - 100 = \frac{\overline{bc}}{\overline{ab}}.$$

Vì $0 < \dfrac{\overline{bc}}{\overline{ab}} < 10$ nên $0 < 7\overline{ac} - 100 < 10$, suy ra:

$$14 < \frac{100}{7} < \overline{ac} < \frac{110}{7} < 16.$$

Vậy $\overline{ac} = 15$. Thay vào ta được:

$$\overline{1bb5} = \overline{1b} \times 15 \times 7 \iff 1005 + 110b = 1050 + 105b \iff 5b = 45 \iff b = 9.$$

Thử lại: $1995 = 19 \cdot 15 \cdot 7$ (thỏa mãn).

Vậy $a = 1, b = 9, c = 5$.

*Nhận xét (Đặng Hùng Thắng).* Bài này có gần 250 bạn tham gia giải với nhiều cách khác nhau; cách giải nêu trên là ngắn gọn nhất. Nhiều bạn đến từ Ninh Bình, Hà Nội, Quảng Ngãi, Vĩnh Phú, Thanh Hóa, Vĩnh Long, Nghệ An, Long An, Thái Bình, Hà Bắc… có lời giải tốt.

---

### Bài T2/213

**Đề bài.** Cho ba số $a, b, c$ thỏa mãn điều kiện $a + b + c = 2s$. Chứng minh bất đẳng thức:

$$\frac{ab}{s - c} + \frac{bc}{s - a} + \frac{ac}{s - b} \ge 4s \qquad (1)$$

**Lời giải.** Trước hết, rất hoan nghênh các bạn đều phát hiện sơ suất của đề ra không nêu rõ $a, b, c$ là độ dài ba cạnh của một tam giác và đã tự bổ sung điều đó.

Đặt $x = a + b - c$, $y = b + c - a$, $z = c + a - b$, ta có $x, y, z > 0$ và $x + y + z = a + b + c = 2s$. Suy ra $(x + y)(x + z) = 4ab$, $(y + z)(y + x) = 4bc$, $(z + x)(z + y) = 4ac$. Do đó:

$$(1) \iff \frac{4ab}{2(s - c)} + \frac{4bc}{2(s - a)} + \frac{4ac}{2(s - b)} \ge 8s$$

$$\iff \frac{(x + y)(x + z)}{x} + \frac{(y + z)(y + x)}{y} + \frac{(z + x)(z + y)}{z} \ge 4(x + y + z)$$

$$\iff \frac{yz}{x} + \frac{zx}{y} + \frac{xy}{z} \ge x + y + z \qquad (2)$$

Không làm mất tính tổng quát, ta coi như $x \ge y \ge z > 0$. Thế thì $\dfrac{1}{x} \le \dfrac{1}{y} \le \dfrac{1}{z}$ và $yz \le zx \le xy$. Áp dụng bất đẳng thức Trê-bư-sép (Chebyshev), ta có:

$$\frac{yz}{x} + \frac{zx}{y} + \frac{xy}{z} \ge \frac{yz}{y} + \frac{zx}{z} + \frac{xy}{x} = x + y + z.$$

Vậy (2) đúng, suy ra (1) đúng.

*Nhận xét (Đặng Viễn).* Có 85 bạn giải bài này và đều giải đúng với nhiều cách biến đổi đồng nhất khác nhau. Lời giải vận dụng bất đẳng thức Trê-bư-sép rất gọn và tiện. Một số lời giải tốt của các bạn Hoàng Mạnh Cường (Quảng Bình), Mai Đức Thanh (Đăk Lăk), Vũ Đức Phú (TP Hồ Chí Minh), Trương Cao Dũng (Thanh Hóa).

---

### Bài T3/213

**Đề bài.** Cho $\triangle ABC$ có chu vi bằng $2$. Chứng minh rằng:

$$\frac{52}{27} \le a^2 + b^2 + c^2 + 2abc < 2.$$

**Lời giải** *(theo Lê Phú Thành, Quảng Ngãi và Phạm Nguyễn Thu Trang, Hà Nội)*.

Vì $a, b, c$ là ba cạnh của một tam giác mà $a + b + c = 2$ nên suy ra $a < 1, b < 1, c < 1$. Ta có:

$$(1 - a)(1 - b)(1 - c) > 0 \qquad (1)$$

Mặt khác theo bất đẳng thức Côsi đối với $3$ số dương $(1 - a), (1 - b), (1 - c)$ ta có:

$$(1 - a)(1 - b)(1 - c) \le \left(\frac{3 - (a + b + c)}{3}\right)^3 = \frac{1}{27} \qquad (2)$$

Từ (1) và (2) ta có:

$$0 < (1 - a)(1 - b)(1 - c) \le \frac{1}{27}$$

$$\iff 0 < 1 + ab + bc + ca - (a + b + c) - abc \le \frac{1}{27}$$

$$\iff 1 < ab + bc + ca - abc \le \frac{28}{27}$$

$$\iff 2 < (a + b + c)^2 - (a^2 + b^2 + c^2 + 2abc) \le \frac{56}{27}$$

$$\iff \frac{52}{27} \le a^2 + b^2 + c^2 + 2abc < 2 \quad \text{(đpcm)}.$$

Dấu "$=$" xảy ra khi và chỉ khi $a = b = c = \dfrac{2}{3}$, nghĩa là tam giác $ABC$ đều.

*Nhận xét (Tố Nguyên).* Rất nhiều bạn ở Hà Nội, Hà Bắc, Hải Phòng, Hải Hưng, Nam Hà, Thanh Hóa, Nghệ An, Quảng Bình, Quảng Trị, TP Hồ Chí Minh… gửi lời giải đúng và tốt cho bài toán này.

---

### Bài T4/213

**Đề bài.** Cho tam giác $ABC$, đường cao $AH$. Gọi $M, N$ là trung điểm của $AB$ và $AC$. Hãy chứng minh ba đường tròn ngoại tiếp các tam giác $HBM, HCN$ và $AMN$ giao nhau tại điểm $K$ và đường $HK$ kéo dài cắt $MN$ tại trung điểm của nó.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/217/figures/fig-01-t4-213.svg' | relative_url }}" alt="Hình vẽ Bài T4/213">
  <figcaption>Hình vẽ Bài T4/213</figcaption>
</figure>

**Lời giải.** Gọi $K$ là giao điểm của các đường tròn ngoại tiếp $\triangle HBM, \triangle HCN$. Từ các tứ giác nội tiếp $MBHK, NCHK$, ta có:

$$\widehat{MKH} = 180^\circ - \widehat{B}, \qquad \widehat{NKH} = 180^\circ - \widehat{C}.$$

Suy ra:

$$\widehat{MKN} = 360^\circ - \left(\widehat{MKH} + \widehat{NKH}\right) = 360^\circ - \left(360^\circ - \widehat{B} - \widehat{C}\right) = \widehat{B} + \widehat{C}.$$

Vậy tứ giác $AMKN$ nội tiếp vì có $\widehat{A} + \widehat{MKN} = \widehat{A} + \widehat{B} + \widehat{C} = 180^\circ$, suy ra điều phải chứng minh thứ nhất.

Do $HM$ là trung tuyến thuộc cạnh huyền nên $MH = MB$ và $\triangle MBH$ cân. Gọi $O_1$ là tâm đường tròn ngoại tiếp $\triangle MBH$, ta có $O_1M$ là trung trực của $BH$, hay $O_1M \perp BH$. Do $MN$ là đường trung bình của $\triangle ABC$ nên $MN \parallel BH$, do đó $MN \perp O_1M$, hay $MN$ tiếp xúc với $(O_1)$. Tương tự $MN$ cũng tiếp xúc với đường tròn ngoại tiếp $\triangle NCH$.

Gọi $I$ là giao điểm của $KH$ với $MN$, ta có $IM^2 = IK\cdot IH = IN^2$, hay $IM = IN$, và $I$ là trung điểm của $MN$ (đpcm).

*Nhận xét (Đặng Viễn).* Có 175 bài giải và đều giải đúng. Các lời giải tốt tiêu biểu thuộc về Võ Quỳnh Anh (Hà Nội), Hoàng Mạnh Cường (Quảng Bình), Nguyễn Đức Linh (Quảng Trị), Nguyễn Đức Thành (TP HCM), Trần Hữu Nhơn (Vĩnh Long).

---

### Bài T5/213

**Đề bài.** Dựng ra phía ngoài tam giác $ABC$ hai tam giác cân đồng dạng $ABE, ACF$ ($AB, AC$ là hai đáy của các tam giác cân). Gọi $H, K$ lần lượt là trực tâm của tam giác $ABE, ACF$; $D$ là trung điểm của $BC$. Chứng minh tam giác $DHF$ đồng dạng với tam giác $DKE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/217/figures/fig-02-t5-213.svg' | relative_url }}" alt="Hình vẽ Bài T5/213">
  <figcaption>Hình vẽ Bài T5/213</figcaption>
</figure>

**Lời giải** *(của bạn Hồ Từ Vũ, 8T, Lê Khiết, Quảng Ngãi)*.

Gọi $M, N$ lần lượt là trung điểm của $AB, AC$. Từ $\triangle ABE \sim \triangle ACF$ suy ra $\widehat{HBA} = \widehat{HAB} = \widehat{KAC} = \widehat{ACK}$.

Mà $\widehat{ACK} + \widehat{CAF} = 90^\circ$ nên $\widehat{KAC} + \widehat{CAF} = 90^\circ$.

Do đó $\widehat{HAF} = 90^\circ + \widehat{BAC} = \widehat{DNF}$ (dễ thấy $\widehat{BAC} = \widehat{DNC}$).

Mặt khác $\widehat{CAK} = \widehat{AFN} = \widehat{CFK}$ nên $\triangle AHM \sim \triangle FAN \sim \triangle AKN$.

Suy ra:

$$\frac{AF}{AH} = \frac{FN}{AM} = \frac{FN}{ND}$$

(do $ND$ là đường trung bình nên $ND = AM$).

Từ đó $\triangle AHF \sim \triangle NDF \implies \widehat{AFH} = \widehat{NFD}$.

Suy tiếp ra $\widehat{AFN} = \widehat{HFD}$ và $\dfrac{AF}{FN} = \dfrac{HF}{DF}$, suy ra:

$$\triangle AFN \sim \triangle HFD \qquad (1)$$

Tương tự:

$$\triangle AEM \sim \triangle KED \qquad (2)$$

Mà $\triangle AEM \sim \triangle AFN$ nên từ (1) và (2) suy ra $\triangle EDK \sim \triangle FHD$ (đpcm).

*Nhận xét (Vũ Kim Thủy).* Bên cạnh lời giải trên của bạn Hồ Từ Vũ, nhiều bạn học sinh từ Hà Bắc, Hà Nội, Nam Hà, Hải Phòng, Thái Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Thừa Thiên – Huế, Quảng Ngãi, Phú Yên, Đăk Lăk, Đồng Nai, TP Hồ Chí Minh cũng gửi lời giải tốt.

---

### Bài T6/213

**Đề bài.** Ba dãy số $\{x_n\}_{n=0}^\infty, \{y_n\}_{n=0}^\infty, \{z_n\}_{n=0}^\infty$ thỏa mãn $x_0, y_0, z_0$ đều dương và:

$$x_{n+1} = y_n + \frac{1}{z_n}, \qquad y_{n+1} = z_n + \frac{1}{x_n}, \qquad z_{n+1} = x_n + \frac{1}{y_n}$$

với mọi $n \ge 0$. Chứng minh rằng tồn tại các hằng số dương $s$ và $t$ sao cho $s\sqrt{n} \le x_n \le t\sqrt{n}$ với mọi $n \ge 1$.

**Lời giải** *(của Trịnh Hữu Trung, 10T Lam Sơn – Thanh Hóa)*.

Với mỗi $n \in \mathbb{N}$ đặt $t_n = \max\{x_n, y_n, z_n\}$ và $v_n = \min\{x_n, y_n, z_n\}$.

Từ các giả thiết của bài ra, dễ thấy:

$$t_{n+1} \le t_n + \frac{1}{v_n} \quad \forall n \in \mathbb{N} \qquad (1)$$

và

$$v_{n+1} \ge v_n + \frac{1}{t_n} \quad \forall n \in \mathbb{N} \qquad (2)$$

Suy ra $v_n \ge v_0$ ($\forall n \in \mathbb{N}$) và $\dfrac{t_{n+1}}{v_{n+1}} \le \dfrac{t_n}{v_n}$ ($\forall n \in \mathbb{N}$). Do đó $\dfrac{t_n}{v_n} \le \dfrac{t_0}{v_0}$ với mọi $n \in \mathbb{N}$.

Vì vậy, từ (1) và (2) ta có với mọi $n \ge 1$:

$$t_n^2 \le t_{n-1}^2 + 2\cdot\frac{t_{n-1}}{v_{n-1}} + \frac{1}{v_{n-1}^2} \le t_{n-1}^2 + 2\cdot\frac{t_0}{v_0} + \frac{1}{v_0^2}$$

$$\implies t_n^2 \le t_0^2 + n\left(2\cdot\frac{t_0}{v_0} + \frac{1}{v_0^2}\right) \le n\left(t_0 + \frac{1}{v_0}\right)^2$$

$$\implies t_n \le \left(t_0 + \frac{1}{v_0}\right)\sqrt{n} \quad \forall n \ge 1 \qquad (3)$$

Mặt khác, với mọi $n \ge 1$:

$$v_n^2 \ge v_{n-1}^2 + 2\cdot\frac{v_{n-1}}{t_{n-1}} + \frac{1}{t_{n-1}^2} > v_{n-1}^2 + 2\cdot\frac{v_0}{t_0}$$

$$\implies v_n^2 > v_0^2 + 2n\cdot\frac{v_0}{t_0} > 2n\cdot\frac{v_0}{t_0}$$

$$\implies v_n > \sqrt{\frac{2v_0}{t_0}}\cdot\sqrt{n} \quad \forall n \ge 1 \qquad (4)$$

Do $v_n \le x_n \le t_n$ ($\forall n \ge 1$) nên từ (3) và (4) ta được: khi chọn $s = \sqrt{\dfrac{2v_0}{t_0}}$ và $t = t_0 + \dfrac{1}{v_0}$ thì $s\sqrt{n} \le x_n \le t\sqrt{n}$ với mọi $n \ge 1$.

*Nhận xét (Nguyễn Khắc Minh).* Ngoài bạn Trịnh Hữu Trung, các bạn Phạm Đình Trường (Hải Phòng), Trịnh Thế Huynh (Nam Hà), Phạm Minh Tuân và Sao Đỏ (Thanh Hóa) có lời giải tốt.

---

### Bài T7/213

**Đề bài.** Tìm tất cả các hàm $f: \mathbb{R} \to \mathbb{R}$ tăng thực sự và thỏa mãn:

$$f(f(x) + y) = f(x + y) + 1 \quad \forall x, y \in \mathbb{R}.$$

**Lời giải.**

- **Cách 1** *(của bạn Nguyễn Lê Lực, THCS Đầm Dơi, Minh Hải)*.

Cho $y = 0$ ta được:

$$f(f(x)) = f(x) + 1 \qquad (1)$$

Suy ra $f(x) = f(f(x)) - 1$, do đó:

$$f(f(x)) = f\big(f(f(x)) - 1\big) = f(f(x) - 1) + 1 \qquad (2)$$

(theo giả thiết với $y = -1$ và $x$ thay bởi $f(x)$).

Từ (1) và (2) suy ra:

$$f(x) = f(f(x) - 1) \qquad (3)$$

Vì $f$ tăng thực sự nên đơn ánh; từ (3) suy ra $x = f(x) - 1$ hay $f(x) = x + 1$. Thử lại thấy $f(x) = x + 1$ thỏa mãn.

- **Cách 2** *(của bạn Nguyễn Quang Ngọc, Quảng Trị và Trịnh Hữu Trung, Thanh Hóa)*.

Cho $y = 0$ ta được $f(f(x)) = f(x) + 1$ (1).

Cho $x = 0$ ta được $f(f(0) + y) = f(y) + 1$, hay $f(f(0) + x) = f(x) + 1$ (2).

Từ (1), (2) và tính tăng thực sự của $f$ ta suy ra $f(x) = x + f(0)$. Thay vào phương trình ban đầu:

$$f(f(x) + y) = f(x) + y + f(0) = x + y + 2f(0), \qquad f(x + y) + 1 = x + y + f(0) + 1.$$

Suy ra $f(0) = 1$, vậy $f(x) = x + 1$. Thử lại thấy thỏa mãn.

*Nhận xét (Đặng Hùng Thắng).* Do sơ suất in ấn nên phần đề tiếng Việt bị in thành $f(f(x) + y) = f(x + 1) + 1$, song hầu hết các bạn đều giải theo bản tiếng Anh (in đúng); một số bạn như Lê Minh Hiếu, Trần Tuấn Bảo, Tạ Thị Bích Hạnh cũng chỉ ra nếu theo đề in sai thì không tồn tại hàm $f$. Nhiều bạn ở Nam Hà, Huế, Thái Bình, Hà Nội, Đà Nẵng giải tốt bài này.

---

### Bài T8/213

**Đề bài.** Cho tam giác nhọn $ABC$. Chứng minh rằng:

$$(\sin A)^{\sin A}\cdot(\sin B)^{\sin B}\cdot(\sin C)^{\sin C} > \left(\frac{2}{3}\right)^{\frac{3\sqrt{3}}{2}}.$$

**Lời giải** *(của đa số các bạn)*.

Sử dụng các hệ thức cơ bản trong tam giác:

$$0 < \sin A + \sin B + \sin C \le \frac{3\sqrt{3}}{2},$$

$$\sin^2 A + \sin^2 B + \sin^2 C = 2 + 2\cos A\cos B\cos C.$$

Ta có $\sin A + \sin B + \sin C \ge \sin^2 A + \sin^2 B + \sin^2 C$. Từ giả thiết tam giác $ABC$ nhọn ($\cos A, \cos B, \cos C > 0$), ta nhận được:

$$2 < \sin A + \sin B + \sin C \le \frac{3\sqrt{3}}{2}.$$

Xét hàm số $f(x) = x\ln x$ trên $(0, +\infty)$. Ta thấy $f''(x) = \dfrac{1}{x} > 0$ với mọi $x > 0$ (hàm lồi), nên theo bất đẳng thức Jensen:

$$\frac{f(\sin A) + f(\sin B) + f(\sin C)}{3} \ge f\!\left(\frac{\sin A + \sin B + \sin C}{3}\right).$$

Từ đó suy ra:

$$(\sin A)^{\sin A}\cdot(\sin B)^{\sin B}\cdot(\sin C)^{\sin C} \ge \left(\frac{\sin A + \sin B + \sin C}{3}\right)^{\sin A + \sin B + \sin C} > \left(\frac{2}{3}\right)^{\sin A + \sin B + \sin C} \ge \left(\frac{2}{3}\right)^{\frac{3\sqrt{3}}{2}} \quad \text{(đpcm)}.$$

*Nhận xét (Nguyễn Văn Mậu).* Rất đông bạn học sinh từ Hà Nội, Vĩnh Phú, Quảng Trị, Huế, Quảng Bình, Nghệ An, Thanh Hóa, Quảng Nam – Đà Nẵng, Quảng Ngãi, Bà Rịa – Vũng Tàu, Đăk Lăk, Nam Hà, Vĩnh Long, Thái Bình, Minh Hải, Lạng Sơn, Hải Phòng, Trà Vinh, Hà Tây, Ninh Bình, Hà Bắc có lời giải tốt.

---

### Bài T9/213

**Đề bài.** Cho tứ giác lồi $ABCD$ có hai đường chéo vuông góc $AC$ và $BD$. Gọi $O_1, O_2, O_3, O_4$ lần lượt là tâm các hình vuông dựng trên các cạnh $AB, BC, CD, DA$ ở phía ngoài tứ giác. Chứng minh rằng diện tích tứ giác $ABCD$ không vượt quá $\dfrac{1}{2}$ diện tích tứ giác $O_1O_2O_3O_4$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/217/figures/fig-03-t9-213.svg' | relative_url }}" alt="Hình vẽ Bài T9/213">
  <figcaption>Hình vẽ Bài T9/213</figcaption>
</figure>

**Lời giải** *(dựa theo Phạm Đình Trường, 11CT PTTHNK Trần Phú, Hải Phòng)*.

Ta xét bài toán tổng quát hơn đối với tứ giác lồi nói chung, không nhất thiết phải có hai đường chéo vuông góc với nhau.

Trước hết, nhận thấy rằng giữa diện tích tứ giác $ABCD$ và diện tích bát giác $AO_1BO_2CO_3DO_4A$ có mối liên hệ:

$$S(O_1O_2O_3O_4) = S(AO_1BO_2CO_3DO_4A) \pm S(O_4AO_1) \pm S(O_1BO_2) \pm S(O_2CO_3) \pm S(O_3DO_4),$$

dấu $+$ hay $-$ được lấy tùy theo $A, B, C, D$ nằm trong hay nằm ngoài tứ giác $O_1O_2O_3O_4$.

Nếu sử dụng khái niệm diện tích đại số của đa giác có hướng (chẳng hạn $S(\overline{MNP}) = \pm S(MNP)$ tùy theo $\triangle MNP$ có hướng dương hay âm) thì hệ thức sau luôn đúng khi tứ giác lồi $ABCD$ có hướng dương:

$$S(O_1O_2O_3O_4) = S(AO_1BO_2CO_3DO_4A) - S(\overline{O_1BO_2}) - S(\overline{O_2CO_3}) - S(\overline{O_3DO_4}) - S(\overline{O_4AO_1}).$$

Đặt $AB = a, BC = b, CD = c, AD = d$, thế thì $O_1A = O_1B = \dfrac{a}{\sqrt{2}}$, $O_2B = O_2C = \dfrac{b}{\sqrt{2}}$, $O_3C = O_3D = \dfrac{c}{\sqrt{2}}$, $O_4D = O_4A = \dfrac{d}{\sqrt{2}}$, và ta có:

$$\begin{aligned}
S(\overline{O_1BO_2}) &= \frac{1}{2} BO_2 \cdot BO_1 \sin(\overrightarrow{BO_2}, \overrightarrow{BO_1}) \\
&= \frac{1}{4}ab \sin\!\left[(\overrightarrow{BO_2}, \overrightarrow{BC}) + (\overrightarrow{BC}, \overrightarrow{BA}) + (\overrightarrow{BA}, \overrightarrow{BO_1})\right] \\
&= \frac{1}{4}ab \sin\!\left[90^\circ + (\overrightarrow{BC}, \overrightarrow{BA})\right] = \frac{1}{4}ab \cos(\overrightarrow{BC}, \overrightarrow{BA}) = \frac{1}{4}ab \cos B.
\end{aligned}$$

Chứng minh tương tự, ta được:

$$S(\overline{O_2CO_3}) = \frac{1}{4}bc\cos C, \qquad S(\overline{O_3DO_4}) = \frac{1}{4}cd\cos D, \qquad S(\overline{O_4AO_1}) = \frac{1}{4}da\cos A.$$

Từ đó suy ra:

$$\begin{aligned}
S(O_1O_2O_3O_4) &= S(ABCD) + S(AO_1B) + S(BO_2C) + S(CO_3D) + S(DO_4A) \\
&\quad - S(\overline{O_1BO_2}) - S(\overline{O_2CO_3}) - S(\overline{O_3DO_4}) - S(\overline{O_4AO_1}) \\
&= S(ABCD) + \frac{1}{4}(a^2 + b^2 + c^2 + d^2) - \frac{1}{4}(ab\cos B + bc\cos C + cd\cos D + da\cos A) \\
&= S(ABCD) + \frac{1}{8}\Big[(a^2 + b^2 - 2ab\cos B) + (b^2 + c^2 - 2bc\cos C) \\
&\quad + (c^2 + d^2 - 2cd\cos D) + (d^2 + a^2 - 2da\cos A)\Big] \\
&= S(ABCD) + \frac{1}{4}(AC^2 + BD^2)
\end{aligned}$$

(áp dụng định lí hàm số côsin cho các tam giác $ABC, BCD, CDA, DAB$).

Do đó ta được:

$$S(O_1O_2O_3O_4) = S(ABCD) + \frac{1}{4}(AC^2 + BD^2) \ge S(ABCD) + \frac{1}{2}AC\cdot BD \ge 2S(ABCD),$$

hay $S(ABCD) \le \dfrac{1}{2}S(O_1O_2O_3O_4)$ (đpcm).

Dấu đẳng thức xảy ra khi và chỉ khi $AC = BD$ và $S(ABCD) = \dfrac{1}{2}AC\cdot BD$, nghĩa là khi và chỉ khi tứ giác lồi $ABCD$ có hai đường chéo bằng nhau và vuông góc với nhau.

*Nhận xét (Nguyễn Đăng Phát).* Có 140 bạn tham gia giải bài này (2 bạn giải sai, 65 bạn chưa chỉ ra đúng điều kiện đẳng thức). Bốn bạn giải tốt hơn cả khi chứng minh kết quả tổng quát (không cần giả thiết $AC \perp BD$): Phạm Đình Trường (Hải Phòng), Như Quý Thơ (Thanh Hóa), Trần Nguyên Ngọc (ĐHTH Hà Nội) và Nguyễn Vũ Hưng (ĐHSPNN Hà Nội).

---

### Bài T10/213

**Đề bài.** Cho tứ diện $ABCD$ có $AB \perp (BCD)$, tam giác $BCD$ vuông ở $C$ và nhị diện cạnh $AB$ bằng nhị diện cạnh $AD$. Chứng minh rằng:

$$\frac{CD^2}{BC^2} - \frac{BC^2}{AB^2} = 1.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/217/figures/fig-04-t10-213.svg' | relative_url }}" alt="Hình vẽ Bài T10/213">
  <figcaption>Hình vẽ Bài T10/213</figcaption>
</figure>

**Lời giải** *(của nhiều bạn)*.

Vì $AB \perp (BCD)$ và $CD \perp CB$ (giả thiết) nên $CD \perp AC$ (định lí ba đường vuông góc) và do đó $CD \perp (ABC)$.

Từ $B$ hạ $BH \perp AC$ ($H \in AC$) và $BK \perp AD$ ($K \in AD$), thế thì $BH \perp (ACD)$ tại $H$ và do đó $BH \perp AD$. Suy ra $(BHK) \perp AD$ tại $K$, vì vậy $\widehat{BKH} = \alpha$ là góc phẳng nhị diện cạnh $AD$. Mặt khác, $\widehat{CBD}$ là góc phẳng nhị diện cạnh $AB$, nên theo giả thiết:

$$\widehat{BKH} = \widehat{DBC} = \alpha,$$

do đó $\triangle BKH \sim \triangle DBC$. Từ đó ta được:

$$\sin\alpha = \frac{BH}{BK} = \frac{CD}{BD} \implies \frac{BD}{BK} = \frac{CD}{BH} \implies \frac{BD^2}{BK^2} = \frac{CD^2}{BH^2}$$

$$\implies BD^2\left(\frac{1}{BA^2} + \frac{1}{BD^2}\right) = CD^2\left(\frac{1}{BA^2} + \frac{1}{BC^2}\right)$$

$$\implies \frac{BD^2}{BA^2} + 1 = \frac{CD^2}{AB^2} + \frac{CD^2}{BC^2} \implies 1 = \frac{CD^2 - BD^2}{AB^2} + \frac{CD^2}{BC^2}.$$

Vì $BD^2 - CD^2 = BC^2$ (tam giác $BCD$ vuông tại $C$), cuối cùng ta được:

$$\frac{CD^2}{BC^2} - \frac{BC^2}{AB^2} = 1 \quad \text{(đpcm)}.$$

*Nhận xét (Nguyễn Đăng Phát).* Có 113 bạn tham gia giải bài này và gần như tất cả đều giải đúng (trừ 1 bạn giải chưa đến nơi đến chốn).

---

### Bài L1/213

**Đề bài.** Một cái hộp (hoặc một toa xe) trượt xuống dốc. Trong hộp có một con lắc. Người ta thấy con lắc tạo với phương thẳng đứng góc không đổi $\beta = 30^\circ$. Dốc tạo với mặt phẳng nằm ngang góc $\alpha = 60^\circ$. Ảnh hưởng của không khí không đáng kể, tính hệ số ma sát giữa hộp và mặt dốc.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/217/figures/fig-05-l1-213.svg' | relative_url }}" alt="Hình vẽ Bài L1/213">
  <figcaption>Hình vẽ Bài L1/213</figcaption>
</figure>

**Hướng dẫn giải.** Con lắc có gia tốc $\vec{a}$ (bằng gia tốc của hộp) và chịu tác dụng của hai lực: lực căng dây tạo ra gia tốc $\vec{t}$ và trọng lực tạo ra gia tốc $\vec{g}$. Ta có $\vec{a} = \vec{t} + \vec{g}$. Gia tốc $a$ của vật trượt xuống dốc là:

$$a = \frac{Mg\sin\alpha - kMg\cos\alpha}{M} = g(\sin\alpha - k\cos\alpha)$$

($M$ là khối lượng của hộp kể cả con lắc, $k$ là hệ số ma sát). Suy ra:

$$k = \frac{\sin\alpha - a/g}{\cos\alpha}.$$

Theo hình vẽ, áp dụng định lí sin:

$$\frac{a}{g} = \frac{\sin\beta}{\sin(\alpha' + \beta)} \quad \text{với } \alpha' = \frac{\pi}{2} - \alpha.$$

Vậy:

$$k = \tan\alpha - \frac{\sin\beta}{\cos\alpha\sin(\alpha' + \beta)}.$$

Với $\alpha = 60^\circ, \beta = 30^\circ$ (nên $\alpha' = 30^\circ, \alpha' + \beta = 60^\circ$), ta có:

$$k = \sqrt{3} - \frac{1/2}{(1/2)(\sqrt{3}/2)} = \frac{1}{\sqrt{3}}.$$

*Nhận xét (OK).* Nhiều bạn có lời giải tốt, trong đó có Phạm Quang Tùng (Hà Nội), Lê Bình Dương (Đồng Nai), Huỳnh Văn Ngọc (Huế), Đậu Thúy Mai (Nghệ An), Vũ Việt Hùng (Hà Nội), Nguyễn Hữu Hải (Bình Định).

---

### Bài L2/213

**Đề bài.** Cho mạch điện như hình vẽ, $R_1 = R_2 = R$; $R_3 = R_4 = R_5 = R_6 = 2R$; $U_{AB}$ không đổi. Bỏ qua giá trị điện trở của dây nối, khóa $K$ và các ampe kế. Khi $K$ đóng, $A_2$ chỉ $2\text{ A}$.

1. Hãy tính số chỉ của $A_1$ và $A_3$ khi $K$ đóng và mở.
2. Với $R = 30\,\Omega$, tính $U_{AB}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/217/figures/fig-06-l2-213.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/213">
  <figcaption>Sơ đồ mạch điện Bài L2/213</figcaption>
</figure>

**Hướng dẫn giải.** Phương pháp chung là: với mỗi trường hợp, vẽ lại mạch điện (chú ý $R_A \approx 0$, chập làm một các điểm có cùng điện thế), suy ra cách mắc điện trở, từ đó tính $R_{AB} \to I_C \to$ các dòng điện rẽ.

- **Khi $K$ đóng:** tìm được $R_{AB} = R$, $U_{AB} = \dfrac{8}{3}R$; biết $I_{A_2} = 2\text{ A}$ rút ra:

$$I_{A_1} = \frac{4}{3}\text{ A} \quad \text{và} \quad I_{A_3} = \frac{7}{3}\text{ A}.$$

- **Khi $K$ mở:** tìm được $R_{AB} = \dfrac{14}{5}R \implies I_C = \dfrac{20}{21}\text{ A}$, suy ra:

$$I_{A_1} = \frac{4}{21}\text{ A} \quad \text{và} \quad I_{A_3} = \frac{10}{21}\text{ A}.$$

- Với $R = 30\,\Omega$, rút ra $U_{AB} = \dfrac{8}{3}R = 80\text{ V}$.

*Nhận xét (MT).* Nhiều bạn học sinh đến từ Thái Bình, Hà Nội, Bình Định, Vĩnh Phú, Tiền Giang, Đồng Nai, Hải Hưng, Quảng Bình, Nghệ An, Quảng Nam – Đà Nẵng, Quảng Trị, Đăk Lăk, Phú Yên có lời giải tốt.
