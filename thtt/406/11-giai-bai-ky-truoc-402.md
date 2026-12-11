---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 402) & Đọc lại cho đúng"
slug: "11-giai-bai-ky-truoc-402"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 406
month: "04"
year: 2011
magazine_pages: "18–23, 26–27"
pages: "18–23, 26–27"
lang: vi
permalink: /thtt/406/11-giai-bai-ky-truoc-402/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/406/photos/header-giai-bai.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

### ★ Bài T1/402
*So sánh tổng gồm $1000$ số hạng*

$$A = \frac{1}{1 \cdot 2 \cdot 4} + \frac{1}{2 \cdot 5 \cdot 7} + \frac{1}{3 \cdot 8 \cdot 10} + \dots + \frac{1}{1000 \cdot 2999 \cdot 3001}$$

*với $\dfrac{5}{24}$.*

**Lời giải.** Đặt $A = \dfrac{1}{8} + \dfrac{1}{70} + B$ $(1)$, trong đó $B = \sum\limits_{n=3}^{1000} \dfrac{1}{n(3n - 1)(3n + 1)}$. Với $n \ge 3$:

$$\frac{1}{n(3n - 1)(3n + 1)} = \frac{1}{n(9n^2 - 1)} < \frac{1}{n(9n^2 - 9)} = \frac{1}{18}\left(\frac{1}{n(n - 1)} - \frac{1}{n(n + 1)}\right).$$

Cộng từ $n = 3$ đến $1000$: $18B < \dfrac{1}{2 \cdot 3} - \dfrac{1}{1000 \cdot 1001} \Rightarrow B < \dfrac{1}{108}$.

Từ $(1)$ suy ra $A < \dfrac{1}{8} + \dfrac{1}{70} + \dfrac{1}{108} < \dfrac{1}{8} + \dfrac{1}{70} + \dfrac{1}{105} = \dfrac{1}{8} + \dfrac{1}{42} < \dfrac{1}{8} + \dfrac{1}{40} = \dfrac{3}{20} < \dfrac{5}{24}$. $\square$

*Nhận xét (Việt Hải):* Các bạn có lời giải đúng: Đinh Minh Hà (Phú Thọ), Lê Huyền Trâm, Nguyễn Phương Chi (Vĩnh Phúc), Trần Thị Hương (Nghệ An), Trần Thị Như Ý (Hà Tĩnh), Nguyễn Trọng Khiêm (Bình Định), Phan Việt Khoa (TP.HCM),...

---

### ★ Bài T2/402
*Cho tam giác $ABC$ vuông cân tại $A$. Giả sử $D$ là điểm nằm bên trong tam giác sao cho tam giác $ABD$ cân và $\widehat{ADB} = 150^\circ$. Trên nửa mặt phẳng không chứa $D$ có bờ là đường thẳng $AC$ lấy điểm $E$ sao cho tam giác $ACE$ đều. Chứng minh rằng ba điểm $B, D, E$ thẳng hàng.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/406/figures/11-hinh-t2.svg' | relative_url }}" alt="Hình vẽ Bài T2/402">
  <figcaption>Hình vẽ Bài T2/402</figcaption>
</figure>

Do $\triangle ADB$ cân tại $D$ và $\widehat{ADB} = 150^\circ$ nên $\widehat{A_1} = \widehat{ABD} = 15^\circ$. Mặt khác $\triangle ACE$ đều nên $AE = AC = AB$ và $\widehat{EAC} = 60^\circ$, suy ra $\widehat{BAE} = 150^\circ$ và $\triangle ABE$ cân tại $A$, do đó $\widehat{ABE} = 15^\circ = \widehat{ABD}$ $(1)$.

Vì $CA \perp AB$, $\widehat{CAE} = 60^\circ < 90^\circ$ nên $E$ và $C$ nằm cùng nửa mặt phẳng bờ $AB$, suy ra $E$ và $D$ cùng phía đối với $AB$ $(2)$. Từ $(1), (2)$ suy ra $B, D, E$ thẳng hàng. $\square$

