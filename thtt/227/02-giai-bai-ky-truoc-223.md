---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/223 – Bài T10/223 và L1/223 – L2/223)"
slug: "02-giai-bai-ky-truoc-223"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 227
month: "05"
year: 1996
magazine_pages: "2–7"
pages: "2–7"
lang: vi
permalink: /thtt/227/02-giai-bai-ky-truoc-223/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/227/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 227">
</figure>

## Bài T1/223

Giải phương trình nghiệm nguyên:
$$x^4 - y^4 + z^4 + 2x^2z^2 + 3x^2 + 4z^2 + 1 = 0.$$

**Lời giải** *(Trần Tất Đạt, $8A_1$, Chu Văn An, Hà Nội)*:

Viết lại phương trình dưới dạng:
$$y^4 = x^4 + z^4 + 2x^2z^2 + 3x^2 + 4z^2 + 1$$
$$\Leftrightarrow y^4 = (x^2 + z^2 + 1)^2 + x^2 + 2z^2 \tag{1}$$
$$\Leftrightarrow y^4 = (x^2 + z^2 + 2)^2 - (x^2 + 3). \tag{2}$$

Nhưng ta có $x^2 + 2z^2 \ge 0$ và $x^2 + 3 > 0$, $\forall x, z \in \mathbb{Z}$.

Từ $(1)$ và $(2)$ ta có:
$$(x^2 + z^2 + 1)^2 \le y^4 < (x^2 + z^2 + 2)^2.$$

Từ đó suy ra $(x^2 + z^2 + 1)^2 = y^4$.

Kết hợp với $(1)$ ta có $x^2 + 2z^2 = 0$ hay $x = z = 0$. Từ đó có $y = \pm 1$.

Vậy nghiệm nguyên $(x, y, z)$ của phương trình là: $(0; 1; 0)$, $(0; -1; 0)$.

**Nhận xét:** Các lời giải gửi đến đều đúng. Nhiều bạn trên cả nước có lời giải tốt như Hoàng Phương Đông (Lào Cai), Vũ Tuấn Anh (Bắc Thái), Phạm Hải Trung (Hà Bắc), Trần Kỳ An (Hà Nội), Cao Xuân Hòa (Hải Phòng), Đoàn Phương (Nam Hà), Lê Thị Tâm (Nghệ An), Trương Thành Công (Quảng Trị), Phạm Minh Hùng (TP Hồ Chí Minh), Lương Thế Nhân (Bạc Liêu), ...

*Tố Nguyên*

---

## Bài T2/223

Chứng minh rằng nếu cho trước số nguyên tố $p$ với $p > 5$ thì có một số tự nhiên $r$ không đổi với $2 \le r \le p - 2$ sao cho trong tập hợp các số dạng $\underbrace{11\ldots 1}_{n} + r$ ($n = 1, 2, \ldots$) không có số nào chia hết cho $p$.

**Lời giải:**

Ta có:
$$\underbrace{1\ldots 1}_{n} + r = \frac{10^n - 1}{9} + r = \frac{10^n + 9r - 1}{9}.$$

Thành thử chỉ cần chứng minh $10^n + 9r - 1 \not\vdots p$, $\forall n$.

Ta hãy chứng minh rằng tồn tại $r$ với $2 \le r \le p - 2$ sao cho $9r - 1 \vdots p$, hay $9r \equiv 1 \pmod{p}$.

Thật vậy, xét $p$ số $\{9e\}_{e=1}^{p}$. Dễ thấy rằng khi chia cho $p$ chúng cho những số dư khác nhau vì $(9, p) = 1$. Thành thử $\exists r$ ($1 \le r \le p$) sao cho $9r \equiv 1 \pmod{p}$. Rõ ràng $r \ne 1, p - 1$ (và $r \ne p$). Vậy $2 \le r \le p - 2$. Với số $r$ đó, $10^n + 9r - 1$ không chia hết cho $p$ vì $10^n \not\vdots p$.

**Nhận xét:** Hai bạn cho lời giải đúng là: Lê Thị Tâm (9A Hưng Dũng, Vinh, Nghệ An) và Đoàn Phương (8T Trần Đăng Ninh, Nam Hà).

*Đặng Hùng Thắng*

---

## Bài T3/223

Chứng minh bất đẳng thức:
$$1{,}71 < 1 + \frac{1}{2!} + \frac{1}{3!} + \cdots + \frac{1}{n!} < 1{,}72.$$

