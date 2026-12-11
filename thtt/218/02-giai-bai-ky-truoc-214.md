---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/214 – Bài T10/214 và L1/214 – L2/214)"
slug: "02-giai-bai-ky-truoc-214"
section: "Giải bài kì trước"
author: "Vũ Kim Thủy, Tố Nguyên, Nguyễn Khắc Minh, Đặng Viễn, Đặng Hùng Thắng, Nguyễn Văn Mậu, Nguyễn Đăng Phát, MT, OK"
issue: 218
month: "8"
year: 1995
magazine_pages: "3–8"
pages: "3–8"
lang: vi
permalink: /thtt/218/02-giai-bai-ky-truoc-214/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/218/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/214

**Đề bài:** Với mỗi số tự nhiên $n$ lớn hơn $1$ sao cho $2^n - 2$ chia hết cho $n$, hãy tìm $\text{ƯCLN}(2^{2^n - 1} - 2, \; 2^n - 1)$.

**Lời giải:**

Ta có: $2^{2^n - 1} - 2 = 2\bigl(2^{2^n - 2} - 1\bigr)$.

Theo giả thiết $2^n - 2 \vdots n$ nên $2^n - 2 = nk$ ($k \in \mathbb{N}^*$).

Do đó $2^{2^n - 2} - 1 = 2^{nk} - 1$.

Mà $2^{nk} - 1 \vdots 2^n - 1$.

Suy ra $\bigl(2^{2^n - 1} - 2, \; 2^n - 1\bigr) = 2^n - 1$.

**Nhận xét:**
1. Bạn Nguyễn Đức Trung (8A, trường NK Hoằng Hóa, Thanh Hóa) cho rằng bài này không cần đến giả thiết $2^n - 2 \vdots n$ mà vẫn có kết quả là $2^n - 1$. Khẳng định này là sai. Chẳng hạn với $n = 4$ thì $\bigl(2^{2^4 - 1} - 2, \; 2^4 - 1\bigr) \neq 2^4 - 1$.
2. Nhiều bạn ở các địa phương trên cả nước (Bắc Thái, Hòa Bình, Hà Bắc, Hải Hưng, Hà Tây, Hà Nội, Hải Phòng, Nam Hà, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Trị, Thừa Thiên – Huế, Đà Nẵng, Quảng Ngãi, Đắc Lắc, Bà Rịa – Vũng Tàu, Đồng Nai, TP Hồ Chí Minh, Vĩnh Long, Minh Hải) đã giải tốt bài này.

*Vũ Kim Thủy*

---

## Bài T2/214

**Đề bài:** Cho $\sqrt{3}$ là nghiệm của phương trình $x^3 + ax^2 + bx + c = 0$ ($a, b, c \in \mathbb{Q}$). Tìm các nghiệm còn lại.

**Lời giải:**

Vì $\sqrt{3}$ là nghiệm của phương trình

$$x^3 + ax^2 + bx + c = 0 \tag{1}$$

nên ta có

$$3\sqrt{3} + 3a + \sqrt{3}b + c = 0 \quad \text{hay} \quad \sqrt{3}(3 + b) + 3a + c = 0. \tag{2}$$

Do $a, b, c \in \mathbb{Q}$ nên từ $(2)$ suy ra $3 + b = 0$ và $3a + c = 0$.

Nghĩa là ta có: $b = -3$ và $c = -3a$.

Thay các giá trị này của $b$ và $c$ vào $(1)$ ta có:

$$x^3 + ax^2 - 3x - 3a = 0 \iff (x^3 - 3x) + (ax^2 - 3a) = 0 \iff (x^2 - 3)(x + a) = 0.$$

Từ đó ta thấy ngoài nghiệm $x = \sqrt{3}$, phương trình $(1)$ còn có các nghiệm $x = -\sqrt{3}$, $x = -a$ với $a \in \mathbb{Q}$.

**Nhận xét:**
1. Đa số các bạn giải theo cách trên.
2. Các bạn Vũ Tuấn Anh (Bắc Thái), Đinh Hữu Toàn (Ninh Bình), Nguyễn Trung Thành, Trần Tiên Giang (Hà Tĩnh) đã phát biểu và giải tốt bài toán tổng quát hóa sau đây: *Cho $\sqrt{n}$ là nghiệm của phương trình $x^3 + ax^2 + bx + c = 0$, $a, b, c \in \mathbb{Q}$, $n$ là số tự nhiên không chính phương. Tìm các nghiệm còn lại.*
3. Đông đảo học sinh THCS từ nhiều tỉnh, thành phố trên cả nước có lời giải tốt cho bài này.

*Tố Nguyên*

---

## Bài T3/214