*Nhận xét (Nguyễn Xuân Bình):* Các bạn có lời giải chặt chẽ: Nguyễn Thị Thanh Hà, Vũ Trung Hoa (Vĩnh Phúc), Bạch Văn Thọ (Hà Nam), Đỗ Quang Huy (Nam Định), Hoàng Thảo Hiền, Đậu Hương Giang (Nghệ An), Nguyễn Thị Khánh Linh (Hà Tĩnh), Nguyễn Trần Hậu (Phú Yên), Lệnh Hồ Xung (Đồng Nai),...

---

### ★ Bài T3/402
*Tìm các giá trị nguyên dương $m$ để phương trình $x^2 - mxy + y^2 + 1 = 0$ $(1)$ có nghiệm nguyên dương.*

**Lời giải.** *(Theo bạn Trần Bảo Trung, 9C, THCS Tôn Quang Phiệt, Thanh Chương, Nghệ An).*

Giả sử $(x_0; y_0)$ là nghiệm nguyên dương có $x_0 + y_0$ nhỏ nhất, và $x_0 \le y_0$. Xét PT bậc hai ẩn $y$: $y^2 - mx_0y + x_0^2 + 1 = 0$ $(2)$ có hai nghiệm $y_0, y_1$. Theo Viète: $y_0 + y_1 = mx_0$, $y_0y_1 = x_0^2 + 1$. Suy ra $y_1$ nguyên dương và $y_0 \le y_1$.
- Nếu $y_0 = x_0$ thì $m = 2 + \dfrac{1}{x_0^2} \Rightarrow x_0 = 1, m = 3$ (thử lại thấy $(1; 1)$ là nghiệm).
- Nếu $y_0 = y_1$ thì $(y_0 - x_0)(y_0 + x_0) = 1 \Rightarrow x_0 = 0$ (loại).
- Nếu $x_0 < y_0 < y_1$ thì $y_0 \ge x_0 + 1, y_1 \ge x_0 + 2 \Rightarrow x_0^2 + 1 \ge x_0^2 + 3x_0 + 2 \Rightarrow 3x_0 + 1 \le 0$ (vô lí).

Vậy $m = 3$. $\square$

*Nhận xét (Trần Hữu Nam):* Các bạn có lời giải tốt: Nguyễn Thị Thơm, Nguyễn Văn Tuấn (Vĩnh Phúc), Trần Hồng Quân (Thái Bình), Trương Minh Thắng (Thanh Hóa),...

---

### ★ Bài T4/402
*Cho tam giác nhọn $ABC$ có các đường cao $AH, BK, CL$. Chứng minh rằng $AK \cdot BL \cdot CH = AL \cdot BH \cdot CK = HK \cdot KL \cdot LH$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/406/figures/11-hinh-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/402">
  <figcaption>Hình vẽ Bài T4/402</figcaption>
</figure>

Ta có $\triangle AKL \backsim \triangle ABC$ (vì tứ giác $BLKC$ nội tiếp) nên $\dfrac{AK}{AB} = \dfrac{AL}{AC} = \dfrac{KL}{BC}$ $(1)$. Tương tự $\dfrac{BL}{BC} = \dfrac{BH}{BA} = \dfrac{LH}{CA}$ $(2)$ và $\dfrac{CH}{CA} = \dfrac{CK}{CB} = \dfrac{HK}{AB}$ $(3)$. Nhân theo vế $(1), (2), (3)$ suy ra đpcm. $\square$

*Nhận xét (Phan Thị Minh Nguyệt):* Các bạn lớp 7 có lời giải hay: Nguyễn Hoàng Thảo Hiền, Trần Tuấn Anh (Nghệ An), Huỳnh Tiến Vỹ (Quảng Ngãi), Trương Thị Hoài Thu (Vĩnh Phúc).

---

### ★ Bài T5/402
*Giải phương trình $\dfrac{8x(1 - x^2)}{(1 + x^2)^2} - \dfrac{2\sqrt{2}x(x + 3)}{1 + x^2} = 5 - \sqrt{2}$.*

**Lời giải.** Viết lại PT: $4\cdot\dfrac{2x}{1 + x^2}\cdot\dfrac{1 - x^2}{1 + x^2} - 3\sqrt{2}\cdot\dfrac{2x}{1 + x^2} + \dfrac{\sqrt{2}(1 - x^2)}{1 + x^2} = 5$.