**Lời giải:**

Trước hết với $n = 4$ thì biểu thức đó bằng $41 : 24$, bé hơn $1{,}71$, nên dấu bất đẳng thức thứ nhất chỉ có thể xảy ra khi $n \ge 5$. Với $n = 5$ thì biểu thức đó bằng $202 : 120$, lớn hơn $1{,}71$. Vậy cần nêu thêm giả thiết $n \ge 5$, và bất đẳng thức thứ nhất đã được chứng minh.

Bây giờ ta chứng minh bất đẳng thức còn lại. Hiển nhiên ta có:
$$\frac{1}{7!} + \frac{1}{8!} + \cdots + \frac{1}{n!} < \frac{6}{7!} + \frac{7}{8!} + \cdots + \frac{n-1}{n!}$$
$$= \frac{7}{7!} - \frac{1}{7!} + \frac{8}{8!} - \frac{1}{8!} + \cdots + \frac{n}{n!} - \frac{1}{n!}$$
$$= \frac{1}{6!} - \frac{1}{7!} + \frac{1}{7!} - \frac{1}{8!} + \cdots + \frac{1}{(n-1)!} - \frac{1}{n!} = \frac{1}{6!} - \frac{1}{n!} < \frac{1}{6!}.$$

Vậy:
$$1 + \frac{1}{2!} + \frac{1}{3!} + \cdots + \frac{1}{n!} < 1 + \frac{1}{2!} + \frac{1}{3!} + \frac{1}{4!} + \frac{1}{5!} + \frac{1}{6!} + \frac{1}{6!} = \frac{202}{120} + \frac{2}{6!} = \frac{204}{120} < 1{,}72.$$

Và bài toán đã được chứng minh.

**Nhận xét:** Có 55 bài giải, tất cả đều có bổ sung điều kiện $n \ge 5$ và đều giải đúng. Các lời giải tốt tiêu biểu gồm Trần Thanh Phú (Phú Yên), Nguyễn Lan Anh (Hà Nội), Nguyễn Văn Quang (Thanh Hóa), Cao Xuân Sinh (Thanh Hóa), Vũ Anh Tuấn (Bắc Thái), Nguyễn Anh Tài (Quảng Ngãi), Phạm Cao Huệ Linh (Hà Nội), Đặng Thế Hùng (Ninh Bình), Nguyễn Văn Trung (Nam Định), Nguyễn Viết Hoàng (Hà Tĩnh), ...

*Đặng Viễn*

---

## Bài T4/223

Cho tam giác $ABC$ nhọn. Gọi $I, O$ theo thứ tự là tâm các đường tròn nội tiếp, ngoại tiếp tam giác $ABC$. Tia $CI$ cắt đường tròn $(O)$ tại điểm thứ hai $K$ sao cho $IK = OK$. Hạ các đường cao $AD, BE$ và gọi $F$ là trung điểm của $AB$. Chứng minh tam giác $DEF$ đều.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/227/figures/fig-04-t4-223.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/223">
  <figcaption>Hình vẽ Bài T4/223</figcaption>
</figure>

**Lời giải:**

Do $CK$ là phân giác góc $ACB$ nên $K$ là điểm chính giữa cung $AKB$, suy ra $KA = KB$. Do $I$ là tâm đường tròn nội tiếp tam giác $ABC$ và $\widehat{KCB} = \widehat{KAB}$ (nội tiếp cùng chắn cung $KB$), nên từ tam giác $IAC$, ta có:
$$\widehat{AIK} = \widehat{IAC} + \widehat{ICA} = \widehat{IAB} + \widehat{KCB} = \widehat{IAB} + \widehat{KAB} = \widehat{IAK}.$$

Suy ra tam giác $KAI$ cân đỉnh $K$, hay $AK = IK = OK$, và ta có tam giác đều $OAK$ (vì $OA = OK = AK$), và $\widehat{AOK} = 60^\circ$. Vậy:
$$\widehat{ACB} = \frac{1}{2}\,\text{sđ}\,\overset{\frown}{AB} = \text{sđ}\,\overset{\frown}{AK} = \widehat{AOK} = 60^\circ.$$

