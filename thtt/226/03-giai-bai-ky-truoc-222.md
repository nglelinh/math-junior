---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/222 – Bài T10/222 và L1/222 – L2/222)"
slug: "03-giai-bai-ky-truoc-222"
section: "Giải bài kì trước"
author: "Đặng Hùng Thắng, Tổ Nguyên, Đặng Viễn, Vũ Kim Thủy, Nguyễn Văn Mậu, Nguyễn Khắc Minh, Nguyễn Đăng Phát, Mai Anh"
issue: 226
month: "04"
year: 1996
magazine_pages: "3–9"
pages: "3–9"
lang: vi
permalink: /thtt/226/03-giai-bai-ky-truoc-222/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/226/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 226">
</figure>

## Bài T1/222
**Đề bài.** Chứng minh rằng $9n^3 + 9n^2 + 3n - 16$ không chia hết cho $343$ với mọi $n \in \mathbb{Z}$.

**Lời giải** *(theo Đỗ Thị Hoa, 7T Bỉm Sơn, Thanh Hóa).*
Giả sử $A = 9n^3 + 9n^2 + 3n - 16 \vdots 343 = 7^3$. Khi đó:
$$3A = 27n^3 + 27n^2 + 9n - 48 = (3n + 1)^3 - 49 \vdots 7^3.$$

Suy ra $(3n + 1)^3 \vdots 7$, dẫn đến $(3n + 1) \vdots 7$ nên $(3n + 1)^3 \vdots 7^3$. Từ đó kéo theo $49 \vdots 7^3$, vô lí. Vậy $A \not\vdots 7^3$.

*Nhận xét (Đặng Hùng Thắng):* Nhiều bạn gửi lời giải đúng và gọn, tiêu biểu: Đinh Cao Cường (Quảng Bình), Nguyễn Minh Quân (Quảng Ngãi), Phạm Ngọc Hưng (Nam Định), Trần Thành Sơn (Ninh Bình), Phạm Hoàng Anh (Hà Tây), Cao Thị Ly (Thái Bình).

---

## Bài T2/222
**Đề bài.** Cho $a, b, c$ là ba số hữu tỉ thỏa mãn:
$$\begin{cases} abc = 1 \\ \dfrac{a}{b^2} + \dfrac{b}{c^2} + \dfrac{c}{a^2} = \dfrac{b^2}{a} + \dfrac{c^2}{b} + \dfrac{a^2}{c}. \end{cases}$$

Chứng minh rằng ít nhất một trong ba số $a, b, c$ là bình phương của một số hữu tỉ.

**Cách 1** *(theo Lê Lâm, 9T chuyên Phú Thọ, Vĩnh Phú).*
Đặt $x = \dfrac{a}{b^2}$, $y = \dfrac{b}{c^2}$, $z = \dfrac{c}{a^2}$. Hệ điều kiện trở thành:
$$\begin{cases} xyz = 1 \\ x + y + z = \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = xy + yz + zx. \end{cases}$$

Do đó:
$$(x - 1)(y - 1)(z - 1) = xyz - (xy + yz + zx) + (x + y + z) - 1 = 0.$$

Vậy có ít nhất một trong ba số $x, y, z$ bằng $1$; chẳng hạn $x = 1 \Rightarrow a = b^2$.

**Cách 2** *(theo Nguyễn Hoàng Chương, 8T NK Thái Nguyên, Bắc Thái).*
Quy đồng và dùng $a^2b^2c^2 = abc = 1$:
$$a^3c^2 + b^3a^2 + c^3b^2 = b^3c + c^3a + a^3b$$
$$\iff (a^2b^2c^2 - a^3c^2) - (b^3a^2 - a^3b) - (c^3b^2 - c^3a) + (b^3c - abc) = 0$$
$$\iff (b^2 - a)\left[(a^2c^2 - ba^2) - (c^3 - bc)\right] = 0 \iff (b^2 - a)(c^2 - b)(a^2 - c) = 0.$$

