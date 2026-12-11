---
layout: thtt_article
title: "Kết quả Giải toán qua thư (Số 152: Bài 1–6)"
slug: "08-ket-qua-giai-toan-qua-thu-152"
section: "Kết quả Giải toán qua thư"
author: "Phùng Kim Dung, Hồ Quang Vinh, Nguyễn Anh Dũng, Cao Văn Dũng, Trịnh Hoài Dương, Nguyễn Minh Hà"
issue: 154
month: "12"
year: 2015
magazine_pages: "12–15"
pages: "12–15"
lang: vi
permalink: /thtt/154/08-ket-qua-giai-toan-qua-thu-152/
---

### Bài 1(152)

**Đề bài.** Tìm chữ số tận cùng của một lũy thừa, biết rằng cơ số của lũy thừa đó là số tự nhiên lớn nhất có hai chữ số và hiệu hai chữ số đó bằng $7$, số mũ của lũy thừa đó là số tự nhiên nhỏ nhất có $16$ ước số dương.

**Lời giải.** Số tự nhiên lớn nhất có hai chữ số là $99$ mà hiệu của hai chữ số là $7$ nên số đó là $92$.

Gọi $n$ là số tự nhiên nhỏ nhất có $16$ ước số dương. Vì $16 = 16 \cdot 1 = 8 \cdot 2 = 4 \cdot 4 = 4 \cdot 2 \cdot 2 = 2 \cdot 2 \cdot 2 \cdot 2$ nên $n$ có nhiều nhất $4$ ước số nguyên tố. Vì $n$ là số nhỏ nhất nên ta xét các trường hợp:

- Nếu $n$ chỉ có một ước số nguyên tố là $2$, đặt $n = 2^x$ thì $x + 1 = 16 \Rightarrow x = 15$. Suy ra $n = 2^{15}$.
- Nếu $n$ có hai ước số nguyên tố là $2$ và $3$, đặt $n = 2^x \cdot 3^y$ ($x \ge y$). Ta có $(x + 1)(y + 1) = 8 \cdot 2$ hoặc $(x + 1)(y + 1) = 4 \cdot 4$. Do đó $x = 7,\ y = 1$ hoặc $x = y = 3$. Suy ra $n = 2^7 \cdot 3^1$ hoặc $n = 2^3 \cdot 3^3$.
- Nếu $n$ có ba ước số nguyên tố là $2, 3$ và $5$, đặt $n = 2^x \cdot 3^y \cdot 5^z$ ($x \ge y \ge z$). Khi đó $(x + 1)(y + 1)(z + 1) = 4 \cdot 2 \cdot 2$. Suy ra $x = 3,\ y = 1,\ z = 1$. Do đó $n = 2^3 \cdot 3^1 \cdot 5^1$.
- Nếu $n$ có bốn ước số nguyên tố là $2, 3, 5$ và $7$. Đặt $n = 2^x \cdot 3^y \cdot 5^z \cdot 7^t$ ($x \ge y \ge z \ge t$). Khi đó $(x + 1)(y + 1)(z + 1)(t + 1) = 2 \cdot 2 \cdot 2 \cdot 2$. Suy ra $x = y = z = t = 1$. Do đó $n = 2 \cdot 3 \cdot 5 \cdot 7$.

Vì $n$ nhỏ nhất nên $n = 120$.

Ta có $92^{120} = (92^4)^{30} = (\dots 6)^{30} = (\dots 6)$.

Vậy chữ số tận cùng cần tìm là $6$.

**Nhận xét** *(Phùng Kim Dung)*: Đây là một bài toán hay và kiến thức tương đối cơ bản nên rất nhiều bạn tham gia và giải đúng, tuy nhiên một số bạn còn xét thiếu trường hợp của $n$. Nhiều bạn đến từ Hà Tĩnh, Nghệ An, Vĩnh Phúc, Bà Rịa – Vũng Tàu và Phú Yên có lời giải trình bày đẹp, chính xác được khen kì này.

### Bài 2(152)

**Đề bài.** Cho tam giác $ABC$ có $\widehat{A} = 45^\circ$; $\widehat{B} = 120^\circ$. Trên tia $AB$ lấy điểm $D$ sao cho $AD = 3AB$. Tính số đo góc $ADC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/154/figures/fig-07-gtqt-2-152.svg' | relative_url }}" alt="Hình vẽ lời giải Bài 2(152)">
  <figcaption>Hình vẽ lời giải Bài 2(152).</figcaption>