**Đề bài:** Trên mặt phẳng cho $5$ điểm $A, B, C, D, E$ sao cho không có ba điểm nào thẳng hàng. Người ta nối tất cả các đoạn thẳng có hai đầu là hai trong các điểm đó, rồi tô các đoạn thẳng này hoặc xanh, hoặc vàng, hoặc đỏ một cách hú họa. Chứng minh rằng luôn luôn thu được ít nhất một tứ giác (lồi, lõm hoặc không đơn) với số màu của các cạnh không vượt quá $2$.

**Lời giải:**

Do $4$ đoạn thẳng $AB, AC, AD, AE$ được tô bởi *nhiều nhất* ba màu nên, theo nguyên lí Dirichlet, phải tồn tại ít nhất $2$ đoạn được tô cùng màu. Không mất tổng quát, giả sử $AB$ và $AC$ cùng được tô đỏ. Khi đó:
- Nếu ít nhất một trong $4$ đoạn $DB, DC, EB, EC$ được tô đỏ thì hoặc tứ giác $ABDC$ hoặc tứ giác $ABEC$ sẽ thỏa mãn yêu cầu của đề bài.
- Nếu cả $4$ đoạn $DB, DC, EB, EC$ cùng không được tô đỏ thì tứ giác $DBEC$ sẽ thỏa mãn yêu cầu của đề bài.

**Nhận xét:**
1. Tất cả các bài gửi lời giải tới Tòa soạn đều không hiểu rằng, với cách phát biểu của bài ra thì không nhất thiết tất cả các đoạn thẳng phải được tô bởi ba màu. Tuy nhiên, do kết luận của bài toán là hiển nhiên trong trường hợp tất cả các đoạn thẳng được tô bởi tối đa $2$ trong $3$ màu đã cho, nên sơ suất của các bạn được bỏ qua.
2. Nhiều bạn lập luận quá dài dòng, một số ít bạn lập luận thiếu chính xác và có $2$ bạn cho lời giải sai.
3. Gần $20$ bạn từ Đắc Lắc, Quảng Nam – Đà Nẵng, Quảng Bình, Nghệ An, Thanh Hóa, Nam Định, Hà Nội và Hải Phòng đã gửi lời giải ngắn gọn, chính xác.

*Nguyễn Khắc Minh*

---

## Bài T4/214

**Đề bài:** Cho tam giác $ABC$ nội tiếp $(O)$, trong đó $B, C$ cố định, $Ax$ là tia phân giác của góc $A$. $M, N$ theo thứ tự là hình chiếu của $B, C$ lên $Ax$. Tìm quỹ tích trung điểm $I$ của $MN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/218/figures/fig-03-t4-214.svg' | relative_url }}" alt="Bài T4/214 — Quỹ tích trung điểm I của MN">
  <figcaption>Hình vẽ Bài T4/214</figcaption>
</figure>

**Lời giải:**

Gọi $H$ là giao điểm thứ hai của tia $Ax$ với $(O)$, ta có $\widehat{HB} = \widehat{HC}$; gọi $D$ là giao điểm của $OH$ với $BC$, ta có $D$ là trung điểm của $BC$ $(1)$. Hạ $DE \perp Ax$, ta có $DE \parallel BM \parallel CN$ (vì cùng $\perp Ax$). Áp dụng định lí Ta-lét, kết hợp với $(1)$, ta có $E$ là trung điểm của $MN$, do đó $E$ trùng với $I$, hay $\widehat{DIH} = 90^\circ$. Vậy $I$ nằm trên đường tròn đường kính $DH$ (tâm $O_1$).

Gọi $K$ là điểm chính giữa cung $BC$ không chứa $H$, ta có $I$ thuộc đường tròn đường kính $DK$ (tâm $O_2$) khi $A$ di động trên cung $BHC$. Vậy $I$ thuộc đường tròn $(O_1)$ hay đường tròn $(O_2)$.

*Đảo lại,* lấy điểm $I' \in (O_1) \cup (O_2)$, hạ $BM', CN' \perp Ax$. Nếu $I'$ không trùng $D$, ta có $\widehat{DI'H} = 90^\circ$ hoặc $\widehat{DI'K} = 90^\circ$ hay $DI' \parallel BM' \parallel CN'$ (vì cùng $\perp Ax$). Mà $D$ là trung điểm của $BC$ nên $I'$ là trung điểm của $M'N'$, và $I'$ là một điểm thuộc quỹ tích.

Vậy quỹ tích cần tìm là $(O_1) \cup (O_2)$.

**Nhận xét:** Có $145$ lời giải. Không ít bài quên đường tròn $(O_2)$. Nhiều bạn ở Hà Tĩnh, Bắc Thái, Quảng Bình, Minh Hải, Thái Bình, Đồng Nai và Thanh Hóa đã có lời giải tốt.