Suy ra ít nhất một trong ba số $a, b, c$ là bình phương của một số hữu tỉ.

*Nhận xét (Tổ Nguyên):* Rất nhiều bạn trên cả nước có lời giải tốt, tiêu biểu: Nguyễn Văn Mạnh (Bắc Thái), Đặng Thu Hương (Vĩnh Phú), Phạm Hoàng Anh (Hà Tây), Nguyễn Hoàng Lam (Hà Nội), Tạ Thành Định (Hải Phòng), Phạm Ngọc Hưng (Nam Hà), Trịnh Huy Minh (Thanh Hóa), Võ Minh Giáp (Nghệ An), Lê Trung Kiên (Thừa Thiên – Huế), Nguyễn Minh Quân (Quảng Ngãi), Trần Tuấn Anh (Khánh Hòa)...

---

## Bài T3/222
**Đề bài.** Tìm hệ thức giữa $a$ và $b$ là điều kiện cần và đủ để hệ bất phương trình sau có nghiệm:
$$\begin{cases} 3x^2 - 4xy + y^2 \le a^2 \qquad (1) \\ x^2 + xy - 4y^2 \ge b \qquad (2) \end{cases}$$
*(Ghi chú: trong bản in số 226 dòng (2) bị in nhầm dấu thành $x^2 - xy + 4y^2 \ge b$).*

**Lời giải.**
- *Điều kiện cần:* Nhân (2) với $-2$ rồi cộng vế theo vế với (1):
$$x^2 - 6xy + 9y^2 \le a^2 - 2b \iff 0 \le (x - 3y)^2 \le a^2 - 2b \implies a^2 \ge 2b. \tag{3}$$
- *Điều kiện đủ:* Khi $a^2 \ge 2b$, chọn $x = \dfrac{3a}{4}$ và $y = \dfrac{a}{4}$, thay trực tiếp vào (1) và (2) thấy đều thỏa mãn.

Vậy điều kiện cần và đủ là $a^2 \ge 2b$.

*Nhận xét (Đặng Viễn):* Các bạn đều giải đúng; lời giải tốt gồm Vũ Trù (Hải Hưng), Trần Thị Bích Liên (Quảng Ngãi), Nguyễn Như Chuẩn (Hà Bắc), Phan Đức Phong (Quảng Trị), Phạm Hoàng Anh (Hà Tây).

---

## Bài T4/222
**Đề bài.** Cho tam giác $ABC$ và điểm $M$ nằm bên trong. Các tia $AM, BM, CM$ cắt $BC, CA, AB$ lần lượt tại $I, J, K$. Đường thẳng qua $M$ song song với $BC$ cắt $IK, IJ$ tại $E, F$. Chứng minh $ME = MF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/226/figures/fig-03-t4-222.svg' | relative_url }}" alt="Hình vẽ minh họa lời giải Bài T4/222">
  <figcaption>Hình vẽ Bài T4/222 — Đường thẳng qua M song song với BC cắt AB, IK, IJ, AC tại P, E, F, Q</figcaption>
</figure>

**Lời giải.** Gọi $P, Q$ là giao điểm của đường thẳng qua $M$ song song với $BC$ với $AB, AC$. Theo định lí Ta-lét:
$$\frac{MP}{MQ} = \frac{IB}{IC}, \qquad \frac{ME}{MP} = \frac{CI}{CB}, \qquad \frac{MQ}{MF} = \frac{BC}{BI}.$$

Nhân ba đẳng thức trên theo vế:
$$\frac{MP}{MQ} \cdot \frac{ME}{MP} \cdot \frac{MQ}{MF} = \frac{IB}{IC} \cdot \frac{CI}{CB} \cdot \frac{BC}{BI} = 1 \implies \frac{ME}{MF} = 1 \implies ME = MF.$$

*Nhận xét (Vũ Kim Thủy):* Đông đảo học sinh THCS trên cả nước giải tốt bài này (Bùi Triệu Giang – Cần Thơ, Phạm Minh Hùng – TP HCM, Trần Anh Tùng – Bà Rịa – Vũng Tàu, Lê Trung Kiên – Huế, Mai Ngọc Kha – Nam Hà, Nguyễn Hoàng Lam – Hà Nội, Nguyễn Văn Mạnh – Bắc Thái...).