</figure>

**Lời giải.** Kẻ $DH \perp BC$ ($H \in BC$). Từ giả thiết $\widehat{ABC} = 120^\circ \Rightarrow \widehat{HBD} = 60^\circ \Rightarrow \widehat{HDB} = 30^\circ$.

Từ đó $BH = \dfrac{1}{2}BD = BA$, suy ra $\triangle BAH$ cân tại $B$, dẫn đến $\widehat{HAB} = 30^\circ$. Vậy tam giác $HAD$ cân tại $H$, suy ra $HA = HD$. (1)

Lại có $\widehat{HAC} = \widehat{HCA} = 15^\circ$, nên tam giác $HAC$ cân tại $H$, suy ra $HA = HC$. (2)

Từ (1), (2) ta thấy $HC = HD$, nghĩa là tam giác $HCD$ vuông cân tại $H$. Suy ra $\widehat{HDC} = 45^\circ$.

Do đó $\widehat{ADC} = \widehat{BDH} + \widehat{HDC} = 45^\circ + 30^\circ = 75^\circ$.

**Nhận xét** *(Hồ Quang Vinh)*: Tất cả các lời giải gửi về tòa soạn đều tìm đúng kết quả $\widehat{ADC} = 75^\circ$. Nhiều bạn đến từ Vĩnh Phúc, Phú Thọ, Nghệ An, Hà Tĩnh và Phú Yên có lời giải ngắn gọn được khen.

### Bài 3(152)

**Đề bài.** Giải hệ phương trình:

$$\begin{cases}
x + y + z = 2016 & (1) \\
\dfrac{xy}{x^2 + xy + y^2} + \dfrac{yz}{y^2 + yz + z^2} + \dfrac{zx}{z^2 + zx + x^2} = 1. & (2)
\end{cases}$$

**Lời giải.**

- Nếu $x = 0$, từ $(2)$ suy ra $\dfrac{yz}{y^2 + yz + z^2} = 1 \Rightarrow y^2 + z^2 = 0 \Rightarrow y = 0;\ z = 0$ (không thỏa mãn).

Vậy $x \ne 0$. Tương tự, ta có $y \ne 0;\ z \ne 0$.

Do đó $x^2 + xy + y^2 = \left(x + \dfrac{y}{2}\right)^2 + \dfrac{3y^2}{4} > 0$.

Ta có $(x - y)^2 \ge 0 \Rightarrow x^2 + y^2 \ge 2xy \Rightarrow x^2 + xy + y^2 \ge 3xy \Rightarrow \dfrac{xy}{x^2 + xy + y^2} \le \dfrac{1}{3}$.

Dấu đẳng thức xảy ra khi và chỉ khi $x = y$.

Tương tự: $\dfrac{yz}{y^2 + yz + z^2} \le \dfrac{1}{3}$; $\dfrac{zx}{z^2 + zx + x^2} \le \dfrac{1}{3}$.

Suy ra:

$$\frac{xy}{x^2 + xy + y^2} + \frac{yz}{y^2 + yz + z^2} + \frac{zx}{z^2 + zx + x^2} \le 1. \tag{3}$$

Dấu đẳng thức ở $(3)$ xảy ra khi $x = y = z$. Kết hợp với $(1)$, ta được:

$$x = y = z = \frac{2016}{3} = 672.$$

Vậy hệ phương trình có nghiệm duy nhất là $(x, y, z) = (672;\ 672;\ 672)$.

**Nhận xét** *(Nguyễn Anh Dũng)*: Hầu hết các bạn gửi bài về tòa soạn đều làm theo cách trên. Một số bạn viết $\dfrac{xy}{x^2 + xy + y^2} \le \dfrac{xy}{3xy} = \dfrac{1}{3}$ là thiếu chặt chẽ vì một trong hai số $x, y$ có thể là số âm. Nhiều bạn đến từ Nghệ An, Bắc Ninh, Vĩnh Phúc, Hà Nội và Hà Tĩnh có bài giải tốt được tuyên dương.

### Bài 4(152)

**Đề bài.** Cho tam giác $ABC$ vuông tại $C$ có $BC = a,\ AC = b,\ AB = c$. Tìm giá trị nhỏ nhất của:

$$P = \frac{(a + b)(b + c)(c + a)}{abc}.$$

**Lời giải.** Theo giả thiết thì $\triangle ABC$ vuông tại $C$ nên $c^2 = a^2 + b^2 \ge 2ab \Rightarrow c \ge \sqrt{2ab}$.

Ta có:

$$(a + b)(b + c)(c + a) = (a + b)\left[ab + c(a + b) + c^2\right] = (a + b)\left[ab + \frac{c^2}{2} + c(a + b) + \frac{c^2}{2}\right].$$

Áp dụng bất đẳng thức AM–GM ta có:

$$(a + b)\left[ab + \frac{c^2}{2} + c(a + b) + \frac{c^2}{2}\right] \ge 2\sqrt{ab}\left(\sqrt{2}c\sqrt{ab} + 2c\sqrt{ab} + \frac{c\sqrt{2ab}}{2}\right) = abc(4 + 3\sqrt{2}).$$

Suy ra:

$$P = \frac{(a + b)(b + c)(c + a)}{abc} \ge \frac{abc(4 + 3\sqrt{2})}{abc} = 4 + 3\sqrt{2}.$$

Dấu đẳng thức xảy ra khi $a^2 + b^2 = c^2;\ 2ab = c^2;\ a = b \Leftrightarrow a = b = \dfrac{c}{\sqrt{2}}$.

Vậy $\min P = 4 + 3\sqrt{2}$ khi $\triangle ABC$ vuông cân tại $C$.

**Nhận xét** *(Cao Văn Dũng)*: Rất nhiều bạn tham gia giải bài, một số bạn giải chưa cẩn thận nên dẫn đến sai sót. Các bạn tiêu biểu có lời giải đúng và ngắn gọn đến từ Phú Thọ, Bắc Ninh, Hà Tĩnh, Vĩnh Phúc, Nghệ An, Hà Nội, Hải Dương và Quảng Ngãi được khen kì này.

### Bài 5(152)

**Đề bài.** Kí hiệu $[y]$ là số nguyên lớn nhất không vượt quá $y$ và phần lẻ của $y$ là $\{y\} = y - [y]$. Giải phương trình $[x[x]] + 4\{x\} = 16$.

**Lời giải** *(theo bạn Lê Công Khôi, 9B, THCS Thanh Hà, Thanh Hà, Phú Thọ)*:

Dễ thấy $0 \le \{x\} < 1$ với mọi $x$. (1)

Do $[x[x]] \in \mathbb{Z}$, $16 \in \mathbb{Z}$ và $[x[x]] + 4\{x\} = 16$ nên $4\{x\} \in \mathbb{Z}$. (2)

Từ $(1)$ và $(2)$ suy ra $\{x\}$ chỉ có thể nhận các giá trị $0;\ \dfrac{1}{4};\ \dfrac{1}{2};\ \dfrac{3}{4}$.

Ta có:

$$[x[x]] + 4\{x\} = 16 \Leftrightarrow [([x] + \{x\})[x]] + 4\{x\} = 16 \Leftrightarrow \left[[x]^2 + \{x\} \cdot [x]\right] + 4\{x\} = 16. \tag{*}$$

- **TH1.** $\{x\} = 0$. Khi đó $x = [x]$. Ta có $(*) \Leftrightarrow x^2 = 16 \Leftrightarrow x = 4$ và $x = -4$ (thử lại thấy thỏa mãn).
- **TH2.** $\{x\} = \dfrac{1}{4}$. Ta có:

$$(*) \Leftrightarrow \left[[x]^2 + \frac{1}{4}[x]\right] = 15 \Leftrightarrow 15 \le [x]^2 + \frac{1}{4}[x] < 16$$

$$\Leftrightarrow 15 + \frac{1}{64} \le \left([x] + \frac{1}{8}\right)^2 < 16 + \frac{1}{64} \Leftrightarrow \begin{cases} 3{,}75 \le [x] < 3{,}975 \\ \text{hoặc } -3{,}875 \ge [x] > -4 \end{cases} \Leftrightarrow [x] = -4.$$

Mà $\{x\} = \dfrac{1}{4}$ nên $x = -3{,}75$ (thử lại thấy thỏa mãn).