Mặt khác, do $F$ là trung điểm của $AB$ nên từ các tam giác vuông $ADB, AEB$ ta có $FD = FA = FB = FE$, suy ra các tam giác $FDB, FEA$ cân đỉnh $F$ và:
$$\widehat{DFE} = 180^\circ - \widehat{DFB} - \widehat{EFA} = 180^\circ - (180^\circ - 2\widehat{ABC}) - (180^\circ - 2\widehat{BAC})$$
$$= 2(\widehat{ABC} + \widehat{BAC}) - 180^\circ = 2(180^\circ - 60^\circ) - 180^\circ = 60^\circ.$$

Hơn nữa, $FD = FE$, nên tam giác $DEF$ đều (đpcm).

**Nhận xét:** Các bạn có lời giải tốt tiêu biểu: Hoàng Anh Thư (Bình Định), Phạm Thu Hương (Hải Phòng), Phạm Minh Hùng (TP Hồ Chí Minh), Phạm Hải Trung (Hà Bắc), Nguyễn Minh Hoài (Hà Nội), Hoàng Thế Hùng (Ninh Bình), Phạm Cao Huệ Linh (Hà Nội), Ngô Kiên Cường (Quảng Ngãi), Nguyễn Văn Quang (Thanh Hóa), Nguyễn Hoàng Chương (Bắc Thái), ...

*Đặng Viễn*

---

## Bài T5/223

Cho đường tròn $(O)$, dây $BC$. Điểm $A$ chuyển động trên đường tròn. Gọi $M$ là trung điểm của $AC$, $H$ là chân đường vuông góc hạ từ $M$ xuống đường thẳng $AB$. Tìm quỹ tích điểm $H$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/227/figures/fig-05-t5-223.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T5/223">
  <figcaption>Hình vẽ Bài T5/223</figcaption>
</figure>

**Lời giải (tóm tắt):**

Do $OM \perp AC$, $O$ và $C$ cố định nên quỹ tích của $M$ là đường tròn đường kính $OC$. Gọi $I$ là tâm của đường tròn này, $D$ là giao điểm khác $C$ của đường tròn $(I)$ với $BC$, $DK$ là đường kính của đường tròn $(I)$. Do $(I)$ cố định và $D$ cố định nên $K$ cố định.

Vì $\widehat{DMK} = \widehat{DMH} = 1\text{v}$ *(bạn đọc tự chứng minh)* nên $H, M, K$ thẳng hàng.

Do $B$ và $K$ cố định, $\widehat{BHK} = 1\text{v}$ nên quỹ tích của $H$ là đường tròn có đường kính là $BK$.

**Nhận xét:** Nhiều bạn trên cả nước có lời giải tốt như Phạm Minh Hùng (TP Hồ Chí Minh), Hà Minh Ngọc (Đồng Nai), Mai Xuân Hiếu (Bình Định), Võ Chí Thành (Quảng Ngãi), Thành Dung (Quảng Nam – Đà Nẵng), Nguyễn Nhật Quang (Hà Tĩnh), Phạm Trung Thành (Nghệ An), Lê Đức Ninh (Thanh Hóa), Nguyễn Văn Trung (Nam Định), Vũ Ngọc Hải (Thái Bình), Trần Thị Việt Anh (Hải Phòng), Nguyễn Văn Hiếu (Hà Nội), Nguyễn Hoàng Dũng (Hà Nội), Phạm Trung Dũng (Hà Bắc), ...

*Vũ Kim Thủy*

---

## Bài T6/223

Cho bốn số $a, b, c, d$ và số tự nhiên $n$ thỏa mãn các đẳng thức sau:
$$a = a^n + b^n + c^n, \quad b = b^n + c^n + d^n, \quad c = d^n + a^n + c^n, \quad d = d^n + a^n + b^n.$$
*(Lưu ý: trong bản in dòng thứ 4 có lỗi in $c^n$ thay cho $b^n$, song bước trừ ở lời giải vẫn tương ứng đúng hệ $b - d = c^n - a^n$.)*

Chứng tỏ rằng $a = c$ và $b = d$.

**Lời giải:**

Từ giả thiết suy ra:
$$a - c = b^n - d^n, \tag{1}$$
$$b - d = c^n - a^n. \tag{2}$$

Giả sử $a \ge c$. Từ $(1)$ suy ra $b^n \ge d^n$.

- Nếu $n$ chẵn thì $a, b, c, d \ge 0$, do đó $b \ge d$, suy ra $c^n \ge a^n \Rightarrow c \ge a$. Vậy $a = c$.
- Nếu $n$ lẻ thì từ $(1)$ suy ra $b \ge d \Rightarrow c^n \ge a^n \Rightarrow c \ge a$. Vậy $a = c$.

