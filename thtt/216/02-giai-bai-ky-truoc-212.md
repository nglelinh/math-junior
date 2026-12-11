---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/212 – Bài T10/212 và L1/212 – L2/212)"
slug: "02-giai-bai-ky-truoc-212"
section: "Giải bài kì trước"
author: "Tòa soạn"
issue: 216
month: "6"
year: 1995
magazine_pages: "3–8"
pages: "3–8"
lang: vi
permalink: /thtt/216/02-giai-bai-ky-truoc-212/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/216/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kì trước">
</figure>

## Bài T1/212

*Tìm số $\overline{xyz}$ biết rằng $\sqrt[3]{\overline{xyz}} = (x + y + z)^{4^n}$ với $n \in \mathbb{N}$.*

**Lời giải** *(của Trần Thị Ngọc Hải, 9T, Chuyên Lê Khiết, Quảng Ngãi)*:

Giả sử $n \ge 1$. Vì $x \ge 1$ nên nếu $y = z = 0$ thì $\sqrt[3]{\overline{xyz}} = \sqrt[3]{100} \notin \mathbb{N}$, trong khi đó $(x + y + z)^{4^n} \in \mathbb{N}$. Vô lí!

Nếu $y + z \ge 1$ thì $x + y + z \ge 2$, suy ra:
$$(x + y + z)^{4^n} \ge 2^4 = 16 > 10 = \sqrt[3]{1000} > \sqrt[3]{\overline{xyz}}.$$
Vậy $n = 0$. Ta có $\overline{xyz} = (x + y + z)^3$ $(1)$.

Mặt khác ta có $64 < \overline{xyz} < 1000$, hay $4 < x + y + z < 10$ $(2)$.

Ta lại có: nếu $a \in \mathbb{N}$ thì $a^3$ chia cho $9$ có số dư là $0, 1, 8$. Vậy $(x + y + z)^3$ chia cho $9$ có số dư là $0, 1, 8$. Từ $(1)$ suy ra $\overline{xyz}$ chia $9$ có số dư là $0, 1, 8$, hay $x + y + z$ chia $9$ có số dư là $0, 1, 8$ $(3)$.

Từ $(2)$ và $(3)$ suy ra $x + y + z = 8$ hoặc $9$:
- $x + y + z = 8 \Rightarrow (x + y + z)^3 = 8^3 = 512 = (5 + 1 + 2)^3$.
- $x + y + z = 9 \Rightarrow (x + y + z)^3 = 9^3 = 729 \ne (7 + 2 + 9)^3$.

Vậy $\overline{xyz} = 512$.

*Nhận xét:* Có rất nhiều bạn ở các tỉnh, thành (Hà Bắc, Hà Tây, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Trị, TP Hồ Chí Minh...) giải đúng và có lời giải tốt. — **Tố Nguyên**

---

## Bài T2/212

*Tìm tất cả các số thực $a, b, c$ để $|ax + by + cz| + |bx + cy + az| + |cx + ay + bz| = |x| + |y| + |z|$ là đẳng thức đúng $\forall x, y, z \in \mathbb{R}$.*

**Lời giải:**

*Điều kiện cần:* Do đẳng thức đúng với mọi $x, y, z \in \mathbb{R}$ nên với các giá trị $(1; 1; 1)$, $(1; 0; 0)$, $(1; -1; 0)$ của $(x; y; z)$, ta có hệ phương trình:
$$\begin{cases} |a + b + c| = 1 & (1) \\ |a| + |b| + |c| = 1 & (2) \\ |a - b| + |b - c| + |c - a| = 2 & (3) \end{cases}$$

Từ $(1)$ và $(2)$, ta có $a, b, c$ cùng dấu hoặc bằng $0$, nghĩa là $ab \ge 0$, $bc \ge 0$, $ca \ge 0$ $(4)$.

Từ $(2)$ và $(3)$, kết hợp với $|x - y| \le |x| + |y|$, ta có:
$$2|a| + 2|b| + 2|c| = |a - b| + |b - c| + |c - a| \le 2|a| + 2|b| + 2|c|.$$
Suy ra các dấu bằng phải xảy ra, hay $ab \le 0$, $bc \le 0$, $ca \le 0$ $(5)$.