*Đặng Viễn*

---

## Bài T5/214

**Đề bài:** Cho tam giác $ABC$ với các góc đều nhỏ hơn $120^\circ$. Hãy dựng điểm $M$ trong tam giác thỏa mãn $MA \cdot BC = MB \cdot CA = MC \cdot AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/218/figures/fig-04-t5-214.svg' | relative_url }}" alt="Bài T5/214 — Dựng điểm M sao cho MA.BC = MB.CA = MC.AB">
  <figcaption>Hình vẽ Bài T5/214</figcaption>
</figure>

**Lời giải:**

Giả sử đã dựng được điểm $M$ trong tam giác $ABC$ thỏa mãn điều kiện của bài toán, ta có

$$\frac{MA}{MC} = \frac{BA}{BC}. \tag{1}$$

Gọi $A', B', C'$ theo thứ tự là giao điểm của các tia $AM, BM, CM$ với đường tròn $(O)$ ngoại tiếp $\triangle ABC$. Từ các góc nội tiếp bằng nhau do cùng chắn một cung, ta có $\triangle AMB \sim \triangle B'MA'$ và $\triangle CMB \sim \triangle C'MB'$, do đó

$$\frac{MA}{MB'} = \frac{AB}{A'B'} \quad \text{và} \quad \frac{MC}{MB'} = \frac{BC}{B'C'},$$

suy ra

$$\frac{MA}{MC} = \frac{AB \cdot B'C'}{BC \cdot A'B'}. \tag{2}$$

Từ $(2)$ và $(1)$, ta có $A'B' = B'C'$. Một cách tương tự, ta cũng có $B'C' = C'A'$, suy ra $\triangle A'B'C'$ đều. Vậy

$$\widehat{AMB} = \frac{1}{2}\bigl(\text{sđ}\;\widehat{AB} + \text{sđ}\;\widehat{A'B'}\bigr) = \widehat{C} + 60^\circ.$$

Tương tự, ta cũng có $\widehat{BMC} = \widehat{A} + 60^\circ$. Và ta dựng như sau: dựng giao điểm thứ hai $M$ của các cung chứa góc $\widehat{C} + 60^\circ$ và $\widehat{A} + 60^\circ$ vẽ trên các đoạn tương ứng $AB, BC$ về phía có chứa miền trong của $\triangle ABC$ $(3)$.

Do $\widehat{B} < 120^\circ$ nên $\widehat{A} + \widehat{C} = 180^\circ - \widehat{B} > 60^\circ$ hay $(\widehat{A} + 60^\circ) + (\widehat{C} + 60^\circ) > 180^\circ$; hơn nữa, từ $(3)$ ta có $M$ nằm trong góc $ABC$, suy ra $M$ nằm ở bên trong $\triangle ABC$. Gọi $A', B', C'$ lần lượt là giao điểm thứ hai của các tia $AM, BM, CM$ với đường tròn $(O)$. Tương tự trên, ta cũng có $(2)$. Hơn nữa, từ $(3)$ ta lại có $\text{sđ}\;\widehat{B'C'} = \text{sđ}\;\widehat{A'B'} = 120^\circ$ hay $\triangle A'B'C'$ đều, suy ra $B'C' = A'B'$ $(4)$. Kết hợp $(4)$ với $(2)$, ta có $\dfrac{MA}{MC} = \dfrac{AB}{BC}$ hay $MC \cdot AB = MA \cdot BC$.

Mặt khác, do $M$ nằm ở bên trong $\triangle ABC$ nên $\widehat{AMC} = 360^\circ - (\widehat{AMB} + \widehat{BMC}) = \widehat{B} + 60^\circ$ nên $M$ còn nằm trên cung chứa góc $\widehat{B} + 60^\circ$ vẽ trên đoạn $AC$ (phía có chứa miền trong $\triangle ABC$). Do đó, tương tự như trên, ta cũng có $MB \cdot CA = MA \cdot BC$, và $M$ là điểm cần dựng. Do các cung dựng trên $AB, BC$ ở $(3)$ đã có $B$ chung nên $M$ là điểm chung duy nhất cần tìm.

**Nhận xét:** Có $53$ bạn giải bài này, trong số đó không ít bạn có lời giải hay dựa vào định lí Apôlôniut, chỉ tiếc rằng định lí này đã bị loại ra khỏi các sách giáo khoa cải cách giáo dục. Một số bạn ở Vĩnh Phú, Thanh Hóa, Hà Nội, Thái Bình và Nghệ An có lời giải tốt.

*Đặng Viễn*

---

## Bài T6/214

**Đề bài:** Chứng minh rằng