- **TH3.** $\{x\} = \dfrac{1}{2}$. Làm tương tự như TH2 ta được $x = -3{,}5$.
- **TH4.** $\{x\} = \dfrac{3}{4}$. Làm tương tự như TH2 ta được $x = -3{,}25$.

Vậy các giá trị cần tìm của $x$ là: $-4;\ -3{,}75;\ -3{,}5;\ -3{,}25;\ 4$.

**Nhận xét** *(Trịnh Hoài Dương)*: Có rất đông các bạn gửi bài đến tòa soạn, tuy nhiên có nhiều bạn sử dụng biến đổi $4\{x\} = [4x]$ là sai nên giải sai bài toán. Một số bạn có lời giải tốt đến từ Nghệ An, Hà Nội và Vĩnh Phúc được khen kì này.

### Bài 6(152)

**Đề bài.** Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$, hai đường cao $BD$ và $CE$. Gọi $I$ là trung điểm của $DE$. Tia $AI$ cắt đường tròn $(O)$ tại $M$ khác $A$. Gọi $N$ là điểm đối xứng của $M$ qua $BC$. Chứng minh rằng $\widehat{BNC} = \widehat{DNE}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/154/figures/fig-08-gtqt-6-152.svg' | relative_url }}" alt="Hình vẽ lời giải Bài 6(152)">
  <figcaption>Hình vẽ lời giải Bài 6(152).</figcaption>
</figure>

**Lời giải.**

- Nếu $AB = AC$ (bạn đọc tự chứng minh).
- Nếu $AB \ne AC$. Không mất tính tổng quát giả sử $AB < AC$. Lúc đó $E \in AB$ và $D \in AC$. Gọi $H$ là giao điểm của $BD$ và $CE$.

Vì $BD \perp AC;\ CE \perp AB$ nên $\widehat{ABD} = 90^\circ - \widehat{BAC} = \widehat{ACE}$.

Do đó $\triangle ABD \sim \triangle ACE$, suy ra $\dfrac{BD}{CE} = \dfrac{AD}{AE}$. (1)

Vì $\widehat{BDC} = \widehat{BEC} = 90^\circ$ nên tứ giác $BCDE$ nội tiếp.

Do đó $\widehat{ADI} = \widehat{ADE} = \widehat{ABC} = \widehat{AMC}$; $\widehat{AEI} = \widehat{AED} = \widehat{ACB} = \widehat{AMB}$.

Suy ra $\triangle ADI \sim \triangle AMC$; $\triangle AEI \sim \triangle AMB$.

Từ đó, chú ý rằng $MB = NB;\ MC = NC$, suy ra:

$$\frac{AD}{AE} = \frac{AD}{ID} \cdot \frac{IE}{AE} = \frac{AM}{CM} \cdot \frac{BM}{AM} = \frac{BM}{CM} = \frac{BN}{CN}. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra $\dfrac{BD}{CE} = \dfrac{BN}{CN}$. (3)

Ta có $\widehat{BNC} = \widehat{BMC} = 180^\circ - \widehat{BAC} = \widehat{DHE} = \widehat{BHC}$.

Do đó tứ giác $BCNH$ nội tiếp. Suy ra $\widehat{DBN} = \widehat{HBN} = \widehat{HCN} = \widehat{ECN}$. (4)

Từ $(3)$ và $(4)$ suy ra $\triangle NBD \sim \triangle NCE$.

Do đó $\widehat{BNC} = \widehat{ENC} - \widehat{ENB} = \widehat{DNB} - \widehat{ENB} = \widehat{DNE}$.

**Nhận xét** *(Nguyễn Minh Hà)*: Nhiều bạn đến từ Phú Thọ, Vĩnh Phúc, Nghệ An, Quảng Ngãi và Đà Nẵng có lời giải tốt được tuyên dương.

---

*Danh sách được thưởng kì này — Thi giải toán qua thư (tr. 15):* 12 bạn học sinh tiêu biểu đến từ Hà Tĩnh, Vĩnh Phúc, Nghệ An, Phú Yên, Bà Rịa – Vũng Tàu, Hải Dương, Quảng Ngãi, Đà Nẵng, Hà Nội, Phú Thọ và Bắc Ninh nhận phần thưởng của Tòa soạn và quà tặng khóa học trực tuyến trên `hocmai.vn` (theo thông báo hợp tác từ số tháng 9/2015, tr. 14).