Đặt $u = \dfrac{2x}{1 + x^2}$, $v = \dfrac{1 - x^2}{1 + x^2}$ ($u, v \in [-1; 1]$), ta có $u^2 + v^2 = 1$ và $4uv - 3\sqrt{2}u + \sqrt{2}v = 5$. Thay $4uv = 2 - 2(u - v)^2$ vào PT thứ hai và thu gọn:

$$\big(\sqrt{2}(u - v) + 1\big)^2 + \sqrt{2}\big(u + v + \sqrt{2}\big) = 0.$$

Vì $|u + v| \le \sqrt{2(u^2 + v^2)} = \sqrt{2}$ nên $u + v + \sqrt{2} \ge 0$, đẳng thức đòi hỏi đồng thời $\sqrt{2}(u - v) + 1 = 0$ và $u = v$, vô lí. Vậy PT vô nghiệm. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc):* Tuyên dương Trần Đại Tân (Nam Định), Trần Hồng Quân (Thái Bình).

---

### ★ Bài T6/402
*Cho $a, b, c > 0$ thỏa mãn $abc = 1$. Chứng minh rằng*

$$\frac{1}{\sqrt{a^5 - a^2 + 3ab + 6}} + \frac{1}{\sqrt{b^5 - b^2 + 3bc + 6}} + \frac{1}{\sqrt{c^5 - c^2 + 3ca + 6}} \le 1.$$

**Lời giải.** Ta có $a^5 - a^2 + 6 - (3a + 3) = (a - 1)^2(a^3 + 2a^2 + 3a + 3) \ge 0 \Rightarrow a^5 - a^2 + 3ab + 6 \ge 3(ab + a + 1)$. Tương tự cho $b, c$, rồi áp dụng BĐT Bunyakovsky:

$$A \le \frac{1}{\sqrt{3}}\sqrt{3\left(\frac{1}{ab + a + 1} + \frac{1}{bc + b + 1} + \frac{1}{ca + c + 1}\right)} = \sqrt{1} = 1.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. $\square$

*Nhận xét (Nguyễn Thanh Hồng):* Các bạn có lời giải tốt: Nguyễn Thị Huệ, Đỗ Xuân Việt (Vĩnh Phúc), Phan Quốc Hưng (Phú Thọ), Trần Đăng Phúc (Hà Nội), Nguyễn Tất Khánh, Lê Hồng Đức, Trần Bảo Trung (Nghệ An),...

---

### ★ Bài T7/402
*Giải phương trình $2\sin\!\left(x + \dfrac{\pi}{3}\right) + 2^2\sin\!\left(x + \dfrac{2\pi}{3}\right) + \dots + 2^{2010}\sin\!\left(x + \dfrac{2010\pi}{3}\right) = 0$.*

**Lời giải.** Nhóm theo chu kì $3$ của $\sin\!\left(x + \frac{k\pi}{3}\right)$ (đổi dấu sau mỗi 3 bước), PT viết thành:

$$2(1 - 2^3 + 2^6 - \dots - 2^{2007})\left(\sin\!\left(x + \frac{\pi}{3}\right) + 2\sin\!\left(x + \frac{2\pi}{3}\right) - 4\sin x\right) = 0.$$

Vì thừa số đầu khác $0$ nên $\sqrt{3}\sin x = \cos x \Leftrightarrow \tan x = \dfrac{1}{\sqrt{3}} \Leftrightarrow x = \dfrac{\pi}{6} + k\pi \; (k \in \mathbb{Z})$. $\square$

*Nhận xét (Nguyễn Anh Dũng):* Cũng có thể dùng đẳng thức $\sqrt{3}\sin\alpha = \cos\alpha - 2\cos\!\left(\alpha + \frac{\pi}{3}\right)$ để khử liên tiếp. Các bạn có lời giải tốt: Nguyễn Hải Linh (Yên Bái), Nguyễn Thế Hiệp (Bắc Giang), Dương Mạnh Cường, Trần Ngọc Tiến (Hưng Yên), Trần Thị Thu Thảo (Nam Định), Lê Văn Tuấn Anh (Thanh Hóa), Phạm Viết Quyền (Nghệ An).