$$(x - y)\bigl(2 - (x + y)\bigr) < 2\ln\left(\frac{1 + x}{1 + y}\right)$$

với $x > y > 0$.

**Lời giải:**

**Cách 1** *(của đa số các bạn)*: Bất đẳng thức tương đương với

$$2\ln(1 + y) + y^2 - 2y < 2\ln(1 + x) + x^2 - 2x.$$

Xét hàm số $f(t) = 2\ln(1 + t) + t^2 - 2t$. Ta có

$$f'(t) = \frac{2t^2}{1 + t} > 0 \quad \forall t > -1 \text{ (với } t \neq 0\text{)}.$$

Do đó $f$ đồng biến trên $(-1, +\infty)$. Suy ra nếu $x > y > 0$ thì $f(x) > f(y)$ (đpcm). *(Rõ ràng BĐT còn đúng với $x > y > -1$.)*

**Cách 2:** Xét hàm số $f(t) = \ln t - 2\dfrac{t - 1}{t + 1}$. Ta có

$$f'(t) = \frac{(t - 1)^2}{t(t + 1)^2} \ge 0 \quad \text{với } t > 0.$$

Vậy $f$ đồng biến trên $(0, \infty)$, suy ra $f(t) > f(1) = 0$ nếu $t > 1$, hay $\ln t > 2\dfrac{t - 1}{t + 1}$ với $t > 1$. Thay $t = \dfrac{1 + x}{1 + y}$ ta được:

$$2\ln\left(\frac{1 + x}{1 + y}\right) > 4\frac{x - y}{2 + x + y} > (x - y)\bigl(2 - (x + y)\bigr).$$

Như vậy theo cách 2 ta thu được bất đẳng thức mạnh hơn: $2\ln\left(\dfrac{1 + x}{1 + y}\right) > \dfrac{4(x - y)}{2 + x + y}$.

**Nhận xét:** Các bạn tham gia đều giải đúng. Nhiều bạn ở Thái Bình, Đà Nẵng, Vinh, Quảng Bình, Vĩnh Phú, Minh Hải, Hà Nội có lời giải tốt; đặc biệt bạn Nguyễn Lê Lực (lớp 9A, Minh Hải) đã dùng định lí Côsi (mở rộng định lí Lagrăng) để giải ngắn gọn bài toán này.

*Đặng Hùng Thắng*

---

## Bài T7/214

**Đề bài:** Tồn tại hay không tồn tại hàm số $f(x)$ xác định và liên tục trong $(-\infty, \infty)$ và thỏa mãn các điều kiện sau:
a) $f(1995) < f(1996)$;
b) $f(f(x)) = 1995^{-x} \quad \forall x \in \mathbb{R}$.

**Lời giải:**

Giả sử tồn tại hàm $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn các điều kiện trên. Ta thấy rằng $f$ là đơn ánh. Thật vậy, giả sử $f(x) = f(y) \Rightarrow f(f(x)) = f(f(y)) \Rightarrow 1995^{-x} = 1995^{-y} \Rightarrow x = y$.

Hàm số $f$ đơn ánh và liên tục nên nó đơn điệu. Do điều kiện a) nên $f$ là đơn điệu tăng; khi đó $f(f(x))$ cũng đơn điệu tăng, trong khi đó $1995^{-x}$ lại đơn điệu giảm. Vậy không tồn tại hàm $f$ với các tính chất đã nêu.

**Nhận xét:** Một số bạn ở Huế, Thanh Hóa, Hà Nội, Ninh Bình, Đà Nẵng, Hải Phòng, Quảng Trị và Quảng Bình có lời giải tốt. Một số bạn có lời giải sai hoặc không chặt chẽ do không biết sử dụng kết quả: "Hàm liên tục và đơn ánh sẽ là hàm đơn điệu".

*Đặng Hùng Thắng*

---

## Bài T8/214

**Đề bài:** Cho dãy số $\{x_n\}$ được xác định bởi

$$x_2 = 1, \qquad x_{n+1} = \frac{1}{\sqrt{2}}\sqrt{1 - \sqrt{1 - x_n^2}}.$$

a) Chứng minh rằng tồn tại $\lim\limits_{n\to\infty} x_n$, và tìm giới hạn đó.
b) Chứng minh rằng có duy nhất số $A$ sao cho $L = \lim\limits_{n\to\infty} \dfrac{x_n}{A^n}$ là một số hữu hạn khác không. Hãy biểu thị $L$ theo giá trị của $A$.

**Lời giải** *(của đa số các bạn)*:

a) Nhận xét rằng $0 < x_n \le 1$. Nếu đặt $\sin \alpha_n = x_n$ với $0 < \alpha_n \le \dfrac{\pi}{2}$ thì