---

## Bài T5/222
**Đề bài.** Cho nửa đường tròn tâm $O$ đường kính $AB$ và điểm $M$ di động trên nửa đường tròn. Gọi $N$ là giao điểm của tia $BM$ với tiếp tuyến $Ax$; $P$ là giao điểm thứ hai của nửa đường tròn với đường vuông góc từ $M$ đến $Ax$; $Q$ là chân đường vuông góc hạ từ $M$ xuống $AB$. Xác định vị trí điểm $M$ để $N, P, Q$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/226/figures/fig-03-t5-222.svg' | relative_url }}" alt="Hình vẽ minh họa lời giải Bài T5/222">
  <figcaption>Hình vẽ Bài T5/222 — Vị trí điểm M sao cho N, P, Q thẳng hàng</figcaption>
</figure>

**Lời giải.** Gọi $R, S$ lần lượt là chân đường vuông góc từ $P$ xuống $Ax, AB$; khi đó $M, P, R$ thẳng hàng và $MR \parallel AB$. Gọi $I$ là trung điểm $MP$, hình thang cân $APMB$ đối xứng qua $IO$, kéo theo $MQ$ và $PS$ cũng đối xứng qua $IO$.

Đặt $y = QB$ và $r = OB$ ($0 < y < r$). Theo tính đối xứng: $MP = QS = 2OQ = 2(r - y)$, $AQ = 2r - y$, $PR = SA = QB = y$. Nếu $N, P, Q$ thẳng hàng thì theo định lí Ta-lét với $MR \parallel AB$:
$$\frac{PM}{QB} = \frac{PR}{QA} \quad \left(= \frac{NP}{NQ}\right) \iff \frac{2(r - y)}{y} = \frac{y}{2r - y} \iff y^2 - 6ry + 4r^2 = 0.$$

Giải ra $y_{1,2} = 3r \pm r\sqrt{5}$. Do $0 < y < r$ nên $y = r(3 - \sqrt{5})$. Do tương ứng duy nhất giữa $Q$ và $M$, chiều đảo cũng đúng.

**Kết luận:** $M$ là giao điểm của nửa đường tròn với đường vuông góc với $AB$ tại điểm $Q \in AB$ sao cho $QB = OB(3 - \sqrt{5})$, hay $AQ = OA(\sqrt{5} - 1)$.

*Nhận xét (Đặng Viễn):* Nhiều bạn tính nhầm. Lời giải tốt gồm Mai Ngọc Kha (Nam Định), Trịnh Huy Minh (Thanh Hóa), Trịnh Bảo Trung (Hà Nội).

---

## Bài T6/222
**Đề bài.** Cho hàm số $f(x) = \cos 2x + a\cos x + b\sin x$. Tìm $a, b$ sao cho $f(x) \ge -1$ với mọi $x \in \mathbb{R}$.

**Lời giải.**
- Với $a = b = 0$: $f(x) = \cos 2x \ge -1$ với mọi $x$ (thỏa mãn).
- Với $a^2 + b^2 > 0$:
  - Nếu $b < 0$: $f\!\left(\dfrac{\pi}{2}\right) = -1 + b < -1$ (loại).
  - Nếu $b > 0$: $f\!\left(-\dfrac{\pi}{2}\right) = -1 - b < -1$ (loại).
  - Nếu $b = 0, a \ne 0$: chọn số $m > 2$ sao cho $\dfrac{|a|}{m} < 1$, khi đó tồn tại $x_0$ với $\cos x_0 = -\dfrac{a}{m}$. Ta có:
$$f(x_0) = -1 + 2\cos^2 x_0 + a\cos x_0 = -1 + \frac{2a^2}{m^2} - \frac{a^2}{m} = -1 + \frac{a^2}{m^2}(2 - m) < -1 \quad (\text{loại}).$$