Tương tự nếu $c \le a$ cũng suy ra $a = c$. Từ đó $b = d$.

**Nhận xét:** Bài toán này thuộc loại dễ. Tòa soạn nhận được nhiều lời giải đúng, trong đó có các bạn Trần Nam Dũng (Nghệ An), Cao Quốc Hiệp (Hà Nội), Trần Như Quang (Thừa Thiên – Huế), Nguyễn Huy Bình (Lạng Sơn), Trần Hữu Lực (Quảng Bình), Nguyễn Hoài Đức (Hải Hưng), Vũ Linh Huyền Trang (Ninh Bình), Trần Quốc Cường (Nam Định), Phạm Ngọc Tân (Phú Yên), ...

*Đặng Hùng Thắng*

---

## Bài T7/223

Cho các số thực $x, y, z > 0$. Chứng minh bất đẳng thức:
$$16xyz(x + y + z) \le 3\sqrt[3]{(x + y)^4(y + z)^4(z + x)^4}.$$

**Lời giải** *(của Vũ Đức Lương, lớp 9 Trường Chuyên Xuân Thủy – Nam Hà)*:

Ta có:
$$(x + y)(y + z)(z + x) = (x + y + z)xy + yz(x + y + z) + xz^2 + zx^2. \tag{1}$$

Vì $x, y, z > 0$ nên áp dụng bất đẳng thức Côsi cho $8$ số dương: $3$ số, mỗi số bằng $\dfrac{1}{3}xy(x + y + z)$; $3$ số, mỗi số bằng $\dfrac{1}{3}yz(x + y + z)$; $xz^2$ và $zx^2$. Từ $(1)$ có:
$$(x + y)(y + z)(z + x) \ge 8\sqrt[8]{\frac{(xyz)^6(x + y + z)^6}{3^6}} = 8\sqrt[4]{\frac{(xyz)^3(x + y + z)^3}{27}}$$
$$\Leftrightarrow 3\sqrt[3]{(x + y)^4(y + z)^4(z + x)^4} \ge 16xyz(x + y + z) \quad (\text{đpcm}).$$

Dấu "=" xảy ra $\Leftrightarrow \dfrac{1}{3}xy(x + y + z) = \dfrac{1}{3}yz(x + y + z) = xz^2 = zx^2 \Leftrightarrow x = y = z$.

**Nhận xét:**
1. Tòa soạn nhận được lời giải của 100 bạn gửi tới. Trong số đó có 6 bạn cho lời giải sai vì đã mắc phải những sai lầm về kiến thức cơ bản, chẳng hạn như:
   - Từ $A \ge C$ và $B \ge C \Rightarrow A \ge B$ (?!)
   - Từ $A \ge B$ và $C \ge D \Rightarrow AC \ge BD$ (?!)
   Thậm chí có bạn còn khẳng định đề bài đã ra là sai (!?).
2. Đa số các bạn có lời giải đúng đã giải bài toán bằng phương pháp lượng giác hóa.

*Nguyễn Khắc Minh*

---

## Bài T8/223

Cho $x, y, z \in \left[\dfrac{\pi}{6}, \dfrac{\pi}{2}\right]$. Chứng minh:
$$\left|\frac{\sin x - \sin y}{\sin z} + \frac{\sin y - \sin z}{\sin x} + \frac{\sin z - \sin x}{\sin y}\right| \le \left(1 - \frac{1}{\sqrt{2}}\right)^2. \tag{1}$$

**Lời giải** *(của đa số các bạn)*:

Đặt $\sin x = a$, $\sin y = b$, $\sin z = c$ thì $a, b, c \in \left[\dfrac{1}{2}, 1\right]$. Sử dụng đẳng thức:
$$\frac{a - b}{c} + \frac{b - c}{a} + \frac{c - a}{b} = -\frac{(a - b)(b - c)(c - a)}{abc},$$
ta viết $(1)$ dưới dạng:
$$\left|\frac{(a - b)(b - c)(c - a)}{abc}\right| \le \left(1 - \frac{1}{\sqrt{2}}\right)^2. \tag{2}$$

Coi $\dfrac{1}{2} \le a \le b \le c \le 1$ và đặt $\dfrac{a}{c} = u$; $\dfrac{b}{c} = v$ thì $\dfrac{1}{2} \le u \le v \le 1$ và $(2)$ có dạng:
$$\frac{(v - u)(1 - u)(1 - v)}{uv} \le \left(1 - \frac{1}{\sqrt{2}}\right)^2. \tag{3}$$