$$x_{n+1} = \frac{1}{\sqrt{2}}\sqrt{1 - \sqrt{1 - \sin^2 \alpha_n}} = \sin\frac{\alpha_n}{2}.$$

Điều đó chứng tỏ rằng $0 < x_{n+1} < x_n$. Vì $\alpha_2 = \dfrac{\pi}{2}$ nên $\alpha_n = \dfrac{\pi}{2^{n-1}}$. Vậy

$$\lim_{n\to\infty} x_n = \lim_{n\to\infty} \sin\frac{\pi}{2^{n-1}} = 0.$$

b) Giả sử tồn tại $A$ sao cho $\lim\limits_{n\to\infty} \dfrac{x_n}{A^n}$ hữu hạn và khác $0$. Sử dụng hệ thức $\lim\limits_{x\to 0} \dfrac{\sin x}{x} = 1$, ta thu được:

$$0 \neq \lim_{n\to\infty} \frac{\sin\dfrac{\pi}{2^{n-1}}}{A^n} = \lim_{n\to\infty} \left(\frac{\sin\dfrac{\pi}{2^{n-1}}}{\dfrac{\pi}{2^{n-1}}} \cdot \frac{\dfrac{\pi}{2^{n-1}}}{A^n}\right) = 2\pi \lim_{n\to\infty} \frac{1}{(2A)^n}.$$

Từ đó suy ra $A = \dfrac{1}{2}$ và $L = 2\pi$.

Có vô số cách biểu thị $L$ theo $A$, nhưng đa số các bạn đều viết $L = 4\pi A$.

*Nguyễn Văn Mậu*

---

## Bài T9/214

**Đề bài:** Trong mặt phẳng, trên hai đường tròn đã cho $v_1(O_1, r_1)$ và $v_2(O_2, r_2)$ có hai động tử chuyển động đều theo cùng một chiều (chẳng hạn, ngược chiều kim đồng hồ): $M_1$ trên $(v_1)$ và $M_2$ trên $(v_2)$. Chúng xuất phát lần lượt từ hai điểm $A_1$ và $A_2$ cho trước trên $(v_1)$ và $(v_2)$ sao cho $O_1A_1 \not\parallel O_2A_2$ và sau một vòng, lại trở về $A_1$ và $A_2$ cùng một lúc.

Chứng minh rằng trong mặt phẳng, nói chung không tồn tại một điểm $P$ cố định luôn luôn cách đều hai động tử $M_1$ và $M_2$ ở mọi thời điểm, trừ hai trường hợp đặc biệt mà ta sẽ xác định.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/218/figures/fig-05-t9-214-h1.svg' | relative_url }}" alt="Bài T9/214 — Hình 1: Hai động tử M1, M2 chuyển động tròn đều">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải:**

Thực chất bài toán này là một bài toán dựng hình: Tìm trong mặt phẳng một điểm $P$ sao cho $PM_1 = PM_2$ ($\forall t$).

Đặt:

$$\begin{cases} O_i P = d_i, \\ (\overrightarrow{O_i A_i}, \overrightarrow{O_i P}) = \alpha_i \end{cases} \qquad (i = 1, 2).$$

Theo giả thiết, các chuyển động của hai động tử $M_i$ trên hai đường tròn $(v_i)$ là chuyển động tròn đều với cùng một vận tốc góc $\omega$ nào đó, do đó ta được:

$$(\overrightarrow{O_1 A_1}, \overrightarrow{O_1 M_1}) = (\overrightarrow{O_2 A_2}, \overrightarrow{O_2 M_2}) = \omega t.$$

Thế thì ta có *(hình 1)*:

$$(\overrightarrow{O_i P}, \overrightarrow{O_i M_i}) = (\overrightarrow{O_i A_i}, \overrightarrow{O_i M_i}) - (\overrightarrow{O_i A_i}, \overrightarrow{O_i P}) = \omega t - \alpha_i \quad (i = 1, 2).$$

Giả sử có điểm $P$ mà:

$$PM_1 = PM_2 \; (\forall t) \iff PM_1^2 = PM_2^2 \; (\forall t). \tag{*}$$

Áp dụng định lí hàm số cosin vào hai tam giác $O_i P M_i$ ($i = 1, 2$), ta được:

$$d_1^2 + r_1^2 - 2d_1 r_1 \cos\widehat{PO_1 M_1} = d_2^2 + r_2^2 - 2d_2 r_2 \cos\widehat{PO_2 M_2},$$

hay là:

$$d_1^2 + r_1^2 - 2d_1 r_1 \cos(\omega t - \alpha_1) = d_2^2 + r_2^2 - 2d_2 r_2 \cos(\omega t - \alpha_2).$$