Từ $(4)$ và $(5)$, ta có $ab = bc = ca = 0$, hay hai trong ba số $a, b, c$ phải bằng $0$. Kết hợp với $(1)$, ta có số còn lại phải bằng $\pm 1$.

*Điều kiện đủ:* Thay các giá trị $(\pm 1; 0; 0)$, $(0; \pm 1; 0)$, $(0; 0; \pm 1)$ cho bộ ba $(a; b; c)$ vào đẳng thức đang xét, ta được các đẳng thức đúng với mọi $x, y, z \in \mathbb{R}$. Vậy đó là các giá trị cần tìm của $(a; b; c)$.

*Nhận xét:* Các bài đều giải đúng, tuy nhiên còn nhiều bài giải chưa gọn, một vài bài quên nêu điều kiện đủ. Nhiều bạn ở Thái Bình, Thanh Hóa, Hải Phòng, Quảng Ngãi có lời giải tốt. — **Đặng Viễn**

---

## Bài T3/212

*Giải và biện luận phương trình sau theo tham số $a$:*
$$x^3 - 3x^2 + 3(a + 1)x - (a + 1)^2 = 0.$$

**Lời giải** *(của các bạn Đỗ Minh Hoàng, Nguyễn Thanh Nga, Trần Lê Nam, Nguyễn Việt Dũng)*:

Xét $a \ne -1$. Nhân hai vế với $(a + 1)$ ta được:
$$(a + 1)x^3 - 3x^2(a + 1) + 3x(a + 1)^2 - (a + 1)^3 = 0$$
$$\iff ax^3 + (x - a - 1)^3 = 0 \iff x\sqrt[3]{a} = a + 1 - x$$
$$\iff x(1 + \sqrt[3]{a}) = a + 1 \iff x = \frac{a + 1}{\sqrt[3]{a} + 1} = \sqrt[3]{a^2} - \sqrt[3]{a} + 1.$$

Với $a = -1$, phương trình trở thành $x^3 - 3x^2 = 0 \iff x = 0$ hoặc $x = 3$.

*Nhận xét:* Một số bạn sử dụng kết quả của bài T8/208 hoặc dùng phương pháp giải phương trình bậc ba tổng quát cũng cho kết quả đúng nhưng cách làm dài và không phù hợp với yêu cầu cho các lớp PTCS. — **Đặng Hùng Thắng**

---

## Bài T4/212

*Hình vuông $ABCD$ có cạnh đơn vị. Trên cạnh $AB$ và $AD$ chọn hai điểm $M, N$ sao cho chu vi tam giác $AMN$ bằng $2$. Chứng minh rằng hai tia $CM, CN$ chia đường chéo $BD$ thành ba đoạn thẳng mà độ dài ba đoạn này lập nên tam giác vuông có diện tích không lớn hơn $\dfrac{1}{(2 + \sqrt{2})^2}$.*

**Lời giải:**

Xét phép quay $R_C^{90^\circ}$ theo chiều kim đồng hồ, ta có $B \to D$, tam giác vuông $CBM \to$ tam giác vuông $CDM'$, nên $A, D, M'$ thẳng hàng và $BM = DM'$, $CM = CM'$.

Ta có:
$$NM' = ND + DM' = ND + BM = AD + AB - (AN + AM) = 2 - (2 - MN) = MN.$$
Kết hợp với $CM' = CM$, ta có $CN$ là trung trực của $MM'$, hay $M, M'$ đối xứng với nhau qua $CN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/216/figures/fig-01-t4-212.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/212">
  <figcaption>Hình vẽ Bài T4/212</figcaption>
</figure>