Vậy $(a, b) = (0, 0)$.

*Nhận xét (Nguyễn Văn Mậu):* Đa số bạn giải theo cách trên, một số bạn dùng tính liên tục của hàm số. Rất đông bạn ở Nam Hà, Vĩnh Long, Hà Nội, Quảng Ngãi, TP HCM, Thanh Hóa, Nghệ An... có lời giải tốt.

---

## Bài T7/222
**Đề bài.** Giải hệ phương trình:
$$\begin{cases} x - 3z^2x - 3z + z^3 = 0 \\ y - 3x^2y - 3x + x^3 = 0 \\ z - 3y^2z - 3y + y^3 = 0. \end{cases}$$

**Lời giải.** Viết lại hệ dưới dạng:
$$\begin{cases} x(1 - 3z^2) = 3z - z^3 \\ y(1 - 3x^2) = 3x - x^3 \\ z(1 - 3y^2) = 3y - y^3. \end{cases} \tag{I}$$

Dễ thấy nếu $(x, y, z)$ là nghiệm thì $x, y, z \ne \pm\dfrac{1}{\sqrt{3}}$, nên:
$$\text{(I)} \iff \begin{cases} x = \dfrac{3z - z^3}{1 - 3z^2} \\ y = \dfrac{3x - x^3}{1 - 3x^2} \\ z = \dfrac{3y - y^3}{1 - 3y^2}. \end{cases} \tag{II}$$

Đặt $x = \tan\alpha$ với $\alpha \in \left(-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right)$ và $\tan\alpha, \tan 3\alpha, \tan 9\alpha \ne \pm\dfrac{1}{\sqrt{3}}$. Từ (II) lần lượt rút ra $y = \tan 3\alpha$, $z = \tan 9\alpha$ và $x = \tan 27\alpha$. Do đó điều kiện nghiệm quy về:
$$\tan 27\alpha = \tan\alpha \iff 26\alpha = k\pi \iff \alpha = \frac{k\pi}{26} \quad (k \in \mathbb{Z}).$$

Kết hợp với $\alpha \in \left(-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right)$ suy ra $k \in \{0, \pm 1, \dots, \pm 12\}$, và cả $25$ giá trị này đều thỏa điều kiện $\tan\alpha, \tan 3\alpha, \tan 9\alpha \ne \pm\dfrac{1}{\sqrt{3}}$.

Vậy hệ có đúng $25$ nghiệm:
$$\left(x = \tan\frac{k\pi}{26},\; y = \tan\frac{3k\pi}{26},\; z = \tan\frac{9k\pi}{26}\right), \quad k = 0, \pm 1, \dots, \pm 12.$$

*Nhận xét (Nguyễn Khắc Minh):* Trong $107$ bài gửi về có $54$ bài sai do hiểu nhầm tính đơn điệu trên hai khoảng rời nhau hoặc suy đoán sai rằng hệ bậc $3$ chỉ có tối đa $3$ nghiệm; một số bạn khác quên điều kiện loại nghiệm ngoại lai của $\alpha$.

---

## Bài T8/222
**Đề bài.** Cho bốn số $a, b, c, d$ thỏa mãn $abcd = 1$ và $a + b + c + d = \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} + \dfrac{1}{d}$. Chứng minh bốn số có thể chia thành hai cặp, mỗi cặp có tích bằng $1$.

**Cách 1** *(theo Nguyễn Hoàng Lam, 8A1 Chu Văn An, Hà Nội).*
Thay $\dfrac{1}{a} = bcd, \dots$ ta có:
$$a + b + c + d = bcd + cda + dab + abc \iff (1 - bc)(a + d) = (ad - 1)(b + c)$$
$$\implies (1 - bc)\frac{a + d}{ad} = \left(1 - \frac{1}{ad}\right)(b + c) = (1 - bc)(b + c).$$