Ta có:
$$\frac{(v - u)(1 - u)(1 - v)}{uv} \le \frac{\left(v - \dfrac{1}{2}\right)\left(1 - \dfrac{1}{2}\right)(1 - v)}{\dfrac{1}{2}v} = 1 + \frac{1}{2} - v - \frac{1}{2v}$$
$$\le 1 + \frac{1}{2} - 2\sqrt{v \cdot \frac{1}{2v}} = \left(1 - \frac{1}{\sqrt{2}}\right)^2.$$

Vậy $(3)$ được chứng minh. Dấu đẳng thức xảy ra khi $u = \dfrac{1}{2}, v = \dfrac{1}{\sqrt{2}}$ hay $x = \dfrac{\pi}{6}, y = \dfrac{\pi}{4}, z = \dfrac{\pi}{2}$ (và các hoán vị).

**Nhận xét:**
1. Còn nhiều cách giải khác (sử dụng đạo hàm, đồng nhất thức, biến đổi lượng giác, dùng bất đẳng thức Trêbưsev, ...) đều có thể vận dụng để chứng minh bất đẳng thức $(1)$.
2. Các bạn có lời giải tốt tiêu biểu từ nhiều tỉnh thành: TP Hồ Chí Minh (Lê Quang Năm, Phạm Hữu Duyên, ...), Hòa Bình (Lê Văn Mạnh), Quảng Bình (Trần Hữu Lực), Hải Hưng (Phạm Anh Đức), Hải Phòng (Hoàng Lê Quang, Đặng Anh Tuấn, ...), Phú Yên (Trần Minh Đông, Phạm Ngọc Tân), Hà Nội (Lê Anh Tú, Cao Quốc Hiệp, ...), Thừa Thiên – Huế (Cao Thế Anh, Đoàn Xuân Vinh), Nam Hà (Phạm Văn Quốc, Phan Tuấn Giang), Nghệ An (Lê Văn An, Trần Nam Dũng, ...), Thanh Hóa (Lê Hoài Nam, Nguyễn Ngọc Hưng, ...).

*Nguyễn Văn Mậu*

---

## Bài T9/223

Mặt phẳng $(P)$ quay xung quanh đường cao $SO$ của một hình chóp ngũ giác đều $S.A_1A_2A_3A_4A_5$, cắt các mặt phẳng $SA_1A_2$, $SA_2A_3$, $SA_3A_4$, $SA_4A_5$ và $SA_5A_1$ lần lượt theo các giao tuyến $SM_i$ ($i = 1, 2, 3, 4, 5$). Gọi $\alpha_i$ là góc tạo bởi $SM_i$ với mặt phẳng đáy $A_1A_2A_3A_4A_5$ ($i = 1, 2, 3, 4, 5$). Chứng minh rằng đại lượng:
$$T = \sum_{i=1}^{5} \tan^2\alpha_i$$
nhận một giá trị không đổi. Tổng quát hóa bài toán trên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/227/figures/fig-06-t9-223.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T9/223 — Đáy đa giác đều và giao tuyến Delta">
  <figcaption>Hình vẽ Bài T9/223</figcaption>
</figure>

**Lời giải:**

Ta giải bài toán tổng quát với chóp $n$-giác đều bất kì $S.A_1A_2\ldots A_n$ và sử dụng góc có hướng giữa hai đường thẳng trong mặt phẳng. Gọi $\Delta$ là giao tuyến của $(P)$ và mặt phẳng đáy hình chóp, thế thì $M_i = \Delta \cap (A_iA_{i+1})$ (với $i = 1, 2, \ldots, n$; quy ước $A_{n+1} = A_1$).

Giả sử đa giác $A_1A_2\ldots A_n$ có hướng dương, thế thì $(\widehat{A_iA_{i+1}}, \widehat{A_{i+1}A_{i+2}}) = \dfrac{2\pi}{n}$ (là góc ngoài của đa giác đáy, ở đỉnh $A_{i+1}$) và nếu đặt $x_i = (\Delta, A_iA_{i+1}) \pmod{\pi}$ thì ta có hệ thức (xét tam giác $A_{i+1}M_iM_{i+1}$):
$$x_{i+1} = x_i + \frac{2\pi}{n} \pmod{\pi} \quad \text{hay là} \quad x_{i+1} - x_i = \frac{2\pi}{n} \ (= \alpha) \pmod{\pi}.$$