Lấy điểm $H$ trên tia $NM$ sao cho $NH = ND$, ta có $H$ đối xứng với $D$ qua $CN$ $(1)$ nên $\widehat{CHM} = \widehat{CDM'} = 90^\circ$. Mặt khác,
$$MH = MN - NH = NM' - ND = DM' = BM$$
nên hai tam giác vuông $BMC, HCM$ bằng nhau (trường hợp hai cạnh góc vuông). Suy ra $H$ đối xứng với $B$ qua $CM$ $(2)$.

Từ $(1)$ và $(2)$, ta có:
$$\widehat{EHF} = \widehat{EHC} + \widehat{CHF} = \widehat{EBC} + \widehat{CDF} = 45^\circ + 45^\circ = 90^\circ.$$
Vậy $\triangle EHF$ vuông tại $H$. Từ $(1), (2)$ ta lại có $FH = FD$ và $EH = EB$, và phần đầu của bài toán đã được chứng minh.

Đặt $x = HF$, $y = HE$; $S$ là diện tích $\triangle HEF$, ta có $S = \dfrac{1}{2}xy$. Do đó:
$$x + y \ge 2\sqrt{xy} = 2\sqrt{2S} \quad \text{và} \quad \sqrt{x^2 + y^2} \ge \sqrt{2xy} = 2\sqrt{S}.$$
Suy ra:
$$x + y + \sqrt{x^2 + y^2} \ge 2(1 + \sqrt{2})\sqrt{S}.$$
Mà vế trái bằng $BD = \sqrt{2}$, nên $\sqrt{S} \le \dfrac{1}{2 + \sqrt{2}}$ hay $S \le \dfrac{1}{(2 + \sqrt{2})^2}$, suy ra đpcm.

*Nhận xét:* Nhiều bạn ở Hà Nội, Quảng Bình, Nghệ An, Thái Bình có lời giải tốt. — **Đặng Viễn**

---

## Bài T5/212

*Trong mặt phẳng cho hai hình bình hành $ABCD$ và $A'B'C'D$ có đỉnh $D$ chung. Chứng minh rằng hai tam giác $AB'C$ và $A'BC'$ có cùng trọng tâm.*

**Lời giải:**

Gọi $M$ và $N$ lần lượt là trung điểm của các đoạn thẳng $DB'$ và $DB$, và $G = BM \cap B'N$ (nếu $D$ không thuộc đường thẳng $BB'$). Dễ thấy rằng $BM$ là đường trung tuyến chung của hai tam giác $DBB', A'BC'$ và $B'N$ là trung tuyến chung của hai tam giác $DBB', AB'C$. Vì vậy hai tam giác $AB'C$ và $A'BC'$ có cùng trọng tâm $G$ với tam giác $DBB'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/216/figures/fig-02-t5-212.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T5/212">
  <figcaption>Hình vẽ Bài T5/212</figcaption>
</figure>

Trường hợp $D \in (BB')$ thì hai đường thẳng $BM$ và $B'N$ trùng nhau nhưng ta cũng dễ dàng chứng minh được rằng các điểm $G_1$ chia trong đoạn $MB$ và $G_2$ chia trong đoạn $NB'$ theo cùng tỉ số $\dfrac{1}{2}$ trùng nhau, và do đó $G_1 \equiv G_2 \equiv G$ chính là trọng tâm của hai tam giác $AB'C$ và $A'BC'$.

*Nhận xét:*
1. Phần đông các bạn lập luận thiếu chặt chẽ vì quên không xét trường hợp $D$ thuộc đường thẳng $BB'$.
2. Một số bạn sử dụng phương pháp véctơ, lời giải khá gọn bằng cách chứng minh rằng $\overrightarrow{AA'} + \overrightarrow{B'B} + \overrightarrow{CC'} = \overrightarrow{0}$. Mặt khác lại có $\overrightarrow{AA'} + \overrightarrow{B'B} + \overrightarrow{CC'} = 3\overrightarrow{GG'}$, trong đó $G$ và $G'$ lần lượt là trọng tâm của các tam giác $AB'C$ và $A'BC'$. Từ đó suy ra $G' \equiv G$.
3. Nhiều bạn ở Thanh Hóa, Quảng Bình, Nghệ An, Thái Bình, Quảng Ngãi, Minh Hải, Hà Tĩnh, Hà Nội, Hải Phòng có lời giải tốt. — **Nguyễn Đăng Phát**

---

## Bài T6/212

*Chứng minh rằng tồn tại các số nguyên dương $x, y, z$ thỏa mãn đẳng thức $x^x + y^y = z^p$, trong đó $p$ là một số nguyên tố lẻ.*

**Lời giải** *(của các bạn Nguyễn Anh Hoa, Nguyễn Ngọc Hưng, Đỗ Quang Thọ, Trịnh Hữu Trung, Dương Văn Yên, Trần Nguyên Ngọc và Ngô Đức Thành)*:

Ta chứng minh bài toán tổng quát sau: *Cho $n \in \mathbb{N}^*$ và số nguyên tố $p$ thỏa mãn điều kiện $n \not\vdots\, p$. Chứng minh rằng tồn tại các số nguyên dương $x_1, x_2, \dots, x_n, x_{n+1}$ thỏa mãn đẳng thức $x_1^{x_1} + x_2^{x_2} + \dots + x_n^{x_n} = x_{n+1}^p$.*

Thật vậy, chọn $x_1 = x_2 = \dots = x_n = n^{p-1}$, ta có:
$$x_1^{x_1} + x_2^{x_2} + \dots + x_n^{x_n} = n \cdot \left(n^{p-1}\right)^{n^{p-1}} = n^{(p-1)n^{p-1} + 1}. \tag{1}$$

Vì $n \not\vdots\, p$ và $p$ nguyên tố nên $n^{p-1} \equiv 1 \pmod{p}$ (theo Định lí nhỏ Fecma) $\Rightarrow (p - 1)n^{p-1} + 1 \equiv 0 \pmod{p} \Rightarrow$ tồn tại $k \in \mathbb{N}^*$ sao cho $(p - 1)n^{p-1} + 1 = kp$. Bởi thế, từ $(1)$ ta thấy khi chọn $x_{n+1} = n^k$ thì ta sẽ có $n + 1$ số nguyên dương $x_1, x_2, \dots, x_n, x_{n+1} = n^k$ thỏa mãn yêu cầu của đề bài.

Đặc biệt, cho $n = 2$ và $p$ là số nguyên tố lẻ, từ bài toán tổng quát ta có bài toán đã ra.

*Nhận xét:*
1. Kết quả của bài toán tổng quát vẫn không thay đổi khi thay điều kiện «$n \in \mathbb{N}^*$, $p$ là nguyên tố và $n \not\vdots\, p$» bởi điều kiện «$n, p \in \mathbb{N}^*$ và $(n, p) = 1$».
2. Do không hiểu rằng số nguyên tố lẻ $p$ trong bài ra là số cho trước, nên không ít bạn đã cho lời giải sai. Nhiều bạn ở Hải Phòng, Hà Nội, Thanh Hóa, Nghệ An, Quảng Ngãi, Huế, TP Hồ Chí Minh, Minh Hải có lời giải tốt. — **Nguyễn Khắc Minh**

---

## Bài T7/212

*Chứng minh hệ phương trình*
$$\begin{cases} x^2 = y^3 + y^2 + y + a, \\ y^2 = z^3 + z^2 + z + a, \\ z^2 = x^3 + x^2 + x + a \end{cases}$$
*có một nghiệm duy nhất.*

**Lời giải** *(của bạn Thái Minh Hoàng – 11T Nguyễn Bỉnh Khiêm, Vĩnh Long)*:

Xét hàm $f(t) = t^3 + t^2 + t + a$ có $f'(t) = 3t^2 + 2t + 1 > 0$, do đó $f(t)$ là hàm đồng biến. Hệ phương trình có dạng:
$$\begin{cases} x^2 = f(y), \\ y^2 = f(z), \\ z^2 = f(x). \end{cases}$$

Không giảm tổng quát giả sử $x$ lớn nhất.

**a) $x \ge y \ge z$:** Khi đó $f(x) \ge f(y) \ge f(z) \Rightarrow z^2 \ge x^2 \ge y^2$.
- Nếu $z \ge 0$ thì $x \ge y \ge z \ge 0 \Rightarrow x^2 \ge y^2 \ge z^2 \Rightarrow x^2 = y^2 = z^2 \Rightarrow f(x) = f(y) = f(z) \Rightarrow x = y = z$.
- Nếu $x \le 0 \Rightarrow 0 \ge x \ge y \ge z \Rightarrow x^2 \le y^2 \le z^2 \Rightarrow x^2 = y^2 = z^2 \Rightarrow x = y = z$.
- Nếu $x > 0 > z$: Khi đó $y^2 = f(z) < f(0) = a \Rightarrow a > 0$. Lại có $z^2 = f(x) > f(0) = a \Rightarrow z < -\sqrt{a} \Rightarrow y^2 = f(z) < f(-\sqrt{a}) = -\sqrt{a}\,(\sqrt{a} - 1)^2 \le 0$, vô lí. Vậy không xảy ra $x > 0 > z$.

**b) $x \ge z \ge y$:** Khi đó $z^2 \ge y^2 \ge x^2$.
- Tương tự như trên, nếu $y \ge 0$ hay $x \le 0$ ta suy ra $x = y = z$.
- Nếu $x > 0 > y \Rightarrow x^2 = f(y) < f(0) = a$ và $z^2 = f(x) > f(0) = a$. Nếu $z > \sqrt{a}$ thì $x \ge z > \sqrt{a} \Rightarrow x^2 \ge z^2 \Rightarrow x^2 = y^2 = z^2 \Rightarrow x = y = z$, trái với $x > 0 > y$. Nếu $z < -\sqrt{a}$, lí luận như a) dẫn đến mâu thuẫn.

Vậy hệ có nghiệm duy nhất $x = y = z = t_0$, ở đó $t_0$ là nghiệm duy nhất của phương trình $t^3 + t^2 + t + a = 0$.

*Nhận xét:* Rất nhiều bạn mắc sai lầm khi cho rằng «không mất tổng quát có thể giả sử $x \ge y \ge z$». Một số bạn ở Hải Phòng, Quảng Ngãi, Đắk Lắk, Đồng Tháp, Thanh Hóa có lời giải tốt. — **Đặng Hùng Thắng**

---

## Bài T8/212

*Cho dãy số $a_n$ được xác định bởi $a_1 = 1$ và $a_n = 1 + n\left\{\dfrac{1 + a_{n-1}}{n}\right\}$ với mọi $n \ge 2$ $(1)$. Chứng minh rằng $a_n = 1 + 2\left(n - 2^{[\log_2 n]}\right)$ với mọi $n \ge 1$ (ở đây $[a]$ là phần nguyên của $a$ và $\{a\} = a - [a]$ là phần phân của $a$).*

**Lời giải** *(của tất cả các bạn)*:

Ta có:
$$\left[\frac{1 + a_{n-1}}{n}\right] \le \frac{1 + a_{n-1}}{n} < \left[\frac{1 + a_{n-1}}{n}\right] + 1$$
hay
$$n\left[\frac{1 + a_{n-1}}{n}\right] \le 1 + a_{n-1} < n\left[\frac{1 + a_{n-1}}{n}\right] + n.$$
Suy ra:
$$1 \le a_n = 2 + a_{n-1} - n\left[\frac{1 + a_{n-1}}{n}\right] < n + 1, \quad \forall n \ge 2.$$

Ta chứng minh bằng phương pháp quy nạp. Khi $n = 1$, ta có $1 + 2\left(1 - 2^{[\log_2 1]}\right) = 1 = a_1$, nên công thức đúng với $n = 1$.

Giả sử công thức đúng với $n = k$, tức là $a_k = 1 + 2\left(k - 2^{[\log_2 k]}\right)$. Đặt $p = [\log_2 k]$ thì $a_k = 1 + 2(k - 2^p)$ và $p \le \log_2 k < p + 1 \Rightarrow 2^p \le k < 2^{p+1}$.

Vì $a_k \le k$ nên cần xét hai trường hợp:

- **Trường hợp 1 ($a_k < k$):** Khi đó $a_k = 1 + 2(k - 2^p) < k \Rightarrow 2^p \le k < k + 1 < 2^{p+1} \Rightarrow p < \log_2(k + 1) < p + 1 \Rightarrow p = [\log_2(k + 1)]$. Do $a_k < k \Rightarrow 0 < 1 + a_k < k + 1 \Rightarrow \left[\dfrac{1 + a_k}{k + 1}\right] = 0$. Do vậy:
$$a_{k+1} = 2 + a_k - (k + 1)\left[\frac{1 + a_k}{k + 1}\right] = 2 + a_k = 2 + 1 + 2(k - 2^p) = 1 + 2(k + 1 - 2^p) = 1 + 2\left(k + 1 - 2^{[\log_2(k + 1)]}\right).$$

- **Trường hợp 2 ($a_k = k$):** Khi đó $a_k = 1 + 2(k - 2^p) = k \Rightarrow k + 1 = 2^{p+1} \Rightarrow p + 1 = [\log_2(k + 1)]$. Vậy:
$$a_{k+1} = 2 + a_k - (k + 1)\left[\frac{1 + a_k}{k + 1}\right] = 2 + a_k - (k + 1)\left[\frac{1 + k}{k + 1}\right] = 2 + a_k - (k + 1)$$
$$= 2 + 1 + 2(k - 2^p) - 2^{p+1} = 1 + 2(k + 1 - 2^{p+1}) = 1 + 2\left(k + 1 - 2^{[\log_2(k + 1)]}\right).$$

Bài toán được chứng minh.

*Nhận xét:* Đông đảo bạn đọc ở Hà Nội, Hòa Bình, Thái Bình, Huế, Đà Nẵng, Minh Hải, Nghệ An, Quảng Ngãi, Thanh Hóa, Hải Phòng có lời giải tốt. — **Nguyễn Văn Mậu**

---

## Bài T9/212

*Các điểm $A_0, B_0, C_0, D_0$ tương ứng là trọng tâm các mặt $BCD, CDA, DAB, ABC$ của tứ diện $ABCD$. Gọi $A_1, B_1, C_1, D_1$ tương ứng là các điểm đối xứng của các đỉnh $A, B, C, D$ của tứ diện qua một điểm $O$ cho trước trong không gian. Chứng minh rằng các đường thẳng $A_0 A_1, B_0 B_1, C_0 C_1$ và $D_0 D_1$ đồng quy.*

**Lời giải:**

Gọi $G$ là trọng tâm tứ diện $ABCD$ và $O'$ đối xứng với $O$ qua $G$; thế thì theo giả thiết ta có các hệ thức sau:
$$\text{(i)}\quad 2\overrightarrow{OO'} = 4\overrightarrow{OG} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD} = \overrightarrow{OA} + 3\overrightarrow{OA_0} = \overrightarrow{OB} + 3\overrightarrow{OB_0} = \overrightarrow{OC} + 3\overrightarrow{OC_0} = \overrightarrow{OD} + 3\overrightarrow{OD_0},$$
hay là:
$$\text{(ii)}\quad 2\overrightarrow{OO'} = -\overrightarrow{OA_1} + 3\overrightarrow{OA_0} = -\overrightarrow{OB_1} + 3\overrightarrow{OB_0} = -\overrightarrow{OC_1} + 3\overrightarrow{OC_0} = -\overrightarrow{OD_1} + 3\overrightarrow{OD_0}.$$

Các hệ thức (ii) này chứng tỏ rằng các đường thẳng $A_0 A_1, B_0 B_1, C_0 C_1$ và $D_0 D_1$ đồng quy ở điểm $O'$, chia ngoài các đoạn thẳng tương ứng theo tỉ số $\dfrac{1}{3}$:
$$\frac{\overline{O'A_0}}{\overline{O'A_1}} = \frac{\overline{O'B_0}}{\overline{O'B_1}} = \frac{\overline{O'C_0}}{\overline{O'C_1}} = \frac{\overline{O'D_0}}{\overline{O'D_1}} = \frac{1}{3}.$$
Nói khác đi là, tứ diện $A_0 B_0 C_0 D_0$ là hình vị tự của tứ diện $A_1 B_1 C_1 D_1$ trong phép vị tự $V_{O'}^{1/3}$, tâm $O'$, tỉ số $\dfrac{1}{3}$, trong đó $O'$ đối xứng với $O$ qua trọng tâm $G$ của tứ diện $ABCD$.

*Nhận xét:*
1. Phần đông các bạn không sử dụng phương pháp véctơ hoặc không sử dụng độ dài đại số nên nhìn chung lập luận thiếu chặt chẽ. Có bạn lấy điểm $A_2$ xác định bởi $\overrightarrow{OG} = \dfrac{1}{3}\overrightarrow{OA_2}$ rồi chứng minh $\overrightarrow{A_0 A_2} = \overrightarrow{A_1 A_0}$ nên $A_0 A_1$ đi qua $A_2$, nhưng từ đó không thể kết luận $B_0 B_1, C_0 C_1, D_0 D_1$ đều đi qua $A_2$ bằng suy luận tương tự.
2. Cũng có thể sử dụng phương pháp biến hình: phép đối xứng tâm $O$ là phép vị tự $V_O^{-1}$, xét phép đồng dạng $Z = V_G^{-1/3} \circ V_O^{-1}$ biến tứ diện $A_1 B_1 C_1 D_1$ thành tứ diện $A_0 B_0 C_0 D_0$, là một phép vị tự tỉ số $k = (-1)\left(-\dfrac{1}{3}\right) = \dfrac{1}{3}$, do đó $A_0 A_1, B_0 B_1, C_0 C_1, D_0 D_1$ đồng quy ở tâm vị tự $O'$. — **Nguyễn Đăng Phát**

---

## Bài T10/212

*Cho tam giác $ABC$ cân ở $A$. Trên $AB$ lấy một điểm $D$ và trên $BC$ ta lấy một điểm $E$ sao cho hình chiếu của $DE$ lên $BC$ bằng $\dfrac{1}{2}BC$. Chứng minh rằng đường vuông góc với $DE$ tại $E$ luôn đi qua một điểm cố định.*

**Lời giải** *(Mai Đức Khoa, 12A, Ba Đình, Nga Sơn, Thanh Hóa)*:

Gọi $M, H$ lần lượt là hình chiếu vuông góc của $D$ và $A$ trên $BC$; gọi giao điểm của đường thẳng qua $E$ vuông góc với $DE$ và đường thẳng $AH$ là $N$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/216/figures/fig-03-t10-212.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T10/212">
  <figcaption>Hình vẽ Bài T10/212</figcaption>
</figure>

Ta có $BH = ME = \dfrac{1}{2}BC \Rightarrow BM = HE$.

Mặt khác $\widehat{HNE} = \widehat{MED}$ (cùng phụ với $\widehat{HEN}$). Do đó $\triangle HNE \sim \triangle MED$ (trường hợp đồng dạng của tam giác vuông), suy ra:
$$\frac{HN}{ME} = \frac{HE}{DM} \Rightarrow \frac{2HN}{BC} = \frac{HE}{DM} = \frac{BM}{DM} = \frac{BH}{HA} \Rightarrow HN = \frac{BH \cdot BC}{2HA}.$$
Vậy $N$ là điểm cố định và ta có đpcm.

*Nhận xét:* Bài này được các bạn giải bằng nhiều cách, số đông giải rất dài. Nhiều bạn trên cả nước (Bắc Thái, Hòa Bình, Hà Nội, Nam Hà, Hải Hưng, Vĩnh Phú, Hải Phòng, Thái Bình, Hà Tây, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Trị, Huế, Đà Nẵng, Quảng Ngãi, Đắk Lắk, Phú Yên, Bình Thuận, Bà Rịa – Vũng Tàu, TP Hồ Chí Minh, Tiền Giang, Vĩnh Long, Đồng Tháp, Minh Hải...) giải đúng và ngắn gọn. — **Vũ Kim Thủy**

---

## Bài L1/212

*Một băng chuyền nghiêng một góc $\alpha$ so với phương ngang, đang chuyển động $v_0$ xuống dưới. Một hòn gạch nằm trên băng chuyền và được giữ yên bằng một sợi dây buộc cố định ở đầu trên (hình vẽ). Người ta cắt đứt dây. Tính công của lực ma sát tác dụng lên hòn gạch cho đến thời điểm hòn gạch đạt được vận tốc $v_0$ của băng chuyền. Cho hệ số ma sát giữa viên gạch và băng chuyền là $\mu$, khối lượng của viên gạch là $m$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/216/figures/fig-04-l1-212-setup.svg' | relative_url }}" alt="Hình vẽ đề Bài L1/212 — Hòn gạch trên băng chuyền nghiêng">
  <figcaption>Sơ đồ Bài L1/212</figcaption>
</figure>

**Hướng dẫn giải:**

Ta hãy xét chuyển động của viên gạch trong hệ quy chiếu gắn với mặt đất. Trong hệ quy chiếu này viên gạch chịu tác dụng của ba lực: trọng lực $\vec{P}$, phản lực $\vec{N}$ của băng chuyền và lực ma sát trượt $\vec{F}_{\text{ms}}$. Hợp lực của chúng sẽ truyền gia tốc cho viên gạch làm tăng vận tốc của nó từ $0$ đến $v_0$ *(hình vẽ)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/216/figures/fig-05-l1-212-forces.svg' | relative_url }}" alt="Phân tích lực tác dụng lên viên gạch trên băng chuyền">
  <figcaption>Các lực tác dụng lên viên gạch</figcaption>
</figure>

Áp dụng định lí động năng:
$$A_P + A_{F_{\text{ms}}} = \Delta W_{\text{đ}} \Rightarrow mgh + F_{\text{ms}}\cdot s = \frac{1}{2}mv_0^2 \Rightarrow mg s\sin\alpha + \mu mg s\cos\alpha = \frac{1}{2}mv_0^2.$$
Suy ra:
$$s = \frac{v_0^2}{2g(\sin\alpha + \mu\cos\alpha)}.$$
Do đó công của lực ma sát là:
$$A_{F_{\text{ms}}} = F_{\text{ms}}\cdot s = \frac{\mu mg\cos\alpha \cdot v_0^2}{2g(\sin\alpha + \mu\cos\alpha)} = \frac{mv_0^2}{2}\cdot\frac{\mu}{\mu + \operatorname{tg}\alpha}.$$

*Nhận xét:* Các bạn ở Thái Bình, Quảng Bình, Nghệ An, Hà Nội có lời giải tốt. — **OK.**

---

## Bài L2/212

*Với mạch điện vẽ bên, số chỉ của vôn kế là $30\text{ V}$ khi ngắt $K_1$ mở, là $27\text{ V}$ khi chỉ đóng ngắt $K_1$, là $24\text{ V}$ khi chỉ đóng 2 ngắt $K_1, K_2$, là $18\text{ V}$ khi đóng cả $K_1, K_2, K_3$. Biết khi đóng $K_1, K_2, K_3$, biến trở $R_3 = 4{,}8\,\Omega$ và nguồn điện phát công suất $270\text{ W}$.*
1. *Tính $E, r$ và giá trị mọi điện trở ngoài.*
2. *Nhích con chạy $C$ ở $R_3$ sang phải hay sang trái để công suất mạch ngoài giảm?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/216/figures/fig-06-l2-212.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/212">
  <figcaption>Mạch điện Bài L2/212</figcaption>
</figure>

**Lời giải:**

Khi đóng $K_1, K_2, K_3$, có dòng chính qua nguồn:
$$I''' = \frac{E}{r} - \frac{18}{r} = \frac{18}{R_V} + \frac{18}{R_1} + \frac{18}{R_2} + \frac{18}{4{,}8}. \tag{1}$$
Khi chỉ đóng $K_1, K_2$, dòng chính qua nguồn:
$$I'' = \frac{E}{r} - \frac{24}{r} = \frac{24}{R_V} + \frac{24}{R_1} + \frac{24}{R_2}. \tag{2}$$
Khi chỉ đóng $K_1$, dòng chính qua nguồn:
$$I' = \frac{E}{r} - \frac{27}{r} = \frac{27}{R_V} + \frac{27}{R_1}. \tag{3}$$
Khi $K_1$ mở, dòng chính qua nguồn:
$$I = \frac{E}{r} - \frac{30}{r} = \frac{30}{R_V}. \tag{4}$$

Từ đó:
- $4I''' - 3I'' = \dfrac{E}{r} = 15 \Rightarrow E = 15r$.
- $9I'' - 8I' = \dfrac{E}{r} = \dfrac{216}{R_2} \Rightarrow R_2 = 14{,}4\,\Omega$.
- $10I' - 9I = \dfrac{E}{r} = \dfrac{270}{R_1} \Rightarrow R_1 = 18\,\Omega$.

Ta có $P''' = E I''' = E\left(\dfrac{E}{r} - \dfrac{18}{r}\right) = 270 \Rightarrow E = 36\text{ V}$. Từ đó $r = 2{,}4\,\Omega$ và $R_V = 12\,\Omega$.

Vì khi $K_1, K_2, K_3$ đóng có $R_3 = 4{,}8\,\Omega$ và $U_V = 18\text{ V} = \dfrac{E}{2}$ nên mạch ngoài đạt công suất cực đại. Vậy cho con chạy $C$ sang trái hay sang phải, công suất mạch ngoài đều giảm.

*Nhận xét:* Các bạn ở Hà Nội, Đắk Lắk, Ninh Bình, Tiền Giang, Quảng Bình có lời giải tốt. — **MT**