---

### ★ Bài T8/402
*Cho tứ diện $OABC$ có $OA, OB, OC$ đôi một vuông góc. $M \in (ABC)$. Gọi $G_1, G_2, G_3$ là trọng tâm các tam giác $OAB, OBC, OCA$. Đặt $OA = a, OB = b, OC = c$. Chứng minh*

$$MG_1^2 + MG_2^2 + MG_3^2 \ge \frac{a^2 b^2 c^2}{a^2b^2 + b^2c^2 + c^2a^2}.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/406/figures/11-hinh-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/402">
  <figcaption>Hình vẽ Bài T8/402</figcaption>
</figure>

Chọn hệ trục $Oxyz$ với $A(a; 0; 0)$, $B(0; b; 0)$, $C(0; 0; c)$, $M(x_0; y_0; z_0) \in (ABC) \Rightarrow \dfrac{x_0}{a} + \dfrac{y_0}{b} + \dfrac{z_0}{c} = 1$. Theo Bunyakovsky:

$$x_0^2 + y_0^2 + z_0^2 \ge \frac{a^2b^2c^2}{a^2b^2 + b^2c^2 + c^2a^2}. \qquad (1)$$

Mặt khác tính trực tiếp tọa độ $G_1, G_2, G_3$ ta được:

$$MG_1^2 + MG_2^2 + MG_3^2 = x_0^2 + y_0^2 + z_0^2 + 2\left[\left(x_0 - \frac{a}{3}\right)^2 + \left(y_0 - \frac{b}{3}\right)^2 + \left(z_0 - \frac{c}{3}\right)^2\right]. \qquad (2)$$

Từ $(1), (2)$ suy ra đpcm. Đẳng thức xảy ra khi $a = b = c$ và $M$ là trọng tâm $\triangle ABC$. $\square$

*Nhận xét (Hồ Quang Vinh):* Các bạn có lời giải tốt: Lương Hữu Bằng (Hà Nội), Nguyễn Hải Linh (Yên Bái), Đào Văn Lập (Phú Thọ), Nguyễn Thị Hạnh (Hà Nam), Phùng Mạnh Linh (Nam Định), Nguyễn Anh Tuyến (Thái Bình), Nguyễn Văn Hoàng (Nghệ An), Nguyễn Văn Bình An (Long An), Đào Bá Khả (Bến Tre),...

---

### ★ Bài T9/402
*Cho tam giác nhọn $ABC$, đường cao $AD$. Điểm $M$ thuộc đoạn $AD$. Các đường thẳng $BM, CM$ cắt $AC, AB$ tại $E, F$. $DE, DF$ cắt lại các đường tròn đường kính $AB, AC$ tại $K, L$. Chứng minh đường thẳng nối trung điểm của $EF, KL$ đi qua $A$.*

**Lời giải.**

- **Bổ đề 1:** Qua $A$ kẻ đường thẳng song song $BC$ cắt $DE, DF$ tại $X, Y$. Do $(DE, DF, DA, DB)$ là chùm điều hòa và $XY \parallel DB$ nên $AX = AY$ và $DX = DY$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/406/figures/11-hinh-t9-1.svg' | relative_url }}" alt="Hình 1 — Bổ đề 1 Bài T9/402">
  <figcaption>Hình 1</figcaption>
</figure>

- **Bổ đề 2:** Các bộ ba $(A_1; A_2; A_3)$ và $(B_1; B_2; B_3)$ thuộc hai đường thẳng $a, b$; $M_1, M_2, M_3$ là trung điểm $A_1B_1, A_2B_2, A_3B_3$. Nếu $\dfrac{\overline{A_1A_2}}{\overline{A_1A_3}} = \dfrac{\overline{B_1B_2}}{\overline{B_1B_3}} = k$ thì $M_1, M_2, M_3$ thẳng hàng và $\dfrac{\overline{M_1M_2}}{\overline{M_1M_3}} = k$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/406/figures/11-hinh-t9-2.svg' | relative_url }}" alt="Hình 2 — Bổ đề 2 Bài T9/402">
  <figcaption>Hình 2</figcaption>