Như vậy:

$$(*) \iff f(t) = d_1^2 + r_1^2 - (d_2^2 + r_2^2) - 2d_1 r_1 \cos(\omega t - \alpha_1) + 2d_2 r_2 \cos(\omega t - \alpha_2) = 0 \quad (\forall t) \tag{**}$$

$$= d_1^2 + r_1^2 - (d_2^2 + r_2^2) - 2d_1 r_1(\cos\omega t \cos\alpha_1 + \sin\omega t \sin\alpha_1) + 2d_2 r_2(\cos\omega t \cos\alpha_2 + \sin\omega t \sin\alpha_2) = 0$$

$$= a\cos\omega t + b\sin\omega t + c,$$

trong đó ta đã đặt:

$$\begin{cases} a = 2d_2 r_2 \cos\alpha_2 - 2d_1 r_1 \cos\alpha_1, \\ b = 2d_2 r_2 \sin\alpha_2 - 2d_1 r_1 \sin\alpha_1, \\ c = d_1^2 + r_1^2 - (d_2^2 + r_2^2). \end{cases}$$

Biến đổi ta được (nếu đặt $\tan\varphi = \dfrac{a}{b}$):

$$f(t) = a\cos\omega t + b\sin\omega t + c = \sqrt{a^2 + b^2}\sin(\omega t + \varphi) + c.$$

Như vậy thì: $PM_1 = PM_2 \; (\forall t) \iff f(t) = 0 \; (\forall t) \iff a = b = c = 0$, hay là:

$$\begin{cases} d_2^2 + r_2^2 = d_1^2 + r_1^2, \\ d_2 r_2 \cos\alpha_2 = d_1 r_1 \cos\alpha_1, \\ d_2 r_2 \sin\alpha_2 = d_1 r_1 \sin\alpha_1 \end{cases} \iff \begin{cases} \alpha_1 = \alpha_2, \\ d_1 + r_1 = d_2 + r_2, \\ |d_1 - r_1| = |d_2 - r_2|. \end{cases} \tag{***}$$

Tóm lại, $PM_1 = PM_2 \; (\forall t)$ tương đương với:
- $1^\circ)$ Hoặc $\alpha_1 = \alpha_2$, $d_1 = r_2$, $d_2 = r_1$;
- $2^\circ)$ Hoặc $\alpha_1 = \alpha_2$, $r_1 = r_2$, $d_1 = d_2$.

Vậy điểm $P$ tồn tại chỉ một trong hai trường hợp sau đây:

**Trường hợp 1:** Hai đường tròn $v_1(O_1, r_1)$ và $v_2(O_2, r_2)$ cắt nhau ở hai điểm, chẳng hạn $C_1$ và $C_2$, đồng thời $(\overrightarrow{O_1 C_1}, \overrightarrow{O_1 A_1}) = (\overrightarrow{O_2 C_1}, \overrightarrow{O_2 A_2}) \neq 0$ hay đặc biệt $= 0$ (khi đó $A_1 \equiv A_2 \equiv C_1$); $P$ là điểm đối xứng với $C_1$ qua trung trực của $O_1O_2$ *(Hình 2)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/218/figures/fig-06-t9-214-h2.svg' | relative_url }}" alt="Bài T9/214 — Hình 2: Trường hợp 1 hai đường tròn cắt nhau">
  <figcaption>Hình 2</figcaption>
</figure>

**Trường hợp 2:** Hai đường tròn $v_1(O_1, r_1)$ và $v_2(O_2, r_2)$ có bán kính bằng nhau: $r_1 = r_2 = r$ (nhưng không đồng tâm). Khi đó điểm $P$ phải tìm là giao điểm các đường trung trực của hai đoạn thẳng $O_1O_2$ và $A_1A_2$, và do đó, $P$ là tâm quay biến $v_1(O_1, r)$ thành $v_2(O_2, r)$ trong đó $A_1$ biến thành $A_2$. Đó là trường hợp $A_1A_2$ không song song với $O_1O_2$ *(Hình 3)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/218/figures/fig-07-t9-214-h3.svg' | relative_url }}" alt="Bài T9/214 — Hình 3: Trường hợp 2 hai đường tròn cùng bán kính">
  <figcaption>Hình 3</figcaption>
</figure>

Nếu $A_1A_2 \parallel O_1O_2$ thì vì $O_1A_1 \not\parallel O_2A_2$ (giả thiết) nên $O_1O_2A_2A_1$ là một hình thang cân. Khi đó các trung trực của $O_1O_2$ và $A_1A_2$ trùng nhau, nhưng điểm $P$ duy nhất tìm được là giao điểm của $O_1A_1$ và $O_2A_2$ nằm trên trung trực chung của $O_1O_2$ và $A_1A_2$ *(Hình 4)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/218/figures/fig-08-t9-214-h4.svg' | relative_url }}" alt="Bài T9/214 — Hình 4: Trường hợp hình thang cân O1O2A2A1">
  <figcaption>Hình 4</figcaption>