- Nếu $bc = 1 \Rightarrow ad = 1$ (đpcm).
- Nếu $bc \ne 1 \Rightarrow \dfrac{a + d}{ad} = b + c = \dfrac{1}{acd} + \dfrac{1}{abd} \iff \dfrac{bd - 1}{abd} = \dfrac{1}{d}(bd - 1)$.
  - Nếu $bd = 1 \Rightarrow ac = 1$;
  - Nếu $bd \ne 1 \Rightarrow ab = 1 \Rightarrow cd = 1$.

**Cách 2** *(theo Đặng Thanh Hà, 12A ĐHSP Hà Nội và Vũ Đức Sơn, 12T Lương Văn Tụy, Ninh Bình).*
Đặt $S_1 = \sum a$, $S_2 = \sum ab$, $S_3 = \sum abc$, $S_4 = abcd = 1$. Theo định lí Vi-ét, $a, b, c, d$ là $4$ nghiệm của phương trình:
$$x^4 - S_1x^3 + S_2x^2 - S_3x + 1 = 0. \tag{1}$$

Từ giả thiết suy ra $S_1 = S_3$, nên (1) là phương trình đối xứng: nếu $x_0$ là nghiệm thì $\dfrac{1}{x_0}$ cũng là nghiệm. Do đó $4$ nghiệm chia thành hai cặp có tích bằng $1$.

*Nhận xét (Đặng Hùng Thắng):* Cách 2 cho thấy bản chất đại số của bài toán và cho phép tổng quát hóa cho $6$ số $x_1, \dots, x_6$ có tích bằng $1$ với $\sum_{i=1}^6 x_i = \sum_{i=1}^6 \dfrac{1}{x_i}$ và $\sum_{1 \le i < j \le 6} x_ix_j = \sum_{1 \le i < j \le 6} \dfrac{1}{x_ix_j}$: khi đó $6$ số chia thành $3$ cặp có tích bằng $1$.

---

## Bài T9/222
**Đề bài.** Đường tròn $(I)$ nội tiếp tam giác $ABC$ tiếp xúc cạnh $BC$ tại $D$. Gọi $J, K$ lần lượt là trung điểm $BC$ và $AD$. Chứng minh đường thẳng $JK$ đi qua $I$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/226/figures/fig-03-t9-222.svg' | relative_url }}" alt="Hình vẽ minh họa lời giải Bài T9/222">
  <figcaption>Hình vẽ Bài T9/222 — Đường trung bình JK của tam giác ADE đi qua tâm nội tiếp I</figcaption>
</figure>

**Lời giải 1** *(theo Nguyễn Trọng Kiên – Nam Hà, Nguyễn Kim Tuyến – Việt Trì, Nguyễn Nguyên Ngọc – Hà Nội, Nguyễn Viết Cường – TP HCM...).*
Đặt $BC = a, CA = b, AB = c$, nửa chu vi $p = \dfrac{a+b+c}{2}$, ta có $BD = p - b$. Gọi $E$ là điểm đối xứng của $D$ qua $J$, suy ra $CE = p - b$, tức $E$ là tiếp điểm trên $BC$ của đường tròn bàng tiếp $(I_a, r_a)$ góc $A$.

Kẻ tiếp tuyến $B'C' \parallel BC$ của $(I)$, tiếp xúc tại điểm xuyên tâm đối $E'$ của $D$ trên $(I)$. Khi đó $(I)$ là đường tròn bàng tiếp góc $A$ của tam giác $AB'C'$. Phép vị tự tâm $A$ tỉ số $k = \dfrac{AB}{AB'}$ biến $(I)$ thành $(I_a)$, nên biến $E'$ thành $E$; suy ra $A, E', E$ thẳng hàng.

Đường trung bình $JK$ của tam giác $ADE$ song song với $AE$ và đi qua trung điểm $I$ của $DE'$, vậy $I, J, K$ thẳng hàng.