</figure>

- **Trở lại bài T9/402 (h. 3):** Đường thẳng qua $A$ song song $BC$ cắt $DE, DF$ tại $X, Y$ và cắt lại đường tròn đường kính $AC, AB$ tại $Z, T$. Từ tính đồng viên của $(K, D, A, T)$ và $(L, D, A, Z)$ suy ra $\overline{XK}\cdot\overline{XD} = \overline{XA}\cdot\overline{XT}$ và $\overline{YL}\cdot\overline{YD} = \overline{YA}\cdot\overline{YZ}$, kết hợp $\overline{XA} = -\overline{YA}$ cho $\dfrac{\overline{XK}}{\overline{YL}} \cdot \dfrac{\overline{XD}}{\overline{YD}} = -\dfrac{\overline{XT}}{\overline{YZ}}$ $(1)$. Mặt khác theo Thales: $\dfrac{\overline{XE}}{\overline{XD}} = \dfrac{\overline{XA}}{\overline{ZY}}$, $\dfrac{\overline{YF}}{\overline{YD}} = \dfrac{\overline{YA}}{\overline{TX}}$. *(Ghi chú: bản scan gốc bị thiếu tờ đôi tr. 24–25 chứa đoạn kết của T9/402, bài T10/402, T11/402 và phần đầu T12/402).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/406/figures/11-hinh-t9-3.svg' | relative_url }}" alt="Hình 3 — Bài T9/402">
  <figcaption>Hình 3</figcaption>
</figure>

---

### ★ Bài T12/402 *(phần cuối trên tr. 26)*

Để chứng minh BĐT $(3)$ với $a > 2$ và $x > y > 0$, cố định $y > 0$, xét $f(x) = 2^{a-1}(x^a + y^a) - \big((x + y)^a + (x - y)^a\big)$. Ta có $f'(x) = ax^{a-1}\!\left(2^{a-1} - g\!\left(\dfrac{y}{x}\right)\right)$, trong đó $g(t) = (1 + t)^{a-1} + (1 - t)^{a-1}$ đồng biến trên $[0; 1]$ nên $g(t) \le g(1) = 2^{a-1}$, suy ra $f'(x) \ge 0$ và $f(x) \ge f(y) \ge 0$. *Kết luận:* $a \ge 2$. $\square$

*Nhận xét (Nguyễn Văn Mậu):* Bài này cùng nội dung với T10/328. Các bạn giải đúng: Hà Tuấn Dũng (Yên Bái), Vũ Ngọc Linh (Nam Định), Nguyễn Anh Thắng, Lê Văn Tuấn Anh (Thanh Hóa), Nguyễn Văn Hoàng, Lê Đình Tuấn (Nghệ An), Lương Xuân Vinh (TP.HCM).

---

### ★ Bài L1/402
*Con lắc lò xo gồm vật $m = 0{,}02\text{ kg}$, độ cứng $k = 1\text{ N/m}$ đặt nằm ngang có hệ số ma sát trượt $\mu = 0{,}1$. Nén lò xo $10\text{ cm}$ rồi buông nhẹ ($g = 10\text{ m/s}^2$). Tìm tốc độ lớn nhất của vật.*

**Lời giải.** Vận tốc cực đại đạt được tại vị trí cân bằng tạm trong nửa chu kì đầu với độ nén $\Delta l = \dfrac{\mu mg}{k} = 0{,}02\text{ m}$. Theo bảo toàn năng lượng:

$$\frac{1}{2}k(\Delta l_0)^2 = \frac{1}{2}k(\Delta l)^2 + \frac{mv_{\max}^2}{2} + \mu mg(\Delta l_0 - \Delta l) \Rightarrow v_{\max} = 0{,}4\sqrt{2}\text{ m/s}. \quad \square$$

*Nhận xét (Nguyễn Xuân Quang):* Các bạn giải gọn: Ngô Thượng Thủy (Thái Nguyên), Vũ Bảo Chung (Nam Định), Mai Văn Tùng, Bùi Thị Thúy (Thanh Hóa), Nguyễn Văn Hoàng (Nghệ An), Phạm Quốc Việt (Quảng Ngãi), Nguyễn Long Phước Đường (Cần Thơ).