</figure>

*Chú thích:* Trường hợp $A_1A_2 \parallel O_1O_2$ và $O_1A_1 \parallel O_2A_2$ thì $O_1O_2A_2A_1$ là một hình bình hành, nên các trung trực của $O_1O_2$ và $A_1A_2$ song song với nhau, bài toán không có lời giải.

**Nhận xét:**
1. Bài toán trên đây là sự khái quát hóa một bài toán trong kì thi Toán quốc tế ở Anh (IMO, 1979), tương ứng với trường hợp 1.
2. Chỉ có hai bạn giải tương đối tốt bài toán này là Đoàn Xuân Vinh (10CT Quốc học Huế) và Phạm Đình Trường (11CT Trần Phú, Hải Phòng).
3. Hầu hết các bạn tham gia giải bài toán này đều không đạt điểm tối đa vì chưa hiểu được thực chất đây là một bài toán dựng hình mà kết luận nêu trong bài chính là kết quả phần biện luận của bài toán đó, và bỏ sót không xét trường hợp $A_1A_2 \parallel O_1O_2$.

*Nguyễn Đăng Phát*

---

## Bài T10/214

**Đề bài:** Gọi $G, I$ và $r$ lần lượt là trọng tâm, tâm và bán kính hình cầu nội tiếp của tứ diện $A_1A_2A_3A_4$; $h_i$ và $m_i$ lần lượt là độ dài đường cao và trung tuyến (nối mỗi đỉnh với trọng tâm mặt đối diện) xuất phát từ đỉnh $A_i$. Chứng minh rằng:

$$\max \frac{m_i}{h_i} > \frac{GI}{3r}.$$

**Lời giải:**

Gọi $V$ là thể tích tứ diện, $s_i = S(A_j A_k A_l)$ là diện tích mặt đối diện với đỉnh $A_i$ ($i = 1, 2, 3, 4$); thế thì ta có $3V = s_i h_i = \left(\sum s_i\right)r$; từ đó suy ra:

$$\sum_{i=1}^4 \frac{1}{h_i} = \frac{1}{r}. \tag{1}$$

Sau nữa, cần chứng minh hệ thức sau đây:

$$\sum_{i=1}^4 s_i \overrightarrow{IA_i} = \vec{0}. \tag{2}$$

Từ đó sử dụng $(1)$, $(2)$ và thay $m_i = \dfrac{4}{3} GA_i$, ta được:

$$\max\left\{\frac{m_1}{h_1}, \frac{m_2}{h_2}, \frac{m_3}{h_3}, \frac{m_4}{h_4}\right\} \ge \frac{1}{4}\left(\sum_{i=1}^4 \frac{m_i}{h_i}\right) = \frac{1}{3}\sum_{i=1}^4 \frac{GA_i}{h_i} = \frac{1}{3}\sum_{i=1}^4 \frac{|\overrightarrow{GA_i}|}{h_i}$$

$$> \frac{1}{3}\left|\sum_{i=1}^4 \frac{\overrightarrow{GA_i}}{h_i}\right| = \frac{1}{3}\left|\sum_{i=1}^4 \frac{\overrightarrow{GI}}{h_i} + \sum_{i=1}^4 \frac{\overrightarrow{IA_i}}{h_i}\right| = \frac{1}{3}\left|\left(\sum_{i=1}^4 \frac{1}{h_i}\right)\overrightarrow{GI} + \frac{1}{3V}\sum_{i=1}^4 s_i \overrightarrow{IA_i}\right|$$

$$= \frac{1}{3}\left(\sum_{i=1}^4 \frac{1}{h_i}\right) GI = \frac{GI}{3r} \qquad (\text{đ.p.c.m}).$$

**Nhận xét:** Một số bạn ở Hải Phòng, Hà Nội, Huế và Quảng Bình có lời giải tốt. Rất tiếc còn có bạn vô ý không đọc kỹ đầu bài nhầm $I$ là tâm mặt cầu ngoại tiếp nên đã giải sai. Để hoàn chỉnh lời giải bài toán, các bạn hãy chứng minh hệ thức véctơ $(2)$, xem như một bài toán phụ bổ sung kiến thức cần thiết.

*Nguyễn Đăng Phát*

---

## Bài L1/214