**Lời giải 2** *(phương pháp véctơ, theo Lưu Trung Kiên, Nguyễn Việt Dũng, Đặng Thành Trung, Đoàn Mạnh Hà, Đặng Hữu Thọ, Đặng Thanh Hải, Nguyễn Vũ Hưng...).*
Vì $BD = p - b$ và $DC = p - c$ nên $(p - c)\overrightarrow{DB} + (p - b)\overrightarrow{DC} = \overrightarrow{0}$, suy ra:
$$a\overrightarrow{ID} = (p - c)\overrightarrow{IB} + (p - b)\overrightarrow{IC}. \tag{1}$$

Do $K, J$ là trung điểm $AD, BC$:
$$2a\overrightarrow{IK} = a\overrightarrow{IA} + (p - c)\overrightarrow{IB} + (p - b)\overrightarrow{IC}, \qquad 2(p - a)\overrightarrow{IJ} = (p - a)\overrightarrow{IB} + (p - a)\overrightarrow{IC}.$$

Cộng hai đẳng thức trên và dùng hệ thức quen thuộc của tâm nội tiếp $a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \overrightarrow{0}$, thu được:
$$a\overrightarrow{IK} + (p - a)\overrightarrow{IJ} = \overrightarrow{0}.$$

Vậy $I, J, K$ thẳng hàng.

*Nhận xét (Nguyễn Đăng Phát):* Rất đông bạn tham gia, kể cả học sinh lớp 8–9 THCS; phương pháp véctơ còn ít bạn trình bày thật gọn.

---

## Bài T10/222
**Đề bài.** Cho điểm $O$ nằm trong tứ diện $ABCD$. Gọi $A_1, B_1, C_1, D_1$ là hình chiếu của $O$ lên các mặt $(BCD)$, $(CDA)$, $(DAB)$, $(ABC)$ thỏa mãn:
$$\overrightarrow{OA_1} + \overrightarrow{OB_1} + \overrightarrow{OC_1} + \overrightarrow{OD_1} = \overrightarrow{0}. \tag{*}$$

Chứng minh rằng $OA_1 + OB_1 + OC_1 + OD_1 \le 4r$ $(**)$, với $r$ là bán kính mặt cầu nội tiếp tứ diện.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/226/figures/fig-03-t10-222.svg' | relative_url }}" alt="Hình vẽ minh họa lời giải Bài T10/222">
  <figcaption>Hình vẽ Bài T10/222 — Mặt cầu nội tiếp (I, r) và hình chiếu A₁ của điểm O lên mặt (BCD)</figcaption>
</figure>

**Lời giải 1** *(theo Nguyễn Sỹ Phong, 10A chuyên toán ĐHSP Hà Nội).*
Gọi $A_0, B_0, C_0, D_0$ là tiếp điểm của mặt cầu nội tiếp $(I, r)$ với các mặt tứ diện. Vì $\overrightarrow{OA_1} \uparrow\uparrow \overrightarrow{IA_0}$, ta có:
$$\overrightarrow{OA_1} \cdot \overrightarrow{OI} = \overrightarrow{OA_1} \cdot \left(\overrightarrow{OA_1} + \overrightarrow{A_1A_0} + \overrightarrow{A_0I}\right) = OA_1^2 - rOA_1.$$

Cộng bốn đẳng thức tương tự và dùng $(*)$:
$$OA_1^2 + OB_1^2 + OC_1^2 + OD_1^2 = r(OA_1 + OB_1 + OC_1 + OD_1). \tag{1}$$

Áp dụng bất đẳng thức Bunhiacốpski:
$$4\left(OA_1^2 + OB_1^2 + OC_1^2 + OD_1^2\right) \ge (OA_1 + OB_1 + OC_1 + OD_1)^2. \tag{2}$$

Từ (1) và (2) suy ra $OA_1 + OB_1 + OC_1 + OD_1 \le 4r$. Dấu bằng xảy ra khi và chỉ khi $O \equiv I$ và $\overrightarrow{IA_0} + \overrightarrow{IB_0} + \overrightarrow{IC_0} + \overrightarrow{ID_0} = \overrightarrow{0}$. Kết hợp với định lí "con nhím" $S_1\overrightarrow{IA_0} + S_2\overrightarrow{IB_0} + S_3\overrightarrow{IC_0} + S_4\overrightarrow{ID_0} = \overrightarrow{0}$, điều kiện đẳng thức tương đương $S_1 = S_2 = S_3 = S_4$, tức $ABCD$ là tứ diện gần đều.