Từ đó suy ra:
$$x_i = x_1 + (i - 1)\frac{2\pi}{n} = x_1 + (i - 1)\alpha \qquad (i = 1, 2, \ldots, n).$$

Gọi $H_i$ là trung điểm cạnh $A_iA_{i+1}$, thì $OH_i \perp (A_iA_{i+1})$ và $OH_i = r$ (bán kính đường tròn nội tiếp đa giác đáy).

Từ đó ta được $OM_i = \dfrac{r}{|\sin x_i|}$ và $\tan\alpha_i = \dfrac{h}{OM_i}$ ($h = SO$). Suy ra:
$$\sum_{i=1}^{n} \tan^2\alpha_i = \sum_{i=1}^{n}\left(\frac{h}{r}\right)^2\sin^2 x_i = \left(\frac{h}{r}\right)^2\left(\sum_{i=1}^{n}\sin^2 x_i\right).$$

Bài toán quy về chứng minh $\sum_{i=1}^{n}\sin^2 x_i$ không đổi. Thay $\sin^2 x_i = \dfrac{1 - \cos 2x_i}{2} = \dfrac{1}{2} - \dfrac{1}{2}\cos 2x_i$, ta được:
$$\sum_{i=1}^{n}\sin^2 x_i = \frac{n}{2} - \frac{1}{2}\left(\sum_{i=1}^{n}\cos 2x_i\right) = \frac{n}{2}.$$

Để chứng minh $M = \sum_{i=1}^{n}\cos 2x_i = 0$ (với $x_i = x_1 + (i - 1)\dfrac{2\pi}{n}$), ta chứng minh $2\sin\alpha\cdot M = 0$ (với $\alpha = \dfrac{2\pi}{n}$):
$$2\sin\alpha\cdot M = \sum_{i=0}^{n-1} 2\sin\alpha\cos(2x_1 + 2i\alpha) = \sum_{i=0}^{n-1}\Big[\sin\big(2x_1 + (2i+1)\alpha\big) - \sin\big(2x_1 + (2i-1)\alpha\big)\Big]$$
$$= \sin\big(2x_1 + (2n-1)\alpha\big) - \sin(2x_1 - \alpha) = 2\cos\big(2x_1 + (n-1)\alpha\big)\sin(n\alpha) = 0.$$
*(Bản in có nhầm nhẹ hệ số $\frac{\alpha}{2}$ thay cho $\alpha$ khi nhân $2\sin\alpha$, kết quả $M = 0$ hoàn toàn chính xác vì $n\alpha = 2\pi$.)*

Kết quả là:
$$\sum_{i=1}^{n}\tan^2\alpha_i = \frac{n}{2}\left(\frac{h}{r}\right)^2 \quad \text{không đổi.}$$

**Nhận xét:**
1. Tất cả các bạn tham gia giải bài toán này đều cho kết quả đúng; tuy nhiên các bạn chưa biết sử dụng góc có hướng giữa hai đường thẳng trong mặt phẳng (với chú ý rằng độ lớn của góc này sai khác một bội của $\pi$).
2. Chúng ta cũng đã gặp bài toán tính tổng tương tự $\sum_{k=0}^{n-1}\cos^2\left(x + k\frac{2\pi}{n}\right)$ trong số 221 (tháng 11/1995) của tạp chí T.H. và T.T. (trang 12).

*Nguyễn Đăng Phát*

---

## Bài T10/223

Cho tứ diện trực tâm $ABCD$ có trực tâm là $H$. Các đường cao $AA_0, BB_0, CC_0$ và $DD_0$ kéo dài cắt mặt cầu ngoại tiếp tứ diện ở các điểm tương ứng $A', B', C'$ và $D'$. Chứng minh rằng nếu $A_0A' = B_0B' = C_0C' = D_0D'$ thì $ABCD$ là một tứ diện đều.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/227/figures/fig-07-t10-223.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T10/223 — Thiết diện mặt cao ABK">
  <figcaption>Hình vẽ Bài T10/223</figcaption>
</figure>

**Lời giải 1** *(dựa theo Nguyễn Ngọc Hưng, 11T, Lam Sơn, Thanh Hóa)*:

Hai đường cao $AA_0$ và $BB_0$ nằm trong mặt cao $(ABH)$ đi qua cạnh $AB$ của tứ diện; $(ABH) \perp CD$ tại $K$ gọi là chân mặt cao trên cạnh $CD$. Mặt phẳng chứa mặt cao $ABK$ cắt mặt cầu ngoại tiếp tứ diện $ABCD$ theo đường tròn ngoại tiếp tứ giác $ABA'B'$ (xem hình vẽ), do đó ta có:
$$HA \cdot HA' = HB \cdot HB'. \tag{1}$$

Lại vì $ABA_0B_0$ cũng là một tứ giác nội tiếp, nên ta có:
$$HA \cdot HA_0 = HB \cdot HB_0. \tag{2}$$

Trừ vế đối vế $(1)$ và $(2)$, ta được:
$$HA \cdot A_0A' = HB \cdot B_0B'. \tag{3}$$

Suy ra $A_0A' = B_0B' \Leftrightarrow HA = HB$.

Chứng minh tương tự, ta đi đến kết luận:
$$A_0A' = B_0B' = C_0C' = D_0D' \Leftrightarrow HA = HB = HC = HD \Leftrightarrow H \equiv O \text{ (tâm mặt cầu } ABCD).$$

Từ đó suy ra $A_0$ là tâm đường tròn ngoại tiếp $\triangle BCD$. Như vậy, $A_0$ vừa là trực tâm, vừa là tâm đường tròn ngoại tiếp tam giác $BCD$, nên $BCD$ là một tam giác đều. Chứng minh tương tự, tất cả các mặt của tứ diện $ABCD$ là những tam giác đều, do đó $ABCD$ là một tứ diện đều.

**Nhận xét:**
1. Các bạn sau đây có lời giải tốt, cũng ngắn gọn như lời giải nêu trên: Đặng Anh Tuấn (Hải Phòng), Phạm Anh Tuấn (Thanh Hóa), Nguyễn Việt Dũng (Nghệ An), Phạm Anh Đức (Hải Hưng), Dương Văn Yên (Nghệ An).
2. Trên đây là lời giải dựa vào hệ thức lượng trong đường tròn. Sau đây là hai lời giải khác:

**Lời giải 2.** Xét tứ giác nội tiếp $ABA'B'$ ta được $\widehat{AA'B} = \widehat{AB'B}$ và $\widehat{A'AB} = \widehat{A'BB'}$, cũng tức là $\widehat{A_0A'B} = \widehat{B_0B'A}$ và $\widehat{HAB'} = \widehat{HBA'}$. Vậy nếu $A_0A' = B_0B'$ thì suy ra $\triangle A_0A'B = \triangle B_0B'A$ (g.c.g) và do đó $BA' = AB'$. Từ đó ta được $\triangle HAB' = \triangle HBA'$, và do đó $HA = HB$. Chứng minh tương tự: $HA = HB = HC = HD$, nghĩa là $H$ trùng với tâm $O$ mặt cầu $ABCD$, và do đó $ABCD$ là một tứ diện đều.

**Lời giải 3.** Sử dụng kết quả của bài toán T9/145 nêu lên một tính chất của tứ diện trực tâm: Nếu $H$ là trực tâm của tứ diện trực tâm $ABCD$ thì ta có:
$$\frac{HA'}{HA_0} = \frac{HB'}{HB_0} = \frac{HC'}{HC_0} = \frac{HD'}{HD_0} = 3 \quad \left(\text{tức } \frac{HA_0}{HA'} = \frac{1}{3}\right).$$
Vì vậy:
$$A_0A' = B_0B' = C_0C' = D_0D' \Leftrightarrow HA_0 = HB_0 = HC_0 = HD_0 \Leftrightarrow H \equiv I \text{ (tâm mặt cầu nội tiếp tứ diện trực tâm } ABCD).$$
Từ đó suy ra được $ABCD$ là một tứ diện đều.

3. Rất đáng tiếc, có hai bạn đã ngộ nhận rằng $A_0H = A_0A'$, $B_0H = B_0B'$ do mắc sai lầm mặt cao $ABK$ cắt mặt cầu $ABCD$ theo đường tròn ngoại tiếp tam giác $ABK$!

*Nguyễn Đăng Phát*

---

## Bài L1/223

Cho $n$ điện trở $R_1, R_2, \ldots, R_n$ mắc song song. Tính:
1. Điện trở tương đương theo $R_1$, biết:
$$\frac{R_1}{2R_2} = \frac{2R_2}{3R_3} = \frac{3R_3}{4R_4} = \cdots = \frac{(n-1)R_{n-1}}{nR_n} = \frac{nR_n}{R_1}.$$
2. Số điện trở cần mắc song song để được điện trở tương đương nhỏ thua điện trở thứ $n$ là $3$ lần.

**Hướng dẫn giải:**
1. Đặt $\dfrac{R_1}{2R_2} = k$, dễ dàng rút ra (áp dụng tính chất của tỉ lệ thức) $k = 1$. Áp dụng công thức tính điện trở tương đương suy ra:
$$R_{\text{tđ}} = \frac{2R_1}{n(n+1)}. \tag{1}$$
2. Giả sử $R_{\text{tđ}}$ nhỏ thua $R_n$ là $k$ lần, tìm được:
$$R_{\text{tđ}} = \frac{R_1}{kn}. \tag{2}$$
Từ $(1)$ và $(2)$ rút ra $n = 2k - 1$. Với $k = 3$ suy ra $n = 5$: cần mắc song song các điện trở $R_1, R_2, R_3, R_4, R_5$.

**Nhận xét:** Các em có lời giải tốt tiêu biểu: Bùi Mạnh Hùng (Quy Nhơn), Đinh Phương Loan (Vĩnh Phú), Hoàng Trung Hiếu (Hải Hưng), Trần Thị Tư (Hà Bắc), Nguyễn Văn Trọng (Nam Hà), Võ Chí Thành (Quảng Ngãi), Võ Sĩ Nam (Hà Tĩnh), Trần Ngọc Anh (Nam Hà), Hoàng Tùng (Vĩnh Phú), Lê Hoàng Anh (Thanh Hóa), Hoàng Phương Đông (Lào Cai), Nguyễn Đăng Khoa (Ninh Bình), ...

*Mai Anh*

---

## Bài L2/223

Một mol khí lí tưởng thực hiện chu trình $1 \to 2 \to 3 \to 1$ như hình vẽ, biết $T_1 = 300\,\text{K}$, $T_3 = 675\,\text{K}$, $V_3 = 5\text{ lít}$. Các điểm $1$ và $3$ cùng ở trên parabol qua gốc tọa độ. Tính công sinh ra trong cả chu trình.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/227/figures/fig-08-l2-223-tv.svg' | relative_url }}" alt="Đồ thị chu trình khí lí tưởng trên hệ tọa độ V-T Bài L2/223">
  <figcaption>Đồ thị chu trình $1 \to 2 \to 3 \to 1$ trong hệ tọa độ $(T, V)$</figcaption>
</figure>

**Hướng dẫn giải:**

Quá trình biến đổi $3 \to 1$ là quá trình nén khí $T = \alpha V^2$ $(1)$ với $\alpha$ là hằng số.

Tại trạng thái $3$: $P_3 = \dfrac{RT_3}{V_3} \Rightarrow P_3 = 11{,}22 \cdot 10^5\,\text{N/m}^2$.

$$\frac{V_1}{V_3} = \sqrt{\frac{T_1}{T_3}} = \frac{2}{3} \Rightarrow V_1 = 3{,}33\text{ lít}$$
và
$$P_1 = \frac{RT_1}{V_1} = 7{,}48 \cdot 10^5\,\text{N/m}^2.$$

Từ $PV = RT$ rút ra $P = R\alpha V$ với $R\alpha = \text{hằng số}$. Suy ra trong hệ tọa độ $(V, P)$, quá trình đó có dạng như hình bên dưới:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/227/figures/fig-09-l2-223-pv.svg' | relative_url }}" alt="Đồ thị chu trình khí lí tưởng trên hệ tọa độ P-V Bài L2/223">
  <figcaption>Đồ thị chu trình $1 \to 2 \to 3 \to 1$ trong hệ tọa độ $(V, P)$</figcaption>
</figure>

Công sinh ra trong cả chu trình:
$$A = \frac{1}{2}(V_3 - V_1)(P_3 - P_1) \approx 311\,\text{J}.$$

**Nhận xét:** Các em có lời giải đúng: Trần An Hải (Quảng Ngãi), Hoàng Minh Đạo (Quảng Bình), Phạm Thanh Giang (Hải Hưng), Phạm Anh Dũng (Hải Hưng), Nguyễn Quốc Văn (Phú Yên), Nguyễn Quang Huy (Thái Bình), Nguyễn Đình Thịnh (Nghệ An).

*M.A.*