**Đề bài:** Hệ vật được bố trí như hình vẽ: $m_1$ được treo bằng dây mảnh không dãn, dây được vắt qua ròng rọc cố định gắn trên $m_2$, đầu kia của dây gắn với $m_3$. Buông tay khỏi $m_1$ thì hệ vật chuyển động làm cho dây treo $m_1$ bị lệch $30^\circ$ so với phương thẳng đứng. Cho $m_2 = 0{,}2\text{ kg}$, $m_3 = 0{,}4\text{ kg}$. Bỏ qua ma sát. Tính: khối lượng $m_1$; gia tốc các vật.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/218/figures/fig-09-l1-214.svg' | relative_url }}" alt="Bài L1/214 — Hệ vật m1, m2, m3 với ròng rọc cố định gắn trên m2">
  <figcaption>Hình vẽ Bài L1/214</figcaption>
</figure>

**Hướng dẫn giải:**

$m_1$ tham gia hai chuyển động: chuyển động theo phương nằm ngang sang phải với gia tốc $\overrightarrow{a_2}$; chuyển động theo phương của sợi dây lệch $30^\circ$ so với phương thẳng đứng với gia tốc $\overrightarrow{a_3}$: $\overrightarrow{a_1} = \overrightarrow{a_2} + \overrightarrow{a_3}$.

Viết phương trình định luật II Niutơn cho $m_2, m_3$ và chiếu lên phương ngang suy ra lực căng $T = 0{,}4 a_2 = 0{,}4 a_3$ và chú ý tới góc lệch của dây treo $m_1$ là $30^\circ$ suy ra $a_1 = a_2 = a_3 = a$.

Viết phương trình của định luật II Niutơn cho $m_1$, rồi chiếu lên phương ngang suy ra $T = m_1 a_2$ (chú ý $a_{1x} = \dfrac{a_2}{2}$). Từ đó rút ra $m_1 = 0{,}4\text{ kg}$.

Vì độ giảm thế năng của $m_1$ bằng tổng độ tăng động năng của cả $3$ vật rút ra $a = 3{,}46\text{ m/s}^2$ (chú ý $v_1 = v_2 = v_3 = at$).

**Nhận xét:** Một số em học sinh trường PTTH Phan Bội Châu (Vinh, Nghệ An) có lời giải gần hoàn chỉnh.

*MT*

---

## Bài L2/214

**Đề bài:** Điểm sáng $S$ ở trên trục chính của gương cầu lõm $G$, bán kính $R = 6\text{ cm}$, cách đỉnh gương $32\text{ cm}$. Đặt thấu kính hội tụ $L_1$ tiêu cự $f_1 = 6\text{ cm}$, đồng trục trong khoảng giữa $S$ và $G$:
1. Tìm các vị trí của thấu kính $L_1$ để ảnh của $S$ qua hệ thấu kính – gương lại trùng với $S$.
2. Thay thấu kính $L_1$ bằng thấu kính $L_2$ tiêu cự $f_2$ ta thấy chỉ có $1$ vị trí của $L_2$ cho ảnh của $S$ qua hệ thấu kính – gương lại trùng với $S$. Xác định $f_2$ và vị trí đặt $L_2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/218/figures/fig-10-l2-214.svg' | relative_url }}" alt="Bài L2/214 — Hệ thấu kính hội tụ L và gương cầu lõm G">
  <figcaption>Hình vẽ Bài L2/214</figcaption>
</figure>

**Hướng dẫn giải:**

Sơ đồ tạo ảnh qua hệ:

$$S \xrightarrow[d_1, d'_1]{L} S_1 \xrightarrow[d_2, d'_2]{G} S_2 \xrightarrow[d_3, d'_3]{L} S_3 \equiv S.$$

1) Để $S_3 \equiv S \Rightarrow S_2 \equiv S_1 \Rightarrow d'_2 = d_2$, rút ra $d_2 = 0$ hoặc $d_2 = 2f_g$; muốn vậy đỉnh gương $O_2 \equiv S_1$ hoặc tâm gương $C \equiv S_1$. Vận dụng $d_1 + d'_1 = 32$ *(hoặc $d_1 + d'_1 = 26$)* rút ra:

$$d_1 = 8\text{ cm}; \quad 24\text{ cm}; \quad 16{,}6\text{ cm}; \quad 9{,}4\text{ cm}.$$

2) Muốn cho chỉ có $1$ vị trí của $L_2$ cho ảnh trùng $S$, phải có $l = 4f_2 \Rightarrow f_2 = 8\text{ cm}$ *(và vị trí đặt $L_2$ ở trung điểm $SO_2$, cách $S$ một đoạn $16\text{ cm}$)*.

**Nhận xét:** Một số em ở Hà Nội, Đồng Nai, Nam Định và Hải Hưng có lời giải đúng và gọn.

*OK*