**Lời giải 2.** Gọi $\overrightarrow{e_1}, \overrightarrow{e_2}, \overrightarrow{e_3}, \overrightarrow{e_4}$ là các véctơ đơn vị pháp tuyến ngoài của bốn mặt có diện tích $S_1, S_2, S_3, S_4$. So sánh $(*)$: $\sum OA_1\overrightarrow{e_1} = \overrightarrow{0}$ với định lí "con nhím" $\sum S_1\overrightarrow{e_1} = \overrightarrow{0}$, suy ra:
$$\frac{OA_1}{S_1} = \frac{OB_1}{S_2} = \frac{OC_1}{S_3} = \frac{OD_1}{S_4} = \frac{OA_1 + OB_1 + OC_1 + OD_1}{S_{\text{tp}}},$$
với $S_{\text{tp}} = \sum S_i = \dfrac{3V}{r}$. Dùng tính chất dãy tỉ số bằng nhau và bất đẳng thức Bunhiacốpski:
$$\frac{OA_1 + OB_1 + OC_1 + OD_1}{S_{\text{tp}}} = \frac{3V}{S_1^2 + S_2^2 + S_3^2 + S_4^2} \le \frac{12V}{S_{\text{tp}}^2} = \frac{4r}{S_{\text{tp}}} \implies OA_1 + OB_1 + OC_1 + OD_1 \le 4r.$$

*Nhận xét (Nguyễn Đăng Phát):* Bạn Nguyễn Nhật Nam (Vũng Tàu) chứng minh trực tiếp dãy tỉ số không dùng định lí "con nhím" bằng phép chiếu vuông góc lên cạnh $CD$; bạn Nguyễn Khánh Quỳnh (Nghệ An) mở rộng đúng cho khối $n$-diện lồi ngoại tiếp mặt cầu (số $4$ thay bằng $n$). Một số bạn nhầm điều kiện dấu bằng là tứ diện đều thay vì tứ diện gần đều.

---

## Bài L1/222
**Đề bài.** Cho đoạn mạch xoay chiều như hình vẽ với $R = 60\,\Omega$, hai cuộn dây thuần cảm cùng độ tự cảm $L$, hai tụ cùng điện dung $C$. Khi khóa $K$ ở vị trí (1) và (2), dòng điện qua $K$ lần lượt là:
$$i_1 = \sqrt{2}\sin\!\left(100\pi t - \frac{\pi}{12}\right)\text{ (A)}, \qquad i_2 = \sqrt{2}\sin\!\left(100\pi t + \frac{7\pi}{12}\right)\text{ (A)}.$$