---

### ★ Bài L2/402
*Đặt điện áp xoay chiều tần số góc $\omega$ biến thiên vào hai đầu mạch $RLC$ nối tiếp ($R = 20\Omega$, $L$ và $C$ thay đổi được).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/406/figures/11-hinh-l2.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/402">
  <figcaption>Sơ đồ mạch điện Bài L2/402</figcaption>
</figure>

*1) Khảo sát sự biến thiên của $I$ theo $\omega$ (khi $L, C$ xác định).*
*2) Khi $L = \dfrac{1}{\pi}\text{ H}, C = \dfrac{1}{\pi}\cdot 10^{-3}\text{ F}$ thì $I$ cực đại. Tìm $\omega$ và $I_{\max}$ biết $U = 120\text{ V}$.*
*3) Cho $f$ biến thiên từ $20\text{ Hz}$ đến $80\text{ Hz}$. Xác định $I$ tại cận dưới và cận trên của $f$.*

**Lời giải.** 1) $I = \dfrac{U}{\sqrt{R^2 + \left(L\omega - \dfrac{1}{C\omega}\right)^2}}$. Đạo hàm $\dfrac{\mathrm{d}I}{\mathrm{d}\omega}$ cho thấy: khi $\omega < \dfrac{1}{\sqrt{LC}}$ thì $I$ đồng biến; khi $\omega = \dfrac{1}{\sqrt{LC}}$ thì $I_{\max}$; khi $\omega > \dfrac{1}{\sqrt{LC}}$ thì $I$ nghịch biến.

2) $\omega = \dfrac{1}{\sqrt{LC}} = 10\sqrt{10}\pi\text{ rad/s}$; $I_{\max} = \dfrac{U}{R} = 6\text{ A}$.

3) Với $f = 20\text{ Hz}$ ($\omega = 40\pi$): $Z_{L_1} = 40\Omega, Z_{C_1} = 25\Omega \Rightarrow I_1 = 4{,}8\text{ A}$. Với $f = 80\text{ Hz}$ ($\omega = 160\pi$): $Z_{L_2} = 160\Omega, Z_{C_2} = 6{,}25\Omega \Rightarrow I_2 \approx 0{,}77\text{ A}$. $\square$

*Nhận xét (Nguyễn Văn Thuận):* Các bạn có lời giải tốt: Bùi Xuân Hiển, Lê Quang Trung (Nam Định), Vũ Toàn Thắng (Hải Dương), Nguyễn Thị Minh Hương (Thái Bình), Nguyễn Minh Hiếu, Mai Văn Tùng (Thanh Hóa), Nguyễn Văn Hoàng (Nghệ An), Nguyễn Bùi Việt Cường (Kon Tum), Phạm Minh Thái (Bình Định), Phạm Quang Dũng (TP.HCM).

---

### ĐỌC LẠI CHO ĐÚNG

Trong lời giải bài **T4/401**, từ điều kiện $xyz \ge 0, xy \ge 0, yz \ge 0, xz \ge 0$ chưa thể suy ra $x \ge 0, y \ge 0, z \ge 0$. Xin sửa lại:
a) Nếu có ít nhất một số bằng $0$, chẳng hạn $x = 0$, thì PT là $y + z = 2(\sqrt{yz} - 2)$ $(*)$ với $yz \ge 0$:
- Nếu $y \ge 0, z \ge 0$ thì $(\sqrt{y} - \sqrt{z})^2 = -4$ (vô lí).
- Nếu $y \le 0, z \le 0$ thì $(\sqrt{-y} + \sqrt{-z})^2 = 4 \Leftrightarrow \sqrt{-y} + \sqrt{-z} = 2 \Leftrightarrow z = a, y = -(2 - \sqrt{-a})^2$ với $-4 \le a \le 0$, cùng các hoán vị $(1)$.
b) Nếu $x, y, z$ đều khác $0$ thì suy ra $x, y, z > 0$, giải như cũ được $(x; y; z) = (4; 4; 4)$ $(2)$.

Vậy PT có các nghiệm ở $(1)$ và $(2)$. Thành thật xin lỗi bạn đọc. — *THTT*