Viết biểu thức dòng điện $i_3$ qua $R$ khi $K$ ở vị trí (3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/226/figures/fig-03-l1-222-mach.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L1/222">
  <figcaption>Sơ đồ mạch điện Bài L1/222</figcaption>
</figure>

**Hướng dẫn giải.**
- Khi $K$ ở (1): $I_1 = \dfrac{U}{\sqrt{R^2 + Z_L^2}} = 1\text{ A}$, $i_1$ trễ pha hơn $u_{MN}$ góc $\alpha_1$ với $\tan\alpha_1 = \dfrac{Z_L}{R}$.
- Khi $K$ ở (2): $I_2 = \dfrac{U}{\sqrt{R^2 + Z_C^2}} = 1\text{ A}$, $i_2$ sớm pha hơn $u_{MN}$ góc $\alpha_2$ với $\tan\alpha_2 = \dfrac{Z_C}{R}$.

Vì $I_1 = I_2$ nên $Z_L = Z_C$ và $\alpha_1 = \alpha_2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/226/figures/fig-03-l1-222-gian-do.svg' | relative_url }}" alt="Giản đồ véctơ Bài L1/222">
  <figcaption>Giản đồ véctơ biểu diễn độ lệch pha giữa dòng điện và điện áp</figcaption>
</figure>

Độ lệch pha giữa $i_1$ và $i_2$ là $\Delta\varphi = \alpha_1 + \alpha_2 = 2\alpha_1 = \dfrac{2\pi}{3} \Rightarrow \alpha_1 = \dfrac{\pi}{3}$. Từ đó:
$$Z_L = R\tan\alpha_1 = 60\sqrt{3}\,\Omega, \qquad U_{MN} = I_1\sqrt{R^2 + Z_L^2} = 120\text{ V}.$$

Do $u_{MN}$ sớm pha hơn $i_1$ góc $\dfrac{\pi}{3}$ nên $u_{MN} = 120\sqrt{2}\sin\!\left(100\pi t + \dfrac{\pi}{4}\right)\text{ (V)}$.

Khi $K$ ở (3), do $Z_L = Z_C$ nên mạch có cộng hưởng: $I_3 = \dfrac{U_{MN}}{R} = 2\text{ A}$ và $i_3$ cùng pha với $u_{MN}$. Vậy:
$$i_3 = 2\sqrt{2}\sin\!\left(100\pi t + \frac{\pi}{4}\right)\text{ (A)}.$$

*Nhận xét (Mai Anh):* Các em có lời giải tốt: Phùng Duy Hưng, Nguyễn Duy Kiệt, Nguyễn Vũ Hưng, Lê Trí, Thới Thanh Tuấn, Can Ngọc Tuấn, Lê Đình Bảo Khoa, Phan Anh Chuyên, Vũ Công Phương, Vũ Phương Minh, Nguyễn Văn Thuấn, Phạm Minh Hoàng, Trương Phú Thiên.

---

## Bài L2/222
**Đề bài.** Một con lắc đơn được kéo lệch góc $\varphi \le \dfrac{\pi}{2}$ rồi thả nhẹ ($v_0 = 0$). Xác định các vị trí của con lắc mà tại đó gia tốc vật nặng đạt giá trị nhỏ nhất, lớn nhất.

**Hướng dẫn giải.** Gọi $\alpha$ là góc lệch của dây so với phương thẳng đứng. Chọn trục $Oy$ dọc dây treo và $Ox$ theo tiếp tuyến hướng về vị trí cân bằng. Từ định luật II Niutơn và bảo toàn cơ năng, ta có $a_x = g\sin\alpha$ và $a_y = \dfrac{v^2}{l} = 2g(\cos\alpha - \cos\varphi)$, suy ra độ lớn gia tốc:
$$a = g\sqrt{3\cos^2\alpha - 8\cos\varphi\cos\alpha + 4\cos^2\varphi + 1}.$$

Khảo sát hàm bậc hai $u = f(\cos\alpha) = 3\cos^2\alpha - 8\cos\varphi\cos\alpha$ trên đoạn $[\cos\varphi, 1]$:
- **Gia tốc nhỏ nhất:**
  - Nếu $\varphi \ge \arccos\dfrac{3}{4}$ ($\approx 0{,}723\text{ rad}$): đạt tại góc lệch $\alpha_1 = \arccos\!\left(\dfrac{4}{3}\cos\varphi\right)$.
  - Nếu $\varphi < \arccos\dfrac{3}{4}$: đạt tại vị trí cân bằng ($\alpha = 0$).
- **Gia tốc lớn nhất:**
  - Nếu $\varphi > \arccos(0{,}6)$: đạt tại vị trí cân bằng ($\alpha = 0$).
  - Nếu $\varphi < \arccos(0{,}6)$: đạt tại hai vị trí biên ($\alpha = \pm\varphi$).
  - Nếu $\cos\varphi = 0{,}6$: gia tốc tại vị trí biên và vị trí cân bằng bằng nhau và cùng đạt cực đại.

*Nhận xét (Mai Anh):* Em Phạm Minh Hoàng (12A1, PTTH Kim Liên, Hà Nội) có lời giải khá tốt.
